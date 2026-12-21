import { themeBtn } from "../state.js";
import { toast, $ } from "../utils/dom.js";
    /* ---------- Theme ---------- */
    export const THEMES = ["light", "dark", "sepia"];
    export const THEME_META = {
      light: {
        color: "#f7f7f5", label: "Svijetla",
        icon: '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/>'
      },
      dark: {
        color: "#131416", label: "Tamna",
        icon: '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.2 5.2l1.4 1.4M17.4 17.4l1.4 1.4M18.8 5.2l-1.4 1.4M6.6 17.4l-1.4 1.4"/>'
      },
      sepia: {
        color: "#f2ebdd", label: "Sepija",
        icon: '<path d="M5 4.5A2.5 2.5 0 0 1 7.5 2H19v20H7.5A2.5 2.5 0 0 1 5 19.5z"/><path d="M5 17.5A2.5 2.5 0 0 1 7.5 15H19"/>'
      }
    };
    export const metaTheme = document.querySelector('meta[name="theme-color"]');
    export function applyTheme(t, persist = true) {
      if (!THEMES.includes(t)) t = "light";
      document.documentElement.dataset.theme = t;
      const meta = THEME_META[t];
      themeBtn.setAttribute("aria-label", meta.label + " — promijeni temu");
      themeBtn.title = meta.label + " — promijeni temu";
      themeBtn.querySelector("svg").innerHTML = meta.icon;
      if (metaTheme) metaTheme.content = meta.color;
      if (persist) localStorage.setItem("theme", t);
    }
    applyTheme(localStorage.getItem("theme") ||
      (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"), false);
    themeBtn.onclick = () => {
      const cur = document.documentElement.dataset.theme;
      if (cur === "light") applyTheme("dark");
      else if (cur === "dark") applyTheme("sepia");
      else applyTheme("light");
      const lbl=$("menuThemeLabel"); if(lbl) lbl.textContent=THEME_META[document.documentElement.dataset.theme].label;
      toast("Tema: "+THEME_META[document.documentElement.dataset.theme].label);
    };
