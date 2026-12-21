# Full cards modal redesign — plan

Status: **plan only**. No code changes yet. Implementation follows §10 step by step.

Scope assumption: "the full cards modal" is the flashcard study modal — `#overlay` / `#fcModal`
in `frontend/index.html:163-205`, opened from the Kartice home card — in all its states
(question → typed/voice answer → verdict → reveal reference → edit/delete → end of series).
The home launch card (`frontend/index.html:102`, limit select) and the backend
(`GET /flash-cards?subject=…`, `/due`, `/evaluate`, create-stream) are **unchanged**.

---

## 1. Diagnosis — what is wrong today

Evidence from the shipped code (`frontend/css/flashcards.css`, `frontend/js/features/flashcards.js`,
`frontend/index.html`), cross-checked against `frontend/ui-preview/` mockups (n7–n10, n13, v1-4).

1. **The modal has no surface.** `.modal` (`flashcards.css:18-27`) is transparent, full-width
   `min(720px, 100%)`, column gap 14px, scrolling as one block. The question box, reference box
   and answer box are three separate floating panels (`flashcards.css:53-59, 68-71, 116-128`)
   while the top bar and nav row are bare text buttons directly on the scrim
   (`flashcards.css:29-51, 83-110`). It reads as fragments stuck on the dimmed chat, not as one object.
2. **Dead vertical space.** The question box forces `min-height: 180px` with centered serif text
   (`flashcards.css:54-58`), so a one-line question ("Koja je definicija ishemije?") sits in a box
   four times its height. The flip-card mockups n7/n8 have the same disease at larger scale.
3. **Subject label collides with content.** `.fc-oblast` is absolutely positioned top-right over the
   question area (`flashcards.css:63-66`); long questions run underneath it.
4. **Emoji tells.** 🎤 in the record button (`index.html:184`, `voice.js:10, 26, 45`),
   ✅/❌ in verdict strings (`flashcards.js:254`).
5. **A looping animation.** The recording dot pulses forever (`flashcards.css:216` +
   `@keyframes fcPulse` in `base.css:190`). Recording state is signalled by shouting red + motion.
6. **Dead code.**
   - `.fc-answer-opts`, `.opt`, `.fc-answer-q`, `.opt.picked` (`flashcards.css:134-185`) — no markup
     or JS renders options. The MCQ mockups (n9, n10, v1-4) never shipped.
   - `.stat-pill` is used (`index.html:102, 166`) but has **no CSS rule anywhere** — the status
     text renders as plain unstyled text.
   - `#fcRevealInfo` / `.fc-answer-foot` (`index.html:193-195`) — JS only ever clears it
     (`flashcards.js:96`); nothing sets it. Dead element.
7. **Undersized targets and input.** Global `.btn` is 36px tall (`base.css:57`); the answer
   textarea is `height: 36px; rows="1"` (`flashcards.css:204-208`, `index.html:182`) although
   answers are paragraphs. The nav wraps awkwardly on mobile (`responsive.css:46-48`).
8. **Edit is buried.** The edit form lives *inside* the reference box (`index.html:176-179`), so
   the user must reveal the answer before they can edit the question.
9. **Verdict duplicates the reference** — after a check, the same reference text is in the verdict
   (`flashcards.js:261-263`) and again in the reference box. Acceptable, but the verdict copy
   should be the primary reading surface, styled as such.
10. **Stale mockups are not the product.** n7/n8 (flip card), n9/n10 and v1-4 (MCQ with options and
    "Tačnih: 1/2" footers) depict flows that do not exist in code. Useful signal: every mockup uses
    **one single card surface** with chrome outside it — and n13 shows what that costs on mobile
    (header/nav floating over chat text bleeding through the scrim, toasts colliding with the card).
    The redesign keeps the single-surface idea, puts the chrome **inside** the surface, and does
    not chase the flip or MCQ flows (see §9).

---

## 2. Design direction

