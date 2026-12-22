/* Preview of Danas and Vježbanje. Reads real data; never writes. */
import { md } from "../js/utils/markdown.js";
import { apiDetail } from "../js/api/client.js";

const $ = (id) => document.getElementById(id);
const el = (tag, props = {}, ...children) => {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
};
const getJson = async (path, options) => {
  const res = await fetch(path, options);
  if (!res.ok) throw new Error(await apiDetail(res));
  return res.json();
};

let noteTimer;
function note(text) {
  $("note").textContent = text;
  $("note").hidden = false;
  clearTimeout(noteTimer);
  noteTimer = setTimeout(() => { $("note").hidden = true; }, 4000);
}
const NOT_HERE = "U pregledu se ništa ne mijenja.";

/* Theme: sepia users move to light. */
function applyTheme(theme) {
  document.documentElement.dataset.theme = theme;
  $("theme").textContent = theme === "dark" ? "Svijetla tema" : "Tamna tema";
}
applyTheme((localStorage.getItem("theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light")) === "dark" ? "dark" : "light");
$("theme").onclick = () => {
  const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  localStorage.setItem("theme", next);
  applyTheme(next);
};

/* Danas */
const plural = (n, one, few, many) => {
  const d = n % 10, h = n % 100;
  if (d === 1 && h !== 11) return one;
  if (d >= 2 && d <= 4 && (h < 12 || h > 14)) return few;
  return many;
};
const subject = () => $("subject").value;
const DAYS = ["Nedjelja", "Ponedjeljak", "Utorak", "Srijeda", "Četvrtak", "Petak", "Subota"];
const MONTHS = ["januar", "februar", "mart", "april", "maj", "juni", "juli", "august", "septembar", "oktobar", "novembar", "decembar"];
const now = new Date();
$("date").textContent = `${DAYS[now.getDay()]}, ${now.getDate()}. ${MONTHS[now.getMonth()]}`;

const bookTitle = (file) => file.replace(/\.(pdf|docx)$/i, "").replace(/\s*\[[^\]]*\]/g, "").trim();

async function loadToday() {
  const name = subject();
  const h = $("sentence");
  const stats = await getJson("/flash-cards/stats?subject=" + encodeURIComponent(name));
  if (name !== subject()) return;
  const due = stats.due, fresh = stats.new_today;
  const parts = [];
  if (due) parts.push([due, plural(due, "ponavljanje", "ponavljanja", "ponavljanja")]);
  if (fresh) parts.push([fresh, plural(fresh, "nova kartica", "nove kartice", "novih kartica")]);
  h.textContent = parts.length ? "Za danas: " : "Za danas je sve urađeno.";
  parts.forEach(([n, word], i) => h.append(i ? " i " : "", el("b", { textContent: n }), " " + word));
  if (parts.length) h.append(".");
  $("start").disabled = !parts.length;
}

async function loadToc() {
  const name = subject();
  const chapters = await getJson("/generate/chapters?subject=" + encodeURIComponent(name));
  if (name !== subject()) return;
  const box = $("toc");
  box.textContent = "";
  if (!chapters.length) {
    box.append(el("h2", { textContent: "Sadržaj" }), el("p", { className: "booktitle", textContent: "Za ovaj predmet još nema udžbenika po poglavljima." }));
    return;
  }
  for (const book of new Set(chapters.map((c) => c.book))) {
    const list = el("ol");
    for (const c of chapters.filter((x) => x.book === book)) {
      const make = el("button", { type: "button", className: "link", textContent: "Napravi kartice" });
      make.setAttribute("aria-label", "Napravi kartice: " + c.title);
      make.onclick = () => note("U pregledu se kartice ne prave: to košta i upisuje u bazu.");
      list.append(el("li", {}, el("span", { className: "no", textContent: c.number }), el("span", { className: "title", textContent: c.title }), make));
    }
    box.append(el("h2", { textContent: "Sadržaj" }), el("p", { className: "booktitle", textContent: bookTitle(book) }), list);
  }
}

const failed = (e) => note(e.message || "Učitavanje nije uspjelo.");
const loadHome = () => { loadToday().catch(failed); loadToc().catch(failed); };

async function loadSubjects() {
  const list = await getJson("/flash-cards/subjects");
  for (const s of list) $("subject").add(new Option(s.name, s.name));
  const saved = localStorage.getItem("fcSubject");
  if (list.some((s) => s.name === saved)) $("subject").value = saved;
  else if (list.length) $("subject").value = list.reduce((a, b) => (b.card_count > a.card_count ? b : a)).name;
}
$("subject").onchange = () => { localStorage.setItem("fcSubject", subject()); cards = []; loadHome(); };

