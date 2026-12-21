import { API_BASE } from "../config.js";
import { state, answerEls } from "../state.js";
import { $, toast } from "../utils/dom.js";
import { apiDetail } from "../api/client.js";
import { growAnswerBox } from "./flashcards.js";
    export function stopRecordingUI() {
      if (state.mediaRecorder && state.mediaRecorder.state !== "inactive") { try { state.mediaRecorder.stop(); } catch {} }
      state.mediaRecorder = null;
      answerEls.record.classList.remove("is-recording");
      const lbl = $("fcRecordLabel"); if (lbl) lbl.textContent = "Snimi odgovor";
      answerEls.record.setAttribute("aria-pressed", "false");
    }
    answerEls.record.onclick = async () => {
      if (state.mediaRecorder) { stopRecordingUI(); return; }
      try {
        state.recStream = await navigator.mediaDevices.getUserMedia({ audio: true });
        state.mediaRecorder = new MediaRecorder(state.recStream);
        state.recChunks = [];
        state.mediaRecorder.ondataavailable = (e) => { if (e.data.size) state.recChunks.push(e.data); };
        const recMime = state.mediaRecorder.mimeType || "";
        state.mediaRecorder.onstop = async () => {
          const mime = recMime;
          state.mediaRecorder = null;
          if (state.recStream) state.recStream.getTracks().forEach((tr) => tr.stop());
          answerEls.record.classList.remove("is-recording");
          const lbl2 = $("fcRecordLabel"); if (lbl2) lbl2.textContent = "Snimi odgovor";
          answerEls.record.setAttribute("aria-pressed", "false");
          answerEls.recordInfo.textContent = "Transkripcija…";
          try {
            const blob = new Blob(state.recChunks, { type: mime || "audio/webm" });
            const fd = new FormData();
            fd.append("audio", blob, "odgovor.webm");
            const res = await fetch(API_BASE + "/voice/transcribe", { method: "POST", body: fd });
            if (!res.ok) throw new Error(await apiDetail(res));
            const data = await res.json();
            answerEls.box.value = (data.text || "").trim(); growAnswerBox();
            answerEls.recordInfo.textContent = answerEls.box.value ? "Uredi po potrebi i provjeri." : "Ništa nije prepoznato — probaj opet.";
          } catch (e) {
            answerEls.recordInfo.textContent = "";
            toast(e.message || "Transkripcija nije uspjela.", "error");
          }
        };
        state.mediaRecorder.start();
        answerEls.record.classList.add("is-recording");
        const lbl3 = $("fcRecordLabel"); if (lbl3) lbl3.textContent = "Zaustavi snimanje";
        answerEls.record.setAttribute("aria-pressed", "true");
        answerEls.recordInfo.textContent = "Snima… klikni Zaustavi kad završiš.";
      } catch (e) {
        toast("Mikrofon nije dostupan: " + (e.message || e), "error");
      }
    };