**One sheet of paper on the desk.** The modal becomes a single `var(--panel)` surface (radius 20px,
hairline border, existing `--shadow`) floating on the scrim. Inside, sections are separated by
hairlines and spacing only — no nested boxes-within-boxes. The question is set in the existing
serif stack, larger and left-aligned like a textbook heading: that typography is the one rich
element. Everything else is quiet sans chrome in `--ink-soft`/`--muted`.

Accent green (`--accent`) is reserved for exactly three things: the progress fill, the primary
button, and the correct-verdict word. Error red appears only in the "Za ponavljanje" status,
low-verdict word/pill, delete hover, and recording state. No new colors, fonts, tokens, gradients,
or shadows — the whole redesign is built from the existing token set (`tokens.css`), so light,
dark and sepia all work by construction.

---

## 3. Layout specification

Structure inside `#fcModal` (HTML change, §10 step 1): **header / progress / body (scrolls) / footer**.
Header and footer are fixed regions of the surface; only the body scrolls. Today the whole column
scrolls and the nav scrolls away with it (`flashcards.css:26`).

### 3.1 Surface (`.modal`)

| Property | Desktop | ≤640px |
|---|---|---|
| Width | `min(680px, 100%)` | `100%` |
| Max-height | `calc(100dvh - 48px)` | `calc(100dvh - 24px)` |
| Background | `var(--panel)` | same |
| Border | `1px solid var(--line)` | same |
| Radius | `20px` | `16px` |
| Shadow | `var(--shadow)` | same |
| Overflow | `hidden` (body scrolls inside) | same |
| Animation | `modalIn .24s var(--ease)` (existing, `base.css:169-174`) | same |
| Text color | `var(--ink)` (was `var(--overlay-ink)`) | same |

Overlay padding stays 24px desktop / 12px mobile (`flashcards.css:8`, `responsive.css:42-44`).
Radius math: the footer and progress are flush with the surface edges, so they carry **no radius
of their own** — `overflow: hidden` clips them to the 20px corners. Inner elements never touch the
surface edge (body padding 28px), so their radii are free: verdict 12px, textarea 10px, buttons 8px
(global `.btn`).

### 3.2 Header (`.fc-top`, inside the surface)

- `flex: none; min-height: 52px; padding: 8px 12px 8px 20px; border-bottom: 1px solid var(--line);`
  `align-items: center; gap: 8px`.
- Left cluster: `#fcCount` — 13px/500 `--muted`, `font-variant-numeric: tabular-nums`
  (existing text format from `showCard()`), then `#fcStatus` as a real pill (see §5.2).
- Right cluster (`margin-left: auto`): `#fcEditBtn` "Uredi", `#fcDeleteBtn` "Obriši",
  `#fcClose` "Zatvori" + existing `<kbd>Esc</kbd>` (hidden ≤640px by the existing global rule,
  `responsive.css:38-40`). All use global `.btn` (36px tall desktop is fine with a mouse;
  44px on mobile per §7).
- `#fcDeleteBtn` is visually quiet at rest; on hover: `color: var(--err); background: var(--err-tint)`.

### 3.3 Progress (directly under header, flush with surface edges)

- Scoped `#fcModal .progress`: `flex: none; height: 3px; border-radius: 0; background: var(--code-bg)`.
- Fill `i`: `background: var(--accent); transition: width .3s var(--ease)` (existing `base.css:183-188`).
- `role="progressbar"` + aria values unchanged.

### 3.4 Body (`.fc-body`, new wrapper div)

- `flex: 1; min-height: 0; overflow-y: auto; overscroll-behavior: contain;`
- `padding: 26px 28px 20px; display: flex; flex-direction: column; gap: 20px`.
- Mobile: `padding: 20px 16px 16px; gap: 16px`.

Sections in order: question block → reference box → edit form → answer box. No section has its own
background panel except the verdict (which sits inside the answer box).

### 3.5 Question block (was `.fc-question-box`)

Strip every panel property. The class becomes a plain block:

- `display: block; padding: 0; text-align: left; min-height: 0; max-height: none; overflow: visible;`
  no background, border, radius or shadow.
