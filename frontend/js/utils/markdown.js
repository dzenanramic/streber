import { $, esc } from "./dom.js";
    /* Minimalni, siguran markdown (prvo escape, onda formatiranje) */
    export function md(text) {
      const inline = (s) => esc(s)
        .replace(/`([^`]+)`/g, "<code>$1</code>")
        .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
        .replace(/(^|[\s(])\*([^*\n]+)\*/g, "$1<em>$2</em>");
      return String(text).split(/\n{2,}/).map((block) => {
        const lines = block.split("\n");
        if (lines.every((l) => /^\s*[-*•]\s+/.test(l)))
          return "<ul>" + lines.map((l) => "<li>" + inline(l.replace(/^\s*[-*•]\s+/, "")) + "</li>").join("") + "</ul>";
        if (lines.every((l) => /^\s*\d+[.)]\s+/.test(l)))
          return "<ol>" + lines.map((l) => "<li>" + inline(l.replace(/^\s*\d+[.)]\s+/, "")) + "</li>").join("") + "</ol>";
        return "<p>" + lines.map(inline).join("<br>") + "</p>";
      }).join("");
    }

    /* Naglasi samo prvu rečenicu (samo ako je kratka) — bez italic kuršiva. */
    export function strongFirst(html) {
      return html.replace(/^<p>([^<]{1,90}?[.!?])(\s|$)/, "<p><strong>$1</strong>$2");
    }
    export const normalizeName=(n)=>(n||"").trim().toLowerCase().replace(/\s+/g,"_").replace(/[^a-z0-9čćžšđ_-]/gi,"");
    export function fmtSize(n){ if(!n)return "—"; return n>1048576?(n/1048576).toFixed(1)+" MB":Math.round(n/1024)+" KB"; }
