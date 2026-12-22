import { API_BASE, WAIT_TEXTS } from "../config.js";
import { state, transcript, welcome, input, sendBtn, createFlashBtn, getFlashBtn, toastEl } from "../state.js";
import { $, toast, esc, stampNow } from "../utils/dom.js";
import { md, strongFirst } from "../utils/markdown.js";
import { COPY_ICON, DONE_ICON, RETRY_ICON, ERROR_ICON, miniButton, copyText } from "../utils/clipboard.js";
import { setMenu } from "./menu.js";
import { isCardRequest, isQuizRequest, startQuiz, requestCards, offerCards } from "./generate.js";
import { currentSubject } from "./subjects.js";
    export function setBusy(v) {
      state.busy = v;
      syncNewChat();
      input.disabled = v;
      createFlashBtn.disabled = v;
      getFlashBtn.disabled = v;
      document.body.classList.toggle("is-busy", v);
      updateSend();
      if (!v) stopWait();
    }
    export function updateSend() { sendBtn.disabled = state.busy || !input.value.trim(); }
    export function syncNewChat(){ const b=document.getElementById("newChatBtn"); if(b) b.disabled = state.busy || !state.history.length; }
    document.getElementById("newChatBtn")?.addEventListener("click",()=>{ if(state.busy||!state.history.length) return; doClear(); input.focus(); syncNewChat(); });

    export function startWait(el){el.textContent=WAIT_TEXTS[0];}
    export function stopWait() { clearInterval(state.waitCycle); state.waitCycle = null; }

    export function nearBottom(){return transcript.scrollHeight-transcript.scrollTop-transcript.clientHeight<120;}
    export function scrollDown(force){ if(force||nearBottom()) requestAnimationFrame(()=>transcript.scrollTo({top:transcript.scrollHeight,behavior:"smooth"})); }
    export function showWelcome(show) {
      if (welcome) welcome.style.display = show ? "" : "none";
    }

    /* Messages */
    export function addMessage(role, text, { pending = false, save = true, stamp } = {}) {
      showWelcome(false);
      const m = document.createElement("div");
      m.className = "msg " + role;

      const who = document.createElement("div");
      who.className = "who";
      who.textContent = "";

      const bubble = document.createElement("div");
      bubble.className = "bubble";

      const meta = document.createElement("div");
      meta.className = "meta";
      const t = document.createElement("time");
      t.textContent = stamp || stampNow();
      meta.append(t);

      if (pending) {
        bubble.innerHTML = '<div class="waiting"><span class="dots" aria-hidden="true"><span></span><span></span><span></span></span><span class="waiting-text" role="status"></span></div>';
        startWait(bubble.querySelector(".waiting-text"));
      } else {
        fill(m, bubble, meta, role, text);
        if (save) persist(role, text, t.textContent);
      }
      m.append(who, bubble, meta);
      transcript.appendChild(m);
      scrollDown();
      return { m, bubble, meta, t };
    }

    export function fill(m, bubble, meta, role, text) {
      if (role === "assistant") bubble.innerHTML = strongFirst(md(text)); else bubble.textContent = text;
      if (role === "assistant" && !meta.querySelector(".mini")) {
        const c = miniButton("", COPY_ICON);
        c.setAttribute("aria-label", "Kopiraj odgovor");
        c.onclick = () => copyText(text, c);
        meta.append(c);
      }
    }

    /* Greška ostaje u toku razgovora (vidljiva i nakon što toast nestane), sa opcijom Ponovi */
    export function addError(message, question) {
      showWelcome(false);
      const m = document.createElement("div");
      m.className = "msg assistant error";

      const who = document.createElement("div");
      who.className = "who";
      who.textContent = "";

      const bubble = document.createElement("div");
      bubble.className = "bubble";
      bubble.innerHTML = ERROR_ICON + "<div>" + esc(message) + "</div>";

      const meta = document.createElement("div");
      meta.className = "meta";
      const t = document.createElement("time");
      t.textContent = stampNow();
      meta.append(t);

      if (question) {
        const r = miniButton("", RETRY_ICON);
        r.classList.add("visible");
        r.onclick = () => { m.remove(); send(question); };
        meta.append(r);
      }
      m.append(who, bubble, meta);
      transcript.appendChild(m);
      scrollDown();
    }

    export function persist(role, text, stamp, sources) {
      state.history.push({ role, text, stamp, ...(sources&&sources.length?{sources}:{}) });
      state.history = state.history.slice(-60);
      syncNewChat();
      try { localStorage.setItem("razgovor", JSON.stringify(state.history)); } catch { }
    }

    export function restore() {
      if (!state.history.length) { showWelcome(true); return; }
      state.history.forEach((h) => {
        if (h && typeof h.text === "string") { const r=addMessage(h.role === "user" ? "user" : "assistant", h.text, { save: false, stamp: h.stamp }); if(h.sources&&h.sources.length&&r&&r.m){const d=document.createElement("div");d.className="sources";d.setAttribute("aria-label","Izvori");h.sources.forEach(n=>{const c=document.createElement("span");c.className="src-chip";c.textContent=n;d.appendChild(c);});r.m.appendChild(d);} }
      });
      transcript.scrollTop = transcript.scrollHeight;
    }

    export let clearSnapshot=null;
    export function doClear(){ clearSnapshot=[...state.history]; state.history=[]; syncNewChat(); localStorage.removeItem("razgovor"); transcript.querySelectorAll(".msg").forEach(n=>n.remove()); showWelcome(true); toast("Razgovor obrisan. Vrati ga iz donje poruke?","ok"); const b=document.createElement("button");b.type="button";b.className="btn";b.textContent="Vrati razgovor";b.onclick=()=>{state.history=clearSnapshot||[];try{localStorage.setItem("razgovor",JSON.stringify(state.history));}catch{} transcript.querySelectorAll(".msg").forEach(n=>n.remove());restore();toast("Razgovor vraćen.","ok");b.remove();}; toastEl.appendChild(document.createTextNode(" ")); toastEl.appendChild(b); input.focus(); }
    $("clearBtn").onclick = () => { setMenu(false); if(state.busy||!state.history.length) return; const c=$("confirmOverlay"); if(c){c.hidden=false; $("confirmYes").onclick=()=>{c.hidden=true;doClear();}; $("confirmNo").onclick=()=>{c.hidden=true;input.focus();}; $("confirmNo").focus();} else doClear(); };
    /* Send */
    export async function send(prefill) {
      const text = (prefill || input.value).trim();
      if (!text || state.busy) return;

      setBusy(true);
      addMessage("user", text);
      input.value = "";
      input.style.height = "auto";
      updateSend();

      const quiz = isQuizRequest(text);
      if (quiz || isCardRequest(text)) {
        try { await (quiz ? startQuiz(text) : requestCards(text)); }
        finally { setBusy(false); input.focus(); }
        return;
      }

      const pending = addMessage("assistant", "", { pending: true });
      try {
        const res = await fetch(API_BASE + "/question/stream", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ text, subject: currentSubject() || null })
        });
        if (!res.ok) throw new Error("Greška " + res.status + ".");
        let answer="", sources=[];
        if (res.body && res.headers.get("content-type")?.includes("text/event-stream")) {
          const reader=res.body.getReader(), dec=new TextDecoder(); let buf="";
          while(true){ const {done,value}=await reader.read(); if(done)break; buf+=dec.decode(value,{stream:true});
            const parts=buf.split("\n\n"); buf=parts.pop()||""; parts.forEach(ev=>{ const line=ev.split("\n").find(l=>l.startsWith("data:")); if(!line)return; try{const d=JSON.parse(line.slice(5)); if(d.type==="chunk")answer+=d.text; if(d.type==="sources")sources=d.sources||[];}catch{} }); }
        } else { const data=await res.json(); answer=typeof data==="string"?data:(data.answer||""); sources=data.sources||[]; }
        const srcNames = sources.map(x=>x.file_name||x.file_path||"?").filter((v,i,a)=>a.indexOf(v)===i);

        stopWait();
        fill(pending.m, pending.bubble, pending.meta, "assistant", answer);
        persist("assistant", answer, pending.t.textContent, srcNames); if(srcNames.length&&pending.m){const d=document.createElement("div");d.className="sources";d.setAttribute("aria-label","Izvori");srcNames.forEach(n=>{const c=document.createElement("span");c.className="src-chip";c.textContent=n;d.appendChild(c);});pending.m.appendChild(d);}
        offerCards(pending.m, sources);
        scrollDown();
      } catch (e) {
        stopWait();
        pending.m.remove();
        const msg = (e instanceof TypeError)
          ? "Server nije pokrenut (" + API_BASE + ")."
          : (e.message || "Greška pri slanju.");
        addError(msg, text);

      } finally {
        setBusy(false);
        input.focus();
      }
    }
    /* Wiring */
    input.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); send(); }
    });
    input.addEventListener("input", () => {
      input.style.height = "auto";
      input.style.height = Math.min(input.scrollHeight, 170) + "px";
      updateSend();
    });
    sendBtn.onclick = () => send();
    $("prompts")?.querySelectorAll(".prompt,.starter").forEach((b) => (b.onclick = () => {
      const q = (b.querySelector("span:last-child")?.textContent || b.textContent).trim();
      input.value = q;
      input.dispatchEvent(new Event("input"));
      send();
    }));