- `.fc-oblast`: **static**, `display: block; margin-bottom: 10px;` 13px/500 `--ink-soft`, sans,
  sentence case. Hide when empty: `.fc-oblast:empty { display: none }`.
- `#fcFront`: `font-family: var(--serif); font-size: clamp(20px, 2.4vw, 23px); font-weight: 400;`
  `line-height: 1.45; color: var(--ink); max-width: 58ch`. Paragraph margins `.3em 0` kept.
  A short question now takes short space; a long one scrolls with the body.

### 3.6 Reference box (`.fc-reference-box`, revealed state)

- No panel: `background: transparent; border: 0; border-top: 1px solid var(--line);`
  `border-radius: 0; padding: 16px 0 0`.
- `h3` "Referentni odgovor": 13px/600 `--ink-soft`, **normal case, no letter-spacing, no uppercase**
  (replaces `flashcards.css:75`), `margin: 0 0 8px`.
- Body `#fcBack`: 16px/1.65 `--ink-soft`. `.fc-empty` (missing answer) in `--muted`.

### 3.7 Edit form (moved out of the reference box)

- `#fcEditForm` becomes its own section between reference and answer box, same hairline treatment:
  `border-top: 1px solid var(--line); padding-top: 16px` (when shown).
- Labels: 13px/500 `--ink-soft`, block, `margin-bottom: 12px`.
- Textareas (`#fcEditQ`, `#fcEditA`): `width: 100%; padding: 8px 10px; border-radius: 10px;`
  `border: 1px solid var(--line-2); background: var(--panel); color: var(--ink);`
  `font-size: 15px; line-height: 1.5`. Focus: `outline: 2px solid var(--accent); outline-offset: 1px`
  (same pattern as `flashcards.css:210`).
- Button row: `margin-top: 10px; gap: 8px`. `#fcEditMsg`: 13px `--err`, `margin-left: 4px`, `role="status"` kept.

### 3.8 Answer box (`.fc-answer-box`)

Strip the panel; plain block, `display: flex; flex-direction: column; gap: 10px; padding: 0;
border: 0; background: transparent; box-shadow: none; overflow: visible`.

- Input row: `display: flex; gap: 8px; align-items: flex-start` (existing).
- `.fc-user-answer`: `rows="2"` in HTML; `min-height: 44px; height: auto; max-height: 160px;`
  `overflow-y: auto; padding: 10px 12px; border-radius: 10px; border: 1px solid var(--line-2);`
  `background: var(--panel); font-size: 15px; line-height: 1.5; resize: none`.
  Focus: existing accent outline + `border-color: var(--accent)`.
- `#fcRecord`: `flex: none; height: 44px; padding: 0 14px`. Label text **"Snimi odgovor"** (no emoji).
  Recording state: `background: var(--err-tint); border-color: var(--err); color: var(--err)`.
  `.rec-dot` becomes a **static** 9px dot, `display: inline-block` while recording, **no animation**
  (delete the `fcPulse` usage at `flashcards.css:216`). Label while recording: "Zaustavi snimanje".
- `.fc-record-info`: 13px `--muted`, `min-height: 1.2em`, no top margin (gap handles it).

### 3.9 Verdict (`.fc-verdict`, inside answer box)

- `padding: 14px 16px; border-radius: 12px; border: 1px solid var(--line); background: var(--code-bg);`
  (neutral in all score states — the pill and word carry the state), `font-size: 15px; line-height: 1.6`.
- Head: strong word "Tačno" / "Nije tačno" (no emoji), 15px/600. Colored by score class added in JS:
  `.fc-verdict-word.score-high { color: var(--ok) }`, `.score-low { color: var(--err) }`, mid inherits ink.
- Score pill (existing classes kept): `padding: 3px 10px; border-radius: 999px; font-size: 13px; font-weight: 700`.
  high → `background: var(--ok-tint); color: var(--ok)`; mid → `background: var(--panel); color: var(--ink-soft)`
  (panel on code-bg reads crisp in all themes; replaces the old code-bg pill which would vanish);
  low → `background: var(--err-tint); color: var(--err)`.