/* Vježbanje */
let cards = [], idx = 0;
const card = () => cards[idx];

// ?primjer: one made-up card with a source, to show a filled margin. Not from the book.
const SAMPLE = {
  id: null, sample: true, page: 42, source: "poglavlje 1",
  question: "Po čemu se apoptoza razlikuje od nekroze kada je riječ o upalnoj reakciji?",
  answers: ["Apoptoza ne izaziva upalu: membrana ostaje cijela, a apoptotska tjelešca brzo uklone fagociti. Kod nekroze membrana puca, sadržaj ćelije izlazi i pokreće upalu."],
  passage: "U apoptozi ćelija se smanjuje i dijeli na tjelešca obavijena membranom, koja fagociti uklone prije nego što se sadržaj prolije. Zato okolno tkivo ne reaguje upalom. U nekrozi membrana gubi cjelovitost i sadržaj ćelije dospijeva u okolinu.",
};

async function start() {
  $("start").disabled = true;
  try {
    cards = await getJson(`/flash-cards/session?subject=${encodeURIComponent(subject())}&limit=${$("limit").value}`);
    if (new URLSearchParams(location.search).has("primjer")) cards.unshift(SAMPLE);
    idx = 0;
    if (!cards.length) { note("Za danas je sve urađeno."); location.hash = "#danas"; return; }
    show();
  } catch (e) { failed(e); location.hash = "#danas"; }
  finally { $("start").disabled = false; }
}
$("start").onclick = () => { cards = []; location.hash = "#vjezbaj"; };

function showMargin() {
  const c = card(), margin = $("margin");
  margin.textContent = "";
  if (c.source) margin.append(el("p", { textContent: c.source.charAt(0).toUpperCase() + c.source.slice(1) }));
  margin.append(el("p", { textContent: c.reps ? `Ponavljana ${c.reps}×` : "Nova kartica" }));
  if (!c.passage) return;
  margin.append(el("p", { className: "pageno", textContent: "str. " + c.page }));
  if (c.sample) margin.append(el("p", { textContent: "Primjer, nije citat iz knjige." }));
  // The passage is withheld until the student has tried.
  margin.append(c.open
    ? el("blockquote", {}, el("mark", { textContent: c.passage }))
    : el("p", { textContent: "Odlomak se otkriva uz odgovor." }));
}

function show() {
  stopRecording(true);
  $("done").hidden = true;
  for (const id of ["question", "margin", "actions", "count"]) $(id).hidden = false;
  const c = card();
  $("question").textContent = c.question;
  $("count").textContent = `Kartica ${idx + 1} od ${cards.length}`;
  $("bar").style.width = (idx / cards.length) * 100 + "%";
  $("menu").open = false;
  $("answer").value = "";
  $("info").textContent = "";
  $("answerArea").hidden = false;
  $("result").hidden = true;
  $("before").hidden = false;
  $("after").hidden = true;
  c.open = false;
  showMargin();
  window.scrollTo(0, 0);
  if (matchMedia("(pointer: fine)").matches) $("answer").focus();
}

function reveal({ verdict, mine, hint, suggested, only } = {}) {
  const c = card();
  c.open = true;
  stopRecording(true);
  const box = $("result");
  box.textContent = "";
  box.classList.toggle("two", !!mine);
  if (mine) {
    const column = el("div", {}, el("h2", { textContent: "Tvoj odgovor" }));
    if (verdict) column.append(verdict);
    column.append(el("p", { className: "mine", textContent: mine }));
    box.append(column);
  }
  const answer = el("div", { className: "ref" });
  answer.innerHTML = md((c.answers || []).join("\n") || "Odgovor nije pronađen u materijalu.");
  box.append(el("div", {}, el("h2", { textContent: "Referentni odgovor" }), answer));
  box.hidden = false;
  $("answerArea").hidden = true;
  $("before").hidden = true;
  $("after").hidden = false;
  $("hint").textContent = hint;
  document.querySelectorAll("[data-rating]").forEach((b) => {
    const r = Number(b.dataset.rating);
    b.classList.toggle("primary", r === suggested);
    b.disabled = only !== undefined && r !== only;
  });
  showMargin();
}

function finish() {
  for (const id of ["question", "margin", "answerArea", "result", "actions", "count"]) $(id).hidden = true;
  $("bar").style.width = "100%";
  $("doneText").textContent = "Serija je gotova.";
  $("done").hidden = false;
}
const next = () => { if (idx < cards.length - 1) { idx++; show(); } else finish(); };

