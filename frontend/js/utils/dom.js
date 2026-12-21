import { toastEl, state } from "../state.js";

export const $ = (id) => document.getElementById(id);
    export const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    export const stampNow = () => new Date().toLocaleTimeString("bs-BA", { hour: "2-digit", minute: "2-digit" });
    export function toast(msg, type = "") {
      toastEl.textContent = msg;
      toastEl.className = "toast show " + type;
      clearTimeout(state.toastTimer);
      state.toastTimer = setTimeout(() => toastEl.classList.remove("show"), 5000);
    }
    export function openModal(id){const o=$(id); if(o){o.hidden=false; o.classList.add("open"); const f=o.querySelector("input,select,button"); f&&f.focus();}}
    export function closeModal(id){const o=$(id); if(o){o.hidden=true; o.classList.remove("open");}}
    export function trapFocus(container,e){ if(e.key!=="Tab")return; const f=[...container.querySelectorAll("button,input,select,textarea,[tabindex]")].filter(x=>!x.disabled&&x.offsetParent!==null); if(!f.length)return; const first=f[0],last=f[f.length-1]; if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus();} else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus();} }