- `sigurnost NN%` span: new class `.fc-verdict-pct`, `margin-left: auto; font-size: 13px; color: var(--muted)`.
- Reference inside verdict (`.fc-verdict-ref`): `margin-top: 10px; padding-top: 10px;`
  `border-top: 1px solid var(--line); color: var(--ink-soft)`. Its "Referentni odgovor:" strong in `--ink`.
- Due line ("Sljedeće ponavljanje: …"): 13px `--muted`, `margin-top: 8px`.
- While evaluating, verdict shows plain text "Ocjenjivanje…" (existing behavior, `flashcards.js:245`).

### 3.10 Footer (`.fc-nav`, inside the surface)

- `flex: none; border-top: 1px solid var(--line); background: var(--panel); padding: 12px 16px;`
  `display: flex; align-items: center; gap: 12px; flex-wrap: nowrap`. It no longer sits on the scrim.
- Left group: `#fcCheck` (`.btn.primary`, add `title="Ctrl+Enter"`), `#fcShowAnswer` (ghost `.btn`).
  `#fcRevealInfo` / `.fc-answer-foot` are **deleted** (dead, §1.6).
- Right group (`margin-left: auto`): `#fcPrev` "Nazad", `#fcNext` "Naprijed", `#fcDue` "Za ponavljanje",
  `#fcNewSeries` "Nova serija".
- Modal-scoped button sizing: `#fcModal .btn { height: 38px }` desktop; `#fcCheck { padding: 0 18px; font-weight: 600 }`.
- **Last card:** `#fcNext` is hidden and `#fcNewSeries` is shown with `.primary` added
  (JS change in `showCard()`, §10.5). One primary action at a time: while answering it's
  "Provjeri odgovor"; on the last card the forward action "Nova serija" takes over the accent.
  `#fcPrev` disabled on the first card (existing).

---

## 4. Visual tokens per theme

No token changes. Every value below already exists in `tokens.css`.

| Role | Light | Dark | Sepia |
|---|---|---|---|
| Surface (`--panel`) | `#ffffff` | `#1e2421` | `#fbf8ef` |
| Hairline (`--line`) | `rgba(28,34,32,.10)` | `rgba(232,237,233,.10)` | `rgba(43,39,32,.12)` |
| Strong hairline (`--line-2`) | `rgba(28,34,32,.22)` | `rgba(232,237,233,.24)` | `rgba(43,39,32,.26)` |
| Primary bg (`--accent`) / text | `#1f5c40` / `#fff` | `#7fc49e` / `#101613` | `#3d6b52` / `#fff` |
| Question ink (`--ink`) | `#1c2220` | `#e8ede9` | `#2b2720` |
| Secondary text (`--ink-soft`) | `#3d4742` | `#c6cfc9` | `#4c463b` |
| Muted (`--muted`) | `#6b7770` | `#93a198` | `#7d7666` |
| Progress track (`--code-bg`) | `#eef1ee` | `#262d29` | `#efe9d8` |
| OK word/pill (`--ok` on `--ok-tint`) | `#2e6b45` / `#e3efe8` | `#8ecda6` / `#22392d` | `#3d6b52` / `#e6ecdc` |
| Err word/pill (`--err` on `--err-tint`) | `#a23a2e` / `#f7e9e6` | `#e3947f` / `#3d2620` | `#9c4534` / `#f3e6e0` |
| Status pill default | `--code-bg` bg, `--ink-soft` text | same tokens | same tokens |
| Status pill "Za ponavljanje" | `--err-tint` bg, `--err` text | same tokens | same tokens |

The scrim (`--scrim`) is unchanged; because the surface is opaque, chat no longer bleeds through
next to the chrome (the n13 failure mode).

## 5. Typography