$("reveal").onclick = () => reveal({ hint: "Odgovor je otkriven prije pokušaja, pa se računa kao Ponovo.", suggested: 1, only: 1 });
$("skip").onclick = next;
document.querySelectorAll("[data-rating]").forEach((b) => { b.onclick = next; });
document.querySelectorAll("[data-preview]").forEach((b) => { b.onclick = () => { $("menu").open = false; note(NOT_HERE); }; });

$("check").onclick = async () => {
  const c = card(), mine = $("answer").value.trim();
  if (!mine) { note("Prvo napiši ili snimi odgovor."); return; }
  if (c.sample) { note("Ovo je primjer kartice, pa se ne provjerava. Koristi „Prikaži odgovor“."); return; }
  $("check").disabled = true;
  $("check").textContent = "Provjeravam…";
  try {
    const r = await getJson(`/flash-cards/${c.id}/evaluate`, {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ user_answer: mine }),
    });
    if (c !== card()) return;
    const verdict = el("p", { className: "verdict " + (r.is_correct ? "right" : "wrong"), textContent: r.is_correct ? "Tačno" : "Nije tačno" });
    if (r.score != null) verdict.append(el("small", { textContent: r.score + " od 5" }));
    reveal({ verdict, mine, hint: "Prijedlog je označen, a ti odlučuješ.", suggested: r.suggested_rating });
  } catch (e) {
    if (c !== card()) return;
    failed(e);
    reveal({ mine, hint: "Provjera trenutno ne radi. Uporedi i sam ocijeni." });
  } finally {
    $("check").disabled = false;
    $("check").textContent = "Provjeri";
  }
};

/* Voice */
let recorder = null;
function recordingUI(on) {
  $("record").classList.toggle("recording", on);
  $("record").setAttribute("aria-pressed", String(on));
  $("recordLabel").textContent = on ? "Zaustavi" : "Snimi";
}
function stopRecording(discard = false) {
  if (!recorder) return;
  recorder.discard = discard;
  recorder.stop();
  recorder = null;
  recordingUI(false);
}
$("record").onclick = async () => {
  if (recorder) { stopRecording(); return; }
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    const rec = new MediaRecorder(stream), chunks = [];
    rec.ondataavailable = (e) => { if (e.data.size) chunks.push(e.data); };
    rec.onstop = async () => {
      stream.getTracks().forEach((t) => t.stop());
      if (rec.discard) return;
      const c = card();
      $("info").textContent = "Pretvaram govor u tekst…";
      try {
        const form = new FormData();
        form.append("audio", new Blob(chunks, { type: rec.mimeType || "audio/webm" }), "odgovor.webm");
        const data = await getJson("/voice/transcribe", { method: "POST", body: form });
        if (c !== card()) return;
        $("answer").value = (data.text || "").trim();
        $("info").textContent = $("answer").value ? "Uredi po potrebi i provjeri." : "Ništa nije prepoznato.";
      } catch (e) { $("info").textContent = ""; failed(e); }
    };
    recorder = rec;
    rec.start();
    recordingUI(true);
    $("info").textContent = "Snima se…";
  } catch { note("Mikrofon nije dostupan."); }
};

document.addEventListener("keydown", (e) => {
  if ($("practice").hidden || !$("done").hidden) return;
  if ((e.ctrlKey || e.metaKey) && e.key === "Enter" && !$("before").hidden) { e.preventDefault(); $("check").click(); return; }
  if (e.key === "Escape") { if ($("menu").open) $("menu").open = false; else location.hash = "#danas"; return; }
  if (e.ctrlKey || e.metaKey || e.altKey || e.target.closest("textarea, input, select")) return;
  if (/^[1-4]$/.test(e.key) && !$("after").hidden) document.querySelector(`[data-rating="${e.key}"]`).click();
});

/* One address per screen, so Back works. */
function route() {
  const view = location.hash.slice(1) || "danas";
  const practising = view === "vjezbaj";
  document.body.dataset.view = view;
  $("home").hidden = practising;
  $("practice").hidden = !practising;
  if (!practising) stopRecording(true);
  const soon = { pitaj: "Pitaj dolazi nakon tvoje ocjene izgleda.", biblioteka: "Biblioteka dolazi nakon tvoje ocjene izgleda." }[view];
  $("danas").hidden = !!soon;
  $("soon").hidden = !soon;
  $("soonTitle").textContent = soon || "";
  document.querySelectorAll(".nav a, .tabs a").forEach((a) => {
    if (a.hash === "#" + (soon ? view : "danas")) a.setAttribute("aria-current", "page");
    else a.removeAttribute("aria-current");
  });
  if (practising) { if (!cards.length) start(); }
  else window.scrollTo(0, 0);
}

await loadSubjects().catch(failed);
loadHome();
window.addEventListener("hashchange", route);
route();
