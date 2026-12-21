import { menuBtn, menu, themeBtn } from "../state.js";
import { $ } from "../utils/dom.js";
    /* ---------- Menu ---------- */
    export function setMenu(open) {
      menu.hidden = !open;
      menuBtn.setAttribute("aria-expanded", String(open));
    }
    $("menuThemeBtn")?.addEventListener("click",()=>{setMenu(false);themeBtn.click();});
    menuBtn.onclick = (e) => { e.stopPropagation(); setMenu(menu.hidden); };
    document.addEventListener("click", (e) => { if (!menu.hidden && !menu.contains(e.target)) setMenu(false); });
    menu.addEventListener("keydown", (e) => {
      if (e.key === "Escape") { setMenu(false); menuBtn.focus(); }
    });
    window.addEventListener("blur", () => setMenu(false));