| Element | Font | Size / weight / leading | Color |
|---|---|---|---|
| `#fcCount` | sans | 13px / 500 / 1.4, tabular-nums | `--muted` |
| `#fcStatus` pill | sans | 12px / 600 / 1, pill padding `0 9px`, height 22px | per §4 |
| Header/footer buttons | sans (global `.btn`) | 14px / 500 / 1 | `--ink-soft` (on surface) |
| `.fc-oblast` | sans | 13px / 500 / 1.4 | `--ink-soft` |
| Question `#fcFront` | **serif** | `clamp(20px, 2.4vw, 23px)` / 400 / 1.45, `max-width: 58ch` | `--ink` |
| Reference `h3` | sans | 13px / 600 / 1.4, sentence case | `--ink-soft` |
| Reference body | sans | 16px / 400 / 1.65 | `--ink-soft` |
| Edit labels / textareas | sans | 13px / 500; 15px / 1.5 | `--ink-soft` / `--ink` |
| Answer textarea | sans | 15px (16px mobile) / 1.5 | `--ink` |
| Verdict word / pct / body | sans | 15px / 600; 13px muted; 15px / 1.6 | §3.9 |
| Record info / edit msg | sans | 13px | `--muted` / `--err` |

The question is the only serif element in the modal — deliberately. It is the "printed exercise";
everything operational around it stays in the UI sans. (Today the question is centered; left-aligned
matches the reference/verdict reading column and the rest of the app.)

### 5.2 Status pill (`.stat-pill`, new rule — the class currently has none)

Defined once in `flashcards.css` so it also fixes the home launch pill (`index.html:102`):
`display: inline-flex; align-items: center; height: 22px; padding: 0 9px; border-radius: 999px;`
`background: var(--code-bg); color: var(--ink-soft); font-size: 12px; font-weight: 600;`.

In the modal header it is scoped: `#fcStatus[data-state="due"] { background: var(--err-tint); color: var(--err) }`.
`showCard()` sets `fcStatus.dataset.state` to `"due"` | `"reps"` | `"new"` alongside the existing
text ("Za ponavljanje" / "Ponavljana N×" / "Nova").

---

## 6. Motion

One easing everywhere: the existing `--ease: cubic-bezier(.2,.7,.2,1)`. Transform/opacity only.

| Moment | Motion |
|---|---|
| Modal open | `modalIn` .24s `--ease` (opacity + translateY 8px) — existing |
| Scrim fade | `fade` .2s — existing |
| Progress change | `width .3s var(--ease)` — existing |
| Reference / verdict appear | `animation: fade .18s var(--ease)` on the element (runs when `hidden` is removed) |
| Card change (step) | content swap, no slide/flip |
| Recording | static dot, **no loop** |

`prefers-reduced-motion` is already handled globally (`responsive.css:68-85`) — no extra rules needed.
Explicitly rejected: 3D flip (mockups n7/n8), whole-card hue shift to signal the answer state (n8),
bouncy easings, staggered children.

---

## 7. Mobile (≤640px, replaces `responsive.css:42-48` modal rules)

- Surface: radius 16px, `max-height: calc(100dvh - 24px)`, width 100% (overlay padding 12px kept).
- Header: `padding: 8px 8px 8px 16px; flex-wrap: wrap; row-gap: 4px`. Count + status stay on line 1
  with the action cluster pushed right; at ~360px the buttons wrap to a second right-aligned line
  instead of squeezing. **All modal buttons become 44px tall**:
  `#fcModal .btn { height: 44px; padding: 0 12px }` inside the media query (scoped — the global
  `.btn` stays 36px for the rest of the app).
- Body: `padding: 20px 16px 16px; gap: 16px`. Question `clamp(19px, 5.2vw, 23px)`.
- Textarea `font-size: 16px` (prevents iOS focus zoom), record button already 44px.
- Footer: `flex-wrap: wrap; padding: 10px 12px; gap: 8px`. Left group `width: 100%` with
  `#fcCheck { flex: 1 }`; right group `width: 100%; margin-left: 0` with `#fcPrev`, `#fcNext`,
  `#fcDue`, `#fcNewSeries` each `flex: 1`. Two rows of 44px buttons, no wrapping mid-group.
