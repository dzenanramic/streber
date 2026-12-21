    export const COPY_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>';
    export const DONE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
    export const RETRY_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11a8 8 0 1 0-2.6 6.4"/><path d="M20 4v7h-7"/></svg>';
    export const ERROR_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 8v5M12 16.2v.1"/></svg>';

    export function miniButton(label, icon) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "mini";
      b.innerHTML = icon + "<span>" + label + "</span>";
      b.dataset.label = label; b.setAttribute("aria-label", label); b.title = label;
      return b;
    }

    export async function copyText(text, btn) {
      try {
        await navigator.clipboard.writeText(text);
      } catch {
        const ta = document.createElement("textarea");
        ta.value = text;
        ta.setAttribute("readonly", "");
        ta.style.cssText = "position:fixed;opacity:0;pointer-events:none";
        document.body.append(ta);
        ta.select();
        try { document.execCommand("copy"); } catch { }
        ta.remove();
      }
      btn.classList.add("copied");
      btn.innerHTML = DONE_ICON;
      setTimeout(() => { btn.classList.remove("copied"); btn.innerHTML = COPY_ICON + "<span>" + (btn.dataset.label||"Kopiraj") + "</span>"; btn.setAttribute("aria-label", btn.dataset.label||"Kopiraj"); }, 1500);
    }
