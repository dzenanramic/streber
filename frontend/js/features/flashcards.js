import { API_BASE } from "../config.js";
import { state, overlay, modal, answerEls, createFlashBtn, getFlashBtn, input } from "../state.js";
import { $, toast, esc, trapFocus } from "../utils/dom.js";
import { md } from "../utils/markdown.js";
import { apiDetail } from "../api/client.js";
import { setMenu } from "./menu.js";
import { setBusy } from "./chat.js";
import { showJob, hideJob } from "./jobBar.js";
import { currentSubject, loadStats, loadSubjects, subjectSelect } from "./subjects.js";
import { stopRecordingUI } from "./voice.js";
    export function resetCards() {}
    export function growAnswerBox() {
      const b = answerEls.box; if (!b) return;
      b.style.height = "auto";
      b.style.height = Math.min(b.scrollHeight, 160) + "px";
    }
    answerEls.box?.addEventListener("input", growAnswerBox);
    /* Iz bilo kog oblika odgovora izvuci ravnu listu kartica.
       Podržava:
       - {"Card questions": [ "<json niz>", "<json niz>", ... ]}  (Po jedan fajl = jedan string)
       - {"Card questions": "<json niz>"} (ili niz objekata / jedan objekat)
       - ogoljeni JSON niz, JSON u markdown bloku, tekst prije/poslije JSON-a
       - stringovi koji su pojedinačni JSON objekat kartice */
    export function collectCards(data) {
      const out = [];
      const visit = (node, depth) => {
        if (depth > 4 || node == null) return;
        if (Array.isArray(node)) { node.forEach((v) => visit(v, depth + 1)); return; }
        if (typeof node === "string") {
          const parsed = parseCardsPayload(node);
          if (parsed !== node) { visit(parsed, depth + 1); return; }
          if (node.trim()) out.push({ q: node, a: "", oblast: "", id: null });
          return;
        }
        if (typeof node === "object") {
          // objekat omotač: {"Card questions": ...} i sl.
          const vals = Object.values(node);
          const looksLikeCard = "pitanje" in node || "question" in node || "oblast" in node || "subject" in node;
          if (looksLikeCard) { out.push(node); return; }
          const nested = vals.filter((v) => Array.isArray(v) || (v && typeof v === "object"));
          if (nested.length) { nested.forEach((v) => visit(v, depth + 1)); return; }
          if (vals.some((v) => typeof v === "string")) { vals.forEach((v) => visit(v, depth + 1)); return; }
          out.push(node);
        }
      };
      visit(data, 0);
      return out;
    }

    export function normalizeCards(data) {
      return collectCards(data).map((c) => {
        if (typeof c === "string") return { id: null, q: c, a: "", oblast: "" };
        if (!c || typeof c !== "object") return { id: null, q: "", a: "", oblast: "" };
        const rawA = c.odgovor ?? c.answers ?? c.answer ?? c.back ?? c.a ?? c.definition ?? "";
        return {
          id: c.id ?? null, reps: c.reps ?? 0, due_at: c.due_at ?? null,
          oblast: c.oblast || c.subject || c.category || "",
          passage: c.passage || "", quote: c.quote_en || "", page: c.page ?? null, source: c.source || "",
          q: c.pitanje || c.question || c.front || c.q || c.term || "",
          a: Array.isArray(rawA) ? rawA : rawA || ""
        };
      }).filter((c) => c.q || c.a);
    }

    /* Vrati parsiran JSON, a ako string nije JSON vrati isti string (signal za sirovi tekst). */
    export function parseCardsPayload(data) {
      if (typeof data !== "string") return data;
      const s = data.trim().replace(/^```(?:json)?\s*/i, "").replace(/\s*```$/, "").trim();
      const attempt = (t) => { try { return JSON.parse(t); } catch { return undefined; } };
      let parsed = attempt(s);
      if (parsed === undefined) {
        const i = s.search(/[[{]/), j = Math.max(s.lastIndexOf("]"), s.lastIndexOf("}"));
        if (i !== -1 && j > i) parsed = attempt(s.slice(i, j + 1));
      }
      return parsed === undefined ? data : parsed;
    }
    export function showCard() {
      const c = state.cards[state.idx];
      if (!c) return;
      modal.classList.add("is-open-question");
      $("fcFront").textContent = c.q;
      $("fcBack").innerHTML = renderAnswer(c);
      const src = $("fcSource");
      src.hidden = !c.passage;
      src.textContent = "";
      if (c.passage) {
        const head = document.createElement("b");
        head.textContent = "Iz knjige, str. " + c.page + (c.source ? " · " + c.source : "");
        const quote = document.createElement("blockquote");
        quote.textContent = c.quote || c.passage;
        src.append(head, quote);
        if (c.quote && c.quote !== c.passage) {
          const label = document.createElement("b");
          label.textContent = "Automatski prijevod";
          const translated = document.createElement("p");
          translated.textContent = c.passage;
          src.append(label, translated);
        }
      }
      $("fcOblastFront").textContent = c.oblast;
      hideReference();
      answerEls.box.value = ""; growAnswerBox();
      answerEls.verdict.textContent = "";
      answerEls.verdict.hidden = true;
      answerEls.recordInfo.textContent = "";
      stopRecordingUI();
      const st=$("fcStatus"); if(st){ const due=c.due_at?new Date(c.due_at)<=new Date():false; st.dataset.state = c.reps?"reps":(due?"due":"new"); st.textContent = c.reps?("Ponavljana "+c.reps+"×"): (due?"Za ponavljanje":"Nova"); }
      hideEdit();
      showRating(c);
      updatePosition();
      const body=$("fcBody"); if(body) body.scrollTop = 0;
    }

    /* Counter, bar and navigation; the series can grow while a card is open. */
    function updatePosition() {
      const share = (state.idx + 1) / state.cards.length * 100;
      $("fcCount").textContent = (state.idx + 1) + " / " + state.cards.length;
      $("fcBar").style.width = share + "%";
      $("fcProgress").setAttribute("aria-valuenow", String(Math.round(share)));
      const isLast = state.idx >= state.cards.length - 1;
      $("fcPrev").disabled = state.idx === 0;
      $("fcNext").hidden = isLast;
      $("fcNext").disabled = isLast;
      const ns=$("fcNewSeries"); ns.hidden = !isLast; ns.classList.toggle("primary", isLast);
    }

    export function renderAnswer(c) {
      if (Array.isArray(c.a)) return c.a.length ? md(c.a.map(String).join("\n")) : '<span class="fc-empty">Odgovor nije pronađen u materijalu.</span>';
      return c.a ? md(c.a) : '<span class="fc-empty">Odgovor nije pronađen u materijalu.</span>';
    }

    /* Grading. The AI only suggests; only her click or key records it. */
    function showRating(c) {
      const box = $("fcRate");
      const open = c.revealed || c.suggested || c.selfGrade || c.graded;
      box.hidden = !open;
      if (!open) return;
      const chosen = c.graded || (c.revealed ? 1 : c.suggested);
      box.querySelectorAll("button").forEach((b) => {
        const r = Number(b.dataset.rating);
        b.classList.toggle("primary", r === chosen);
        b.disabled = !!c.graded || (c.revealed && r !== 1);
      });
      $("fcRateLabel").textContent = c.graded ? "Zabilježeno."
        : c.revealed ? "Odgovor je otkriven prije pokušaja, pa se računa kao Ponovo."
        : c.suggested ? "Prijedlog je označen, a ti odlučuješ:" : "Ocijeni se sama:";
    }
    export async function commitRating(c, rating) {
      if (!c || c.graded || c.saving || c.id == null) return;
      const value = c.revealed ? 1 : (rating || c.suggested);
      if (!value) return;
      c.saving = true;
      try {
        const res = await fetch(API_BASE + "/flash-cards/" + c.id + "/review", {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ rating: value, revealed: !!c.revealed, ...(c.attempt || {}) })
        });
        if (!res.ok) throw new Error(await apiDetail(res));
        const r = await res.json();
        c.graded = r.rating; c.reps = r.reps; c.due_at = r.due_at;
        // "Again" comes back at the end of this series, as a fresh attempt.
        if (r.rating === 1 && state.cards.includes(c)) {
          state.cards.push({ ...c, graded: 0, saving: false, revealed: false, suggested: 0,
                             attempted: false, attempt: null, selfGrade: false });
          if (state.cards[state.idx] === c) updatePosition();
        }
        if (state.cards[state.idx] === c) showRating(c);
        loadStats();
      } catch (e) {
        toast("Ocjena nije spremljena: " + e.message, "error");
      } finally { c.saving = false; }
    }
    async function rate(rating) {
      const c = state.cards[state.idx];
      await commitRating(c, rating);
      if (!c?.graded) return;
      if (state.idx < state.cards.length - 1) step(1);
      else toast("Serija je gotova.", "ok");
    }
    $("fcRate").querySelectorAll("button").forEach((b) => (b.onclick = () => rate(Number(b.dataset.rating))));
    export const step = (d) => {
      const next = Math.min(state.cards.length - 1, Math.max(0, state.idx + d));
      if (next === state.idx) return;
      state.idx = next;
      showCard();
    };
    export function hideReference() {
      $("fcReference").hidden = true;
      const b = $("fcShowAnswer"); if (b) { b.setAttribute("aria-expanded", "false"); b.textContent = "Prikaži odgovor"; }
    }
    export function toggleReference() {
      const box = $("fcReference"); const show = box.hidden;
      box.hidden = !show;
      const c = state.cards[state.idx];
      if (show && c && !c.attempted && !c.graded) { c.revealed = true; showRating(c); }
      const b = $("fcShowAnswer"); b.setAttribute("aria-expanded", String(show)); b.textContent = show ? "Sakrij odgovor" : "Prikaži odgovor";
      if (show) box.scrollIntoView({ block: "nearest" });
    }
    /* Card options: the three-dots dropdown in the card header. */
    const moreBtn = $("fcMoreBtn"), cardMenu = $("fcMenu");
    const menuItems = [...cardMenu.querySelectorAll("button")];
    function setCardMenu(open) {
      cardMenu.hidden = !open;
      moreBtn.setAttribute("aria-expanded", String(open));
      if (open) menuItems[0].focus(); else if (cardMenu.contains(document.activeElement)) moreBtn.focus();
    }
    moreBtn.onclick = () => setCardMenu(cardMenu.hidden);
    // Capture: the menu is closed before the chosen action runs.
    cardMenu.addEventListener("click", (e) => { if (e.target.closest("button")) { moreBtn.focus(); setCardMenu(false); } }, true);
    document.addEventListener("click", (e) => {
      if (!cardMenu.hidden && !cardMenu.contains(e.target) && !moreBtn.contains(e.target)) setCardMenu(false);
    });
    cardMenu.addEventListener("keydown", (e) => {
      const at = menuItems.indexOf(document.activeElement), n = menuItems.length;
      if (e.key === "Escape" || e.key === "Tab") {
        // Esc closes only the menu, not the whole card.
        e.preventDefault(); e.stopPropagation(); moreBtn.focus(); setCardMenu(false);
      } else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault(); menuItems[(at + (e.key === "ArrowDown" ? 1 : n - 1)) % n].focus();
      }
    });
    export function hideEdit() {
      setCardMenu(false);
      const sec = $("fcEditSection"); if (sec) sec.hidden = true;
      const m = $("fcEditMsg"); if (m) m.textContent = "";
    }
    function dropFromSeries(id) {
      const before = state.cards.slice(0, state.idx).filter((c) => c.id !== id).length;
      state.cards = state.cards.filter((c) => c.id !== id);
      state.idx = Math.max(0, Math.min(before, state.cards.length - 1));
    }
    export function openCards() {
      state.lastFocus = document.activeElement;
      overlay.classList.add("open");
      document.body.style.overflow = "hidden";
      setTimeout(() => answerEls.box.focus(), 60);
    }
    export function closeCards() {
      stopRecordingUI();
      if (!overlay.classList.contains("open")) return;
      overlay.classList.remove("open");
      document.body.style.overflow = "";
      if (state.lastFocus && document.contains(state.lastFocus)) state.lastFocus.focus(); else input.focus();
    }
    export const FC_LIMIT_KEY = "streber.fcLimit";
    export const fcLimitInputs = [...document.querySelectorAll('input[name="fcLimit"]')];
    export function currentLimit() { return Number(fcLimitInputs.find((i) => i.checked)?.value || 10); }
    export function persistLimit() { try { localStorage.setItem(FC_LIMIT_KEY, String(currentLimit())); } catch {} }
    export function restoreLimit() {
      let saved = ""; try { saved = localStorage.getItem(FC_LIMIT_KEY); } catch {}
      const match = fcLimitInputs.find((i) => i.value === saved);
      if (match) match.checked = true;
    }
    fcLimitInputs.forEach((i) => i.addEventListener("change", persistLimit));
    restoreLimit();
    /* Create: POST /flash-cards/stream?subject=… — SSE stream, progress fajl po fajl */
    export async function createFlashCards() {
      if (state.busy) return;
      const subject = currentSubject();
      if (!subject) { toast("Prvo izaberi ili dodaj predmet.", "error"); return; }
      setMenu(false);
      if (!confirm("Ovo pravi kartice iz ispitnih fajlova, ne iz udžbenika, i može udvostručiti postojeće. Nastaviti?")) return;
      setBusy(true);
      createFlashBtn.classList.add("loading");
      showJob("Krećem s izradom pitanja za predmet '" + subject + "'…");
      try {
        const res = await fetch(API_BASE + "/flash-cards/stream?subject=" + encodeURIComponent(subject), { method: "POST" });
        if (!res.ok) throw new Error(await apiDetail(res));
        const reader = res.body.getReader();
        const decoder = new TextDecoder();
        let buffer = "", done = null;
        while (true) {
          const { value, done: streamDone } = await reader.read();
          if (streamDone) break;
          buffer += decoder.decode(value, { stream: true });
          const lines = buffer.split("\n");
          buffer = lines.pop();
          for (const line of lines) {
            if (!line.startsWith("data:")) continue;
            let ev;
            try { ev = JSON.parse(line.slice(5).trim()); } catch { continue; }
            if (ev.event === "start") {
              showJob(`Pronađeno ${ev.total_files} fajlova. Počinjem…`, 0, ev.total_files);
            } else if (ev.event === "file") {
              showJob(`Fajl ${ev.index}/${ev.total}: ${ev.file} — ${ev.stage}…`, ev.index - 1, ev.total);
            } else if (ev.event === "file_done") {
              const extra = ev.status === "done"
                ? `+${ev.file_created} kartica`
                : `greška: ${ev.error}`;
              showJob(`Fajl ${ev.index}/${ev.total}: ${ev.file} — ${extra} (ukupno ${ev.created})`,
                ev.index, ev.total);
            } else if (ev.event === "done") {
              done = ev;
            }
          }
        }
        if (done) {
          showJob("Gotovo.", done.total_files, done.total_files);
          toast("✅ " + done.message, done.errors.length ? "" : "ok");
          if (done.errors.length) toast("Greške: " + done.errors.join(" | ").slice(0, 200), "error");
        } else {
          toast("Kartice su kreirane.", "ok");
        }
        await loadSubjects();
      } catch (e) {
        toast(e.message || "Greška pri kreiranju kartica.", "error");
      } finally {
        createFlashBtn.classList.remove("loading");
        setBusy(false);
        setTimeout(hideJob, 4000);
      }
    }
    /* Get: GET /flash-cards?subject=… — dohvati sačuvane kartice i prikaži ih u modalu */
    export async function getFlashCards() {
      if (state.busy) return;
      const subject = currentSubject();
      if (!subject) { toast("Prvo izaberi ili dodaj predmet.", "error"); return; }
      // A picked chapter narrows the practice; "Sva poglavlja" is the daily review.
      const section = $("genChapter").selectedOptions[0]?.dataset.section;
      if (section) return practiceChapter(section);
      setBusy(true);
      getFlashBtn.classList.add("loading");
      try {
        const limit = currentLimit();
        const res = await fetch(API_BASE + "/flash-cards/session?subject=" + encodeURIComponent(subject) + "&limit=" + limit);
        if (!res.ok) throw new Error(await apiDetail(res));
        const data = await res.json();
        state.cards = normalizeCards(data);
        if (state.cards.length) {
          state.idx = 0; resetCards(); showCard(); openCards();
        } else {
          toast("Za danas je sve urađeno. Nove kartice možeš zatražiti u razgovoru.", "ok");
        }
      } catch (e) {
        toast(e.message || "Greška pri dohvaćanju kartica.", "error");
      } finally {
        getFlashBtn.classList.remove("loading");
        setBusy(false);
      }
    }
    export async function practiceChapter(sectionId) {
      try {
        const limit = document.querySelector('input[name="fcLimit"]:checked')?.value || 20;
        const res = await fetch(API_BASE + "/flash-cards/chapter?section_id=" + sectionId + "&limit=" + limit);
        if (!res.ok) throw new Error(await apiDetail(res));
        const cards = normalizeCards(await res.json());
        if (!cards.length) return toast("Ovo poglavlje još nema kartica. Napravi nove.", "ok");
        state.cards = cards; state.idx = 0; resetCards(); showCard(); openCards();
      } catch (e) { toast(e.message || "Greška pri dohvaćanju kartica.", "error"); }
    }
    export async function practiceCards(ids) {
      try {
        const query = ids.slice(0, 100).map((i) => "ids=" + i).join("&");
        const res = await fetch(API_BASE + "/flash-cards/by-ids?" + query);
        if (!res.ok) throw new Error(await apiDetail(res));
        state.cards = normalizeCards(await res.json());
        if (state.cards.length) { state.idx = 0; showCard(); openCards(); }
      } catch (e) { toast(e.message || "Greška pri dohvaćanju kartica.", "error"); }
    }
    answerEls.check.onclick = async () => {
      const c = state.cards[state.idx];
      const userAnswer = answerEls.box.value.trim();
      if (!userAnswer) { toast("Prvo napiši ili snimi odgovor.", "error"); return; }
      if (!c || c.id == null) { toast("Kartica nema ID — osvježi seriju kartica.", "error"); return; }
      const btn=answerEls.check; const orig=btn.textContent; btn.disabled=true; btn.textContent="Ocjenjujem…";
      answerEls.verdict.hidden = false;
      answerEls.verdict.textContent = "Ocjenjivanje…";
      c.attempted = true;
      c.attempt = { user_answer: userAnswer };
      try {
        const res = await fetch(API_BASE + "/flash-cards/" + c.id + "/evaluate", {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ user_answer: userAnswer })
        });
        if (!res.ok) throw new Error(await apiDetail(res));
        const r = await res.json();
        const pct = Math.round((r.probability ?? 0) * 100);
        const verdict = r.is_correct ? "Tačno" : "Nije tačno";
        const score = r.score != null ? Math.min(5, Math.max(1, Math.round(Number(r.score)))) : null;
        const scoreCls = score == null ? "" : score >= 4 ? "score-high" : score === 3 ? "score-mid" : "score-low";
        const wordCls = scoreCls || (r.is_correct ? "score-high" : "score-low");
        const scoreBadge = score != null ? '<span class="fc-verdict-score ' + scoreCls + '">Ocjena ' + score + '/5</span>' : "";
        answerEls.verdict.innerHTML =
          '<div class="fc-verdict-head"><strong class="fc-verdict-word ' + wordCls + '">' + verdict + '</strong>' + scoreBadge +
          '<span class="fc-verdict-pct">sigurnost ' + pct + '%</span></div>' +
          (r.reference_answer ? '<div class="fc-verdict-ref"><strong>Referentni odgovor:</strong> ' + md(r.reference_answer) + '</div>' : "");
        c.suggested = r.suggested_rating;
        c.attempt = { user_answer: userAnswer, probability: r.probability, score: score };
        if (r.reference_answer) { c.a = r.reference_answer; $("fcBack").innerHTML = renderAnswer(c); }
        $("fcReference").hidden = false;
        showRating(c);
        $("fcRate").querySelector(".primary")?.focus();
      } catch (e) {
        answerEls.verdict.textContent = "Ocjenjivanje trenutno ne radi. Uporedi s odgovorom i ocijeni se sama.";
        c.selfGrade = true;
        $("fcReference").hidden = false;
        showRating(c);
        toast(e.message || "Provjera nije uspjela.", "error");
      } finally { btn.disabled=false; btn.textContent=orig; }
    };
    answerEls.box.addEventListener("keydown",(e)=>{ if((e.ctrlKey||e.metaKey)&&e.key==="Enter"){e.preventDefault(); answerEls.check.click();} });
    $("fcShowAnswer").onclick = toggleReference;
    $("fcPrev").onclick = () => step(-1);
    $("fcNext").onclick = () => step(1);
    $("fcNewSeries").onclick = getFlashCards;
    $("fcDue").onclick = async (ev) => { const b=ev.currentTarget; const orig=b.textContent; b.disabled=true; b.textContent="Učitavanje…"; try{ const subject=currentSubject(); const res=await fetch(API_BASE+"/flash-cards/due?limit=20"+(subject?"&subject="+encodeURIComponent(subject):"")); if(!res.ok) throw new Error(await apiDetail(res)); const data=await res.json(); state.cards=normalizeCards(data); if(state.cards.length){state.idx=0;resetCards();showCard();openCards();} else toast("Nema kartica za ponavljanje.", "error"); }catch(e){ toast(e.message||"Učitavanje nije uspjelo.","error"); } finally{b.disabled=false;b.textContent=orig;} };
    $("fcEditBtn")?.addEventListener("click",()=>{ const sec=$("fcEditSection"); if(sec && !sec.hidden){ hideEdit(); return; } const c=state.cards[state.idx]; if(!c||c.id==null){toast("Kartica nema ID.","error");return;} $("fcEditQ").value=c.q||""; $("fcEditA").value=c.a||(Array.isArray(c.answers)?c.answers[0]:"")||""; $("fcEditMsg").textContent=""; sec.hidden=false; sec.scrollIntoView({block:"nearest"}); $("fcEditQ").focus(); });
    $("fcEditCancel")?.addEventListener("click",()=>{ hideEdit(); });
    $("fcEditForm")?.addEventListener("submit",async(e)=>{ e.preventDefault(); const c=state.cards[state.idx]; if(!c||c.id==null)return; const q=$("fcEditQ").value.trim(), a=$("fcEditA").value.trim(); if(!q||!a){$("fcEditMsg").textContent="Pitanje i odgovor su obavezni.";return;} $("fcEditSave").disabled=true; try{ const r=await fetch(API_BASE+"/flash-cards/"+c.id,{method:"PUT",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:q,answers:[a]})}); if(!r.ok)throw new Error(await apiDetail(r)); const u=await r.json(); c.q=u.question||q; c.a=a; hideEdit(); showCard(); toast("Kartica spremljena.","ok"); }catch(err){$("fcEditMsg").textContent=err.message;} finally{$("fcEditSave").disabled=false;} });
    $("fcDeleteBtn")?.addEventListener("click",async()=>{ const c=state.cards[state.idx]; if(!c||c.id==null){toast("Kartica nema ID.","error");return;} if(!confirm("Ukloni ovu karticu?"))return; try{ const r=await fetch(API_BASE+"/flash-cards/"+c.id,{method:"DELETE"}); if(!r.ok&&r.status!==204)throw new Error(await apiDetail(r)); dropFromSeries(c.id); if(!state.cards.length){closeCards();toast("Nema više kartica.","ok");return;} showCard(); toast("Kartica uklonjena. Možeš je vratiti u Biblioteci.","ok"); loadStats(); }catch(err){toast(err.message||"Brisanje nije uspjelo.","error");} });
    $("fcReportBtn").onclick = async () => {
      const c = state.cards[state.idx];
      if (!c || c.id == null) return;
      const note = prompt("Šta nije u redu s karticom? (može ostati prazno)");
      if (note === null) return;
      try {
        const res = await fetch(API_BASE + "/flash-cards/" + c.id + "/report", {
          method: "POST", headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ note })
        });
        if (!res.ok) throw new Error(await apiDetail(res));
        dropFromSeries(c.id);
        toast("Kartica je prijavljena i više se ne prikazuje.", "ok");
        loadStats();
        if (!state.cards.length) { closeCards(); return; }
        showCard();
      } catch (e) { toast(e.message || "Prijava nije uspjela.", "error"); }
    };
    $("fcClose").onclick = closeCards;
    overlay.addEventListener("click", (e) => { if (e.target === overlay) closeCards(); });

    document.addEventListener("keydown", (e) => {
      if (!overlay.classList.contains("open")) return;
      if (e.key === "Escape") { closeCards(); return; }
      if (e.target.closest("textarea, input, select")) return;
      if (e.key === "ArrowRight") step(1);
      else if (e.key === "ArrowLeft") step(-1);
      else if (/^[1-4]$/.test(e.key) && !$("fcRate").hidden) rate(Number(e.key));
    });
    document.addEventListener("keydown",e=>{ ["genOverlay","subjOverlay","confirmOverlay"].forEach(id=>{const o=$(id); if(o&&!o.hidden){ trapFocus(o,e); if(e.key==="Escape"){o.hidden=true;o.classList.remove("open");} }}); if(overlay.classList.contains("open")) trapFocus(modal,e); });
    createFlashBtn.onclick = createFlashCards;
    getFlashBtn.onclick = getFlashCards;