- `kbd` hints hidden (existing global rule).
- Verify at 390×844 and 360×740: no horizontal scroll, footer fully reachable, sheet does not
  cover the whole screen height unless the answer content needs it.

---

## 8. Component states

| Element | Default | Hover | Focus-visible | Disabled | Special |
|---|---|---|---|---|---|
| `.btn` header/footer | `--ink-soft` on transparent | `--accent-soft` bg (global) | global 2px accent, offset 2 | `opacity: .45` (global `base.css:72-75`) | — |
| `#fcDeleteBtn` | as `.btn` | `--err` on `--err-tint` | global | global | — |
| `#fcCheck` (`.primary`) | accent bg | `--accent-ink` bg (global) | global | global; text "Ocjenjujem…" while evaluating | last card: `#fcNewSeries` gets `.primary` instead |
| Textareas | `--line-2` border | — | 2px accent outline, offset 1px + accent border | — | mobile 16px font |
| `#fcRecord` | label "Snimi odgovor" | `--accent-soft` bg | global | while transcribing (existing voice flow) | recording: err-tint bg, err border/text, static dot, label "Zaustavi snimanje" |
| Reference box | hidden | — | — | — | shown: fade .18s; edit form has its own toggle |
| Verdict | hidden | — | — | — | evaluating: plain "Ocjenjivanje…"; done: §3.9 |
| `#fcStatus` pill | code-bg | — | — | — | due: err-tint/err |

---

## 9. Flows (behavior deltas only — everything else stays as-is)

- **Open:** unchanged (`getFlashCards` → `resetCards`/`showCard`/`openCards`, focus textarea after
  60ms). Body scroll resets to top on card change.
- **Close:** Esc, "Zatvori", overlay click — unchanged. Focus restore to `state.lastFocus` unchanged.
- **Reveal answer:** `toggleReference()` unchanged, plus `fcReference.scrollIntoView({ block: 'nearest' })`
  after revealing, and button keeps existing label swap ("Prikaži odgovor" / "Sakrij odgovor") and
  `aria-expanded`.
- **Check:** unchanged request/verdict rendering, minus emoji; after a successful verdict, focus
  moves to `#fcNext` (or `#fcNewSeries` on the last card) so Enter/Space advances. Failure path
  (hide verdict + toast) unchanged. Ctrl+Enter in textarea still submits (existing, `flashcards.js:269`).
- **Record:** unchanged `voice.js` flow; only label strings lose emoji. Recording state is static (§3.8).
- **Edit:** "Uredi" now toggles the standalone edit section directly (no need to reveal first);
  add `aria-expanded` sync on the button. Save/cancel/validation/messages unchanged.
- **Delete:** native `confirm()` kept (out of scope to restyle), hover styling only changes.
  Deleting the last card still closes the modal + toast.
- **Navigate:** ←/→ keys and buttons unchanged (`step()`), except the last-card footer swap (§3.10).
- **Due / new series:** unchanged fetches and loading-label swaps.
- **Empty/error:** no cards → toast, modal never opens (unchanged). No new empty state inside the modal.

Keyboard map (final): `Esc` close · `←`/`→` step (when not typing) · `Ctrl/Cmd+Enter` check ·
`Tab` trapped by existing `trapFocus` (`dom.js:14`) · Space activates the focused button natively.
**No Space-to-flip** (conflicts with native button activation; the mockups' "[Space] okreni kartu"
hint is not carried over).

Explicitly out of scope: card flip animation, MCQ option cards (needs a data/renderer decision —
dead CSS gets deleted, §10.2), subject filtering inside the modal, restyling `confirm()`,
toast/jobbar redesign, any backend change. Data already available if ever needed:
`reps`, `due_at`, `oblast` per card (JS normalization exists).

---

## 10. Implementation steps (in order)

