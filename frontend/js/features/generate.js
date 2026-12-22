/* Cards on request: from a chat message, a chapter, or a chat answer. */
import { API_BASE } from "../config.js";
import { state } from "../state.js";
import { $, toast, stampNow } from "../utils/dom.js";
import { apiDetail } from "../api/client.js";
import { addMessage, addError, persist, scrollDown, setBusy } from "./chat.js";
import { practiceCards } from "./flashcards.js";
import { currentSubject, loadStats, loadSubjects } from "./subjects.js";
import { showView } from "./views.js";

const REQUEST = /(napravi|kreiraj|generi[sš]i|daj|ho[cć]u|[zž]elim|trebaju)[^.?!]*\bkartic/i;
const QUIZ = /\b(daj|postavi|ho[cć]u|[zž]elim|treba|napravi|mo[zž]e[sš]|izvuci)\b[^.?!]*\bpitanj|\b(ispitaj|propitaj|pitaj) me\b|\bkviz/i;
export const isQuizRequest = (text) => QUIZ.test(text);
export const isCardRequest = (text) => REQUEST.test(text);

async function postJson(path, body) {
  const res = await fetch(API_BASE + path, {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
  if (!res.ok) throw new Error(await apiDetail(res));
  return res;
}

function actions(message, buttons) {
  const row = document.createElement("div");
  row.className = "gen-actions";
  buttons.forEach(([label, onClick]) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "btn";
    b.textContent = label;
    b.onclick = () => { if (!state.busy) onClick(row); };
    row.appendChild(b);
  });
  message.appendChild(row);
  scrollDown();
  return row;
}

const say = (text) => addMessage("assistant", text).m;
// A running job is only saved to the chat history once it has finished.
const working = (text) => addMessage("assistant", text, { save: false }).m;

/* Questions on request: a quiz from the deck, topped up from the textbook. */
export async function startQuiz(request) {
  try {
    const quiz = await (await postJson("/generate/quiz", {
      request, subject: currentSubject() || "patologija",
    })).json();
    const ids = quiz.cards.map((c) => c.id);
    if (quiz.as_list) showList(quiz);
    for (const part of quiz.parts) {
      const missing = part.count - part.found;
      if (missing <= 0) continue;
      const about = part.subject + (part.topic ? " (" + part.topic + ")" : "");
      if (part.topic && !quiz.as_list) {
        ids.push(...await requestCards("napravi kartice: " + part.topic, false, part.subject, Math.min(30, missing)));
      } else {
        say("Za " + about + " imam samo " + part.found + " od " + part.count + " traženih pitanja.");
      }
    }
    if (quiz.as_list || !ids.length) return;
    const summary = quiz.parts.map((p) => p.subject + (p.topic ? " (" + p.topic + ")" : "")).join(", ");
    const text = "Kviz: " + ids.length + " pitanja — " + summary + ".";
    actions(say(text), [["Otvori kviz", () => practiceCards(ids)]]);
    practiceCards(ids);
  } catch (e) {
    addError(e.message || "Kviz nije napravljen.", request);
  }
}

/* A written list, answers hidden until asked for. */
function showList(quiz) {
  if (!quiz.cards.length) return;
  const numbered = (field) => quiz.cards.map((c, i) => (i + 1) + ". " + c[field]).join("\n");
  const message = say(numbered("question"));
  actions(message, [["Prikaži odgovore", (row) => { row.remove(); say(numbered("answer")); }]]);
}

export async function requestCards(request, mayAsk = true, subject = currentSubject() || "patologija", count = 15) {
  try {
    const plan = await (await postJson("/generate/topic", {
      request, may_ask: mayAsk, subject,
    })).json();
    if (plan.type === "choose") {
      actions(say(plan.question), plan.options.map((o) => [o.label, async (row) => {
        row.remove();
        addMessage("user", o.label);
        setBusy(true);
        try { await requestCards(o.request, false, subject, count); } finally { setBusy(false); }
      }]));
    } else if (plan.type === "not_covered") {
      say("Udžbenik za predmet „" + subject + "“ ne pokriva temu „" + plan.title + "“. Ako si mislila na drugi predmet, promijeni ga gore.");
    } else if (plan.type === "not_imported") {
      say("Za predmet „" + plan.subject + "“ još nema uvezenog udžbenika.");
    } else {
      return await generate(plan.title, plan.section_ids, count);
    }
  } catch (e) {
    addError(e.message || "Kartice nisu napravljene.", request);
  }
  return [];
}

async function generate(title, sectionIds, count = 15) {
  const message = working("Pravim kartice: " + title + "…");
  const bubble = message.querySelector(".bubble");
  const show = (text) => { bubble.textContent = text; scrollDown(); };
  const ids = [];
  let early = null;
  const res = await postJson("/generate/cards", {
    section_ids: sectionIds, count,
  });
  const reader = res.body.getReader(), decoder = new TextDecoder();
  let buffer = "", summary = null, failed = "";
  for (;;) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    const events = buffer.split("\n\n");
    buffer = events.pop();
    for (const chunk of events) {
      if (!chunk.startsWith("data:")) continue;
      const ev = JSON.parse(chunk.slice(5));
      if (ev.event === "progress") show(ev.message + " · " + ids.length + " kartica");
      else if (ev.event === "cards") {
        ids.push(...ev.ids);
        show("Napravljeno " + ids.length + " kartica…");
        if (!early) early = actions(message, [["Vježbaj ove odmah", () => practiceCards(ids)]]);
      } else if (ev.event === "error") failed = ev.message;
      else if (ev.event === "done") summary = ev;
    }
  }
  early?.remove();
  const coverage = summary
    ? " Obrađeno " + summary.sections_done + " od " + summary.sections_total + " sekcija." : "";
  const result = title + ": " + ids.length + " novih kartica." + coverage + (failed ? " " + failed : "");
  show(result);
  persist("assistant", result, stampNow());
  const buttons = [];
  if (ids.length) buttons.push(["Vježbaj ove kartice", () => practiceCards(ids)]);
  if (summary?.more || failed) {
    buttons.push(["Još kartica", async (row) => {
      row.remove();
      setBusy(true);
      try { await generate(title, sectionIds, count); }
      catch (e) { toast(e.message, "error"); }
      finally { setBusy(false); }
    }]);
  }
  actions(message, buttons);
  await loadSubjects();
  loadStats();
  return ids;
}

