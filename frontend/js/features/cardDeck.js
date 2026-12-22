/* The study card's deck: one progress segment per card, and the motion that
   sends a card to the back when you move on. */
import { state } from "../state.js";
import { $ } from "../utils/dom.js";

const segments = Object.assign(document.createElement("div"), { className: "deck-segments" });
$("fcProgress").append(segments);

/* Moving on sends the front card to the back of the deck; going back brings
   it out again. The content is already swapped when we run, so the card that
   was showing is rebuilt from a snapshot. */
const box = $("fcQuestionBox"), front = $("fcFront"), oblast = $("fcOblastFront");
const still = matchMedia("(prefers-reduced-motion: reduce)");
let last = null, ghost = null, motion = null;
const clearMotion = () => { motion?.cancel(); ghost?.remove(); motion = ghost = null; };
const toBack = (side) => [
  { transform: "none", opacity: 1, zIndex: 2, offset: 0 },
  { transform: `translate(${side}%, -6px) rotate(${side / 9}deg)`, opacity: 1, zIndex: 2, offset: .45 },
  { transform: `translate(${side}%, -6px) rotate(${side / 9}deg)`, opacity: 1, zIndex: 0, offset: .46 },
  { transform: "translateY(16px) scale(.92)", opacity: 0, zIndex: 0, offset: 1 },
];
const animate = () => {
  const d = last && last.list === state.cards ? state.idx - last.idx : 0;
  if (Math.abs(d) !== 1 || still.matches) return;
  clearMotion();
  ghost = box.cloneNode(true);
  ghost.classList.add("deck-ghost");
  ghost.setAttribute("aria-hidden", "true");
  ghost.removeAttribute("id");
  ghost.querySelectorAll("[id]").forEach((el) => {
    if (el.id === "fcFront") { el.className = "deck-front"; el.textContent = last.front; }
    else el.textContent = last.oblast;
    el.removeAttribute("id");
  });
  Object.assign(ghost.style, { top: box.offsetTop + "px", left: box.offsetLeft + "px", width: box.offsetWidth + "px", height: last.height + "px", minHeight: "0" });
  box.after(ghost);
  // forward: the old card leaves; back: the returning card plays the same path in reverse
  motion = d > 0
    ? ghost.animate(toBack(48), { duration: 520, easing: "cubic-bezier(.45,.05,.25,1)", fill: "forwards" })
    : box.animate(toBack(48), { duration: 480, easing: "cubic-bezier(.45,.05,.25,1)", direction: "reverse" });
  motion.onfinish = clearMotion;
};

const render = () => {
  animate();
  last = { list: state.cards, idx: state.idx, front: front.textContent, oblast: oblast.textContent, height: box.offsetHeight };
  segments.replaceChildren(...state.cards.map((c, i) => {
    // A rating still being saved already counts, so the segment does not lag.
    const rating = c.graded || (c.saving ? (c.revealed ? 1 : c.suggested) : 0);
    const s = document.createElement("i");
    if (rating) s.dataset.rating = rating;
    if (i === state.idx) s.dataset.current = "";
    return s;
  }));
  $("fcQuestionBox").dataset.deck = Math.min(2, Math.max(0, state.cards.length - state.idx - 1));
};
const watch = new MutationObserver(render);
for (const id of ["fcCount", "fcRateLabel"]) watch.observe($(id), { childList: true });
