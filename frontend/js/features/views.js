import { input } from "../state.js";
import { $ } from "../utils/dom.js";
    export const homeView = $("homeView"), chatView = $("chatView");
    export function showView(v) {
      const home = v === "home";
      homeView.hidden = !home;
      chatView.hidden = home;
      document.title = home ? "Štreber — Početna" : "Štreber — Razgovor"; document.body.dataset.view = home ? "home" : "chat";
      if (home) homeView.querySelector(".home-card")?.focus?.();
      else input.focus();
    }
    $("homeChatBtn").onclick = () => showView("chat");
    $("homeCardsBtn").onclick = () => {
      const panel = $("fcLaunch");
      const open = panel.hidden;
      panel.hidden = !open;
      $("homeCardsBtn").setAttribute("aria-expanded", String(open));
      if (open) $("fcLimit").querySelector("input:checked")?.focus();
    };
    $("brandBtn").onclick = () => showView("home");