1. **`frontend/index.html`** — restructure `#fcModal` children into header / progress /
   `.fc-body` / footer (§3). Move `#fcEditForm` out of `#fcReference` to sit between the
   reference box and `#fcAnswer`. Change `#fcUserAnswer` to `rows="2"`. Remove 🎤 from
   `#fcRecordLabel` initial text. Delete `.fc-answer-foot` + `#fcRevealInfo`. Add
   `title="Ctrl+Enter"` to `#fcCheck`. **Keep every other id unchanged** — the JS binds by id:
   `overlay, fcModal, fcCount, fcStatus, fcEditBtn, fcDeleteBtn, fcClose, fcProgress, fcBar,
   fcQuestionBox, fcOblastFront, fcFront, fcReference, fcEditForm, fcEditQ, fcEditA,
   fcEditSave, fcEditCancel, fcEditMsg, fcBack, fcAnswer, fcUserAnswer, fcRecord,
   fcRecordLabel, fcRecordInfo, fcVerdict, fcCheck, fcShowAnswer, fcPrev, fcNext, fcDue,
   fcNewSeries`.
2. **`frontend/css/flashcards.css`** — rewrite per §3/§5: give `.modal` the surface; restyle
   `.fc-top`, `.progress` (scoped `#fcModal .progress`), `.fc-question-box` → plain block,
   `.fc-oblast` static, `.fc-reference-box`, `#fcEditForm` section, `.fc-answer-box` → plain
   block, `.fc-user-answer`, `#fcRecord` recording state (static dot), `.fc-verdict` (+ word /
   pct / ref variants), `.fc-nav` as surface footer. Add the `.stat-pill` rule (§5.2) and
   `#fcModal .btn { height: 38px }`. **Delete outright:** `.fc-answer-opts`, `.opt` family,
   `.fc-answer-q` (`flashcards.css:134-185`), `.fc-answer-foot` (`:187-190`),
   `.fc-verdict-empty` (`:81`), the `fcPulse` animation usage (`:216`), and the
   `.is-open-question` nav rules handled in step 3.
3. **`frontend/css/responsive.css`** — replace the modal block at `:42-48` with the §7 rules
   (surface radius/max-height, header wrap, 44px buttons, body padding, footer two-row layout,
   16px textarea). Remove `.modal.is-open-question .fc-nav*` rules.
4. **`frontend/css/tokens.css` / `base.css`** — **no token changes.** Optional in the same pass:
   delete now-unused `@keyframes fcPulse` (`base.css:190`) after confirming no other usage
   (`grep fcPulse frontend/` should return 0 hits).
5. **`frontend/js/features/flashcards.js`** — small, surgical:
   - `showCard()`: set `fcStatus.dataset.state` (`due`/`reps`/`new`); on the last card hide
     `#fcNext` and add `.primary` to `#fcNewSeries` (remove both otherwise); reset body scroll.
   - Remove the dead `$("fcRevealInfo").textContent = ""` line (`flashcards.js:96`).
   - Check handler: verdict strings without emoji (`"Tačno"` / `"Nije tačno"`, `:254`); add
     `class="fc-verdict-word …"` and `class="fc-verdict-pct"` in the built HTML (`:258-262`);
     after a successful verdict, focus `#fcNext` / `#fcNewSeries`.
   - `toggleReference()`: after unhiding, `scrollIntoView({ block: 'nearest' })` on `#fcReference`.
   - Edit button handler (`:275-276`): toggle the form section + sync `aria-expanded`;
     cancel hides and resets it. (Save flow unchanged; `showCard()` must also hide the form.)
6. **`frontend/js/features/voice.js`** — label strings without emoji at `:10, :26`
   ("Snimi odgovor") and `:45` ("Zaustavi snimanje"). No logic changes.
7. **Verify** per §11 before calling it done.

Reuse as-is: `trapFocus`, `toast`, `esc`, `md()` from `utils/`; `stopRecordingUI`; busy/jobBar
wiring; all fetch endpoints and payloads. Nothing in `state.js` needs to change.

