import { API_BASE } from "../config.js";
import { state, getFlashBtn } from "../state.js";
import { $, toast, openModal, closeModal } from "../utils/dom.js";
import { apiDetail } from "../api/client.js";
import { normalizeName } from "../utils/markdown.js";
import { setMenu } from "./menu.js";
import { openLibrary, loadSubjFiles } from "./library.js";
    export const subjectSelect = $("subjectSelect"), addSubjectBtn = $("addSubjectBtn");

    export function currentSubject() {
      return (subjectSelect.value || "").trim();
    }
    export async function loadSubjects() {
      try {
        const res = await fetch(API_BASE + "/flash-cards/subjects");
        if (!res.ok) throw new Error(await apiDetail(res));
        const list = await res.json();
        const saved = localStorage.getItem("fcSubject") || "";
        subjectSelect.innerHTML = "";
        list.forEach((s) => {
          const opt = document.createElement("option");
          opt.value = s.name;
          const displayName = s.name ? s.name.charAt(0).toUpperCase() + s.name.slice(1) : s.name;
          opt.textContent = displayName + (s.ready ? "" : s.has_books ? " (bez kartica)" : " (bez knjiga)");
          subjectSelect.appendChild(opt);
        });
        if (list.some((s) => s.name === saved)) subjectSelect.value = saved;
        else if (list.length) subjectSelect.value = list.reduce((a, b) => (b.card_count > a.card_count ? b : a)).name;
        document.dispatchEvent(new Event("subjectschanged"));
      } catch (e) {
        toast("Greška pri učitavanju predmeta: " + e.message, "error");
      }
    }

    export async function loadStats(){ const el=$("fcStatPill"); const subj=currentSubject(); try{ const r=await fetch(API_BASE+"/flash-cards/stats"+(subj?"?subject="+encodeURIComponent(subj):"")); if(!r.ok)throw new Error(""); const d=await r.json(); if(el) el.textContent=[d.due && d.due+" za ponavljanje", d.new_today && d.new_today+" novih danas"].filter(Boolean).join(" · ") || "Za danas je sve urađeno"; }catch{ if(el) el.textContent=""; } }
    subjectSelect.addEventListener("change", () => { localStorage.setItem("fcSubject", currentSubject()); loadStats(); document.dispatchEvent(new Event("subjectschanged")); });
    $("subjName")?.addEventListener("input",e=>{const n=normalizeName(e.target.value); $("subjPreview").textContent=n?("Bit će spremljen kao: "+n):""; $("subjErr").textContent="";});
    $("subjClose")?.addEventListener("click",()=>closeModal("subjOverlay"));
    export async function createSubject(uploadAfter){
      const raw=$("subjName").value.trim(); const name=normalizeName(raw);
      if(!name){$("subjErr").textContent="Unesi naziv predmeta.";$("subjName").focus();return;}
      try {
        const res = await fetch(API_BASE + "/flash-cards/subjects", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ name: raw }),
        });
        if (!res.ok) throw new Error(await apiDetail(res));
        const data = await res.json();
        await loadSubjects();
        subjectSelect.value = data.name;
        localStorage.setItem("fcSubject", data.name);
        document.dispatchEvent(new Event("subjectschanged"));
        toast("Predmet '"+data.name+"' je dodat.","ok"); closeModal("subjOverlay"); $("subjName").value=""; $("subjPreview").textContent="";
        if(uploadAfter){ openLibrary("files"); const ls=$("libSubject"); if(ls) ls.value=data.name; loadSubjFiles(); }
      } catch (e) { $("subjErr").textContent=e.message||"Greška pri dodavanju predmeta."; }
    }
    addSubjectBtn.onclick = () => { setMenu(false); openModal("subjOverlay"); };
    $("subjCreate")?.addEventListener("click",()=>createSubject(false));
    $("subjUpload")?.addEventListener("click",()=>createSubject(true));