async function guarded(title, sectionIds) {
  showView("chat");
  setBusy(true);
  try { await generate(title, sectionIds); }
  catch (e) { addError(e.message || "Kartice nisu napravljene."); }
  finally { setBusy(false); }
}

/* After an ordinary answer: cards from the textbook sections it was built on. */
export function offerCards(message, sources) {
  const ids = [...new Set((sources || []).map((s) => s.section_id).filter(Boolean))].slice(0, 4);
  if (!ids.length) return;
  const first = sources.find((s) => s.section_id);
  actions(message, [["Napravi kartice iz ovoga", (row) => {
    row.remove();
    const chapter = chapters.find((c) => c.section_ids.includes(first.section_id));
    guarded(chapter ? chapter.title : "iz odgovora", ids);
  }]]);
}

let chapters = [];
let loading = 0;
async function loadChapters() {
  const subject = currentSubject(), request = ++loading;
  let found = [];
  if (subject) {
    try {
      const res = await fetch(API_BASE + "/generate/chapters?subject=" + encodeURIComponent(subject));
      if (res.ok) found = await res.json();
    } catch { /* the picker stays hidden */ }
  }
  if (request !== loading) return; // the subject changed again meanwhile
  chapters = found;
  const select = $("genChapter");
  const picked = select.selectedOptions[0]?.dataset.section; // kept while the subject stays
  select.textContent = "";
  select.add(new Option("Sva poglavlja", ""));
  const books = new Set(chapters.map((c) => c.book));
  chapters.forEach((c, i) => {
    const option = new Option(c.number + ". " + c.title + (books.size > 1 ? " (" + c.book + ")" : "")
      + (c.cards ? " · kartica: " + c.cards : ""), i);
    option.dataset.section = c.section_ids[0];
    select.add(option);
    if (option.dataset.section === picked) option.selected = true;
  });
  $("genChapterWrap").hidden = !chapters.length;
  showGenerateButton();
  $("genNoBook").hidden = !subject || !!chapters.length;
}
$("genChapterBtn").onclick = () => {
  if (state.busy) return;
  const picked = $("genChapter").value;
  const chapter = picked && chapters[Number(picked)];
  if (chapter) guarded(chapter.number + ". " + chapter.title, chapter.section_ids);
};
// New cards are made for one chapter, so the button needs one to be picked.
function showGenerateButton() {
  $("genChapterBtn").hidden = !$("genChapter").value;
}
$("genChapter").onchange = showGenerateButton;
document.addEventListener("subjectschanged", loadChapters);