Note on working tree: `frontend/css/` and `frontend/js/` are currently untracked and
`index.html` modified (in-progress split). Implementation builds on top of that state —
steps are mapped to the split files above; do not restructure further during this pass.

---

## 11. Verification

Screenshot matrix (all states, before/after pairs where useful):

- Desktop 1280×800, light + dark + sepia: initial question · reference revealed · verdict
  high · verdict mid · verdict low · evaluating · recording · edit open · last card.
- Mobile 390×844 and 360×740, light + dark: initial · recording · last card · long question
  (body scrolls, footer stays pinned).

Keyboard-only pass: Tab cycles header → body → footer and is trapped inside the modal;
textarea autofocus on open; Ctrl+Enter checks; verdict moves focus to Naprijed/Nova serija;
←/→ navigate outside inputs; Esc closes and focus returns to the launch button
(`state.lastFocus`).

Regression checks: create-cards flow untouched; "Za ponavljanje" loads due cards; edit save
updates the serif question; delete-last-card closes the modal with toast; no-cards case still
toasts without opening; voice answer path still transcribes into the textarea.

Measurable criteria:

- `#fcModal` has a computed background, 20px radius (16px ≤640px) and `--shadow`; header and
  footer sit on `--panel`, not on the scrim.
- No emoji anywhere in modal strings: `grep -n "🎤\|✅\|❌" frontend/index.html frontend/js/features/flashcards.js frontend/js/features/voice.js` returns nothing inside modal code (the ✅ toast at `flashcards.js:199` is outside the modal — fix in the same pass only if trivial, otherwise leave noted).
- No infinite animations inside the modal (recording dot static); `prefers-reduced-motion` pass shows no movement beyond opacity.
- Mobile: all modal buttons ≥44px tall; 360px viewport has no horizontal scrollbar.
- Contrast spot-checks (target ≥4.5:1 for body text): `--muted` on `--panel`, `--ink-soft` on
  `--panel`, `--ok` on `--ok-tint`, `--err` on `--err-tint` in all three themes.
- Dead code gone: `grep -n "opt\|fcRevealInfo\|stat-pill" frontend/` shows `.stat-pill` styled
  and no `.opt`/`fcRevealInfo` remnants in HTML/CSS/JS.

---

## 12. Acceptance criteria

1. One opaque surface (§3.1) containing header, progress, scrolling body and footer; no element
   of the modal renders directly on the scrim.
2. Question is left-aligned serif, sized per §5, with no forced minimum height; a one-line
   question occupies one-line height.
3. Subject label sits in flow above the question, never overlapping text.
4. Accent color appears only on: progress fill, primary button, correct-verdict word.
   Error red only on: due status, low verdict, delete hover, recording state.
5. Reference, edit, answer and verdict sections are hairline-separated plain blocks inside the
   surface (§3.6–3.9); the only tinted fills are the status pill, score pill, verdict background
   (`--code-bg`) and recording state.
6. All §8 states implemented, including evaluating, recording (static dot), edit-open,
   first-card (Prev disabled) and last-card (Nova serija primary, Naprijed hidden).
7. Mobile rules (§7) pass at 390px and 360px with 44px targets and pinned footer.
8. Motion limited to §6; no flip, no loops, single `--ease`.
9. Verification matrix (§11) completed with screenshots retained next to the PR/change.

---

## 13. Open questions (non-blocking defaults chosen above)

- **MCQ cards:** mockups n9/n10/v1-4 assumed multiple-choice cards, but the data model
  (`{q, a}`) and shipped JS have no options path. Default: delete the dead option CSS now;
  revisit MCQ as a separate feature if generated cards ever carry options.
- **Delete confirmation:** native `confirm()` kept. A styled in-modal confirm is a follow-up,
  not part of this visual pass.
- **"Space to reveal"** (mockup hint): not implemented — conflicts with button activation (§9).
  ←/→ + Ctrl+Enter remain the keyboard accelerators.