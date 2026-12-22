# Štreber frontend redesign, version 2

**In short:** the first attempt built its whole look around the book passage in the margin, and none of the 260 cards has one. Version 2 builds the look on what every card has: a question and an answer. The question sits on a dark blue field and the reference answer on a pink one, like the two dyes of an H&E slide.

**Scope:** plain HTML/CSS/JS, with no API or database changes. The pink and blue-black brand, recoloured logo, Literata and Schibsted Grotesk stay as decided.

## Why the first attempt failed
I checked `frontend/redesign/` with real cards at 1440 and 390 px.

- **Main idea:** 0 of 260 cards have a page, passage or source. The 280 px margin shows only "Nova kartica", so every card looks unfinished.
- **Structure:** it is a separate demo. `app.js` rewrites card and voice logic instead of using `js/features/`. Ratings do nothing, Edit/Report/Delete only show a notice, and Pitaj and Biblioteka are dead ends.
- **Layout:** "Provjeri" is about 390 px below the answer box on desktop. The content leans left beside the empty margin.
- **Hierarchy:** home repeats "Napravi kartice" 22 times. That is the action that costs money, and on a phone the list is 2,186 px tall.
- **Typography:** home alone uses 12 combinations of size, weight and font. Thin rules, square corners and a serif are also a stock AI look, listed as such in `frontend-design`.
- **Spacing:** gaps were set one by one with no scale. Home has 25 controls under 44 px high.
- **State:** a reload loses the series and the typed answer, and may bring different cards. Home says 15 new cards but starts 10.
- **Dead choices:** after "Prikaži odgovor" there are four rating buttons and three are disabled.

## 1. Visual direction and constraints

**The idea:** haematoxylin blue is the question, eosin pink is the answer. Colour fields do the work that thin rules did before. Nothing else on the screen competes with them.

- **Light:** page `#f8f9fc`, ink `#161a36`, muted `#5c6183`, question field `#232a5c`, answer field `#fbe3ec`, action `#b4235a`.
- **Dark:** page `#0f111e`, question field `#2a3168`, answer field `#43203a`, action `#ee7fa9`. Sepia users move to light.
- **Contrast:** text on these fields measures from 4.95:1 to 14:1. Input borders use `#7d82a0` (light) and `#6c7194` (dark), both above 3:1.
- **Green and red** appear only in the verdict, always with the word "Tačno" or "Nije tačno".
- **Type:** four sizes only: 14 meta, 16 controls, 18 reading, 28 question (22 on phones). Weights 400 and 600. Literata for card and book text, Schibsted for controls.
- **Spacing:** 4, 8, 12, 16, 24, 32, 48, 64. Reading column 680 px, centred, with equal edges.
- **Shape:** 6 px corners on controls, 8 px on menus, none on the two colour fields. Only menus and dialogs get a shadow.

**From `frontend-design`:** one bold element per screen, no bold word inside a headline, no small label above headings, no arrows on buttons, no dot-separated meta lines.

**From `taste-skill`:** one button pair, one corner scale, at most two nested boxes, verb-and-object buttons, one fact worded one way, no scroll effects, no violet. It is made for company websites, so I will not use its hero, photo, "deal" or finish-gate steps.

**`dashboard-design` is not used:** there are no charts or KPI cards. The API returns five counts and there are no reviews yet, so counts stay a sentence. Revisit it if a progress screen is added.

## 2. Screens and components

### Danas (`#/danas`)
```
Štreber   Danas  Pitaj  Biblioteka        Patologija v   Postavke
#################### blue field, full width ####################
   Danas: 15 novih kartica
   Sat nakon gram-negativne sepse nastupa hipotenzija…?
################################################################
   [Vježbaj 10 kartica]   Broj kartica: 10 v
   Nove kartice iz poglavlja
   1 Oštećenje ćelije…            12 Bubreg
```
- **Question field:** shows the first real card of today's series. Pressing "Vježbaj" keeps it in place and opens the answer box under it.
- **Start button:** its number is always the number of cards loaded, never the requested limit.
- **Chapter list:** the whole row is the button. It opens one inline panel with a count (10, 15, 30) and "Napravi kartice". Two columns from 1024 px; on phones it starts closed.
- **States:** loading; nothing left today; subject without cards; subject without a textbook (Farmakologija now); server unavailable with "Pokušaj ponovo".

### Vježbanje (`#/vjezbaj`)
```
Zatvori              3 od 10                   Više
#### Question, blue field ##########################
  [ Tvoj odgovor                                 ]
  Snimi    Prikaži odgovor             [Provjeri]
---- after checking --------------------------------
  Nije tačno, 2 od 5      your answer
==== Reference answer, pink field ==================
  Iz knjige, str. 42: passage   (only if it exists)
  [Ponovo] [Teško] [Dobro] [Lako]
```
- **Actions** sit directly under the answer on desktop and stick to the bottom on phones, above the keyboard.
- **After a check:** the suggested rating is highlighted and all four work. The model's certainty percentage goes away.
- **After "Prikaži odgovor":** one button, "Dalje", with the line "Računa se kao Ponovo". No disabled buttons.
- **If checking fails:** the answer is kept, the reference is shown and the student rates it.
- **Source:** drawn only when a passage exists. Otherwise no box, label or gap.
- **Više:** Uredi, Prijavi and Obriši. All open inline in place of browser pop-ups, and Obriši asks first.
- **End of series:** how many cards got each rating, and "Ponovi 4 kartice" for those marked Ponovo.

### Pitaj (`#/pitaj`)
- The question is a heading, the answer is reading text, and sources are listed under it with page when known. Same column at every width.
- The server sends text only once the whole answer is ready. Show "Tražim u knjigama" with "Prekini", not fake typing.
- Keep every current flow: quiz request, written list, cards on request, topic choices, topic not covered, no textbook, copy, retry, and clear with undo.
- Older saved chats have only file names as sources, and they must still open.

### Biblioteka (`#/biblioteka`)
- Two lists: books used for answers, and files for the chosen subject. Rows show a clean title, size and status; the raw file name is in the details.
- Title rule: drop the extension, `[site]` tags, `(pdf.io)`, `(1)` and long ID endings. Change all-caps to sentence case but keep CNS and GIT.
- States: uploading, duplicate, wrong type, over 50 MB, indexing failed, only in database, and "cannot delete" with the server's reason.
- Reindexing moves into the "Više" menu. "Predmet" gets an add option here and in the subject picker.

### State and data flow
- One `session` object holds card IDs, position, ratings and the unsent answer. It is saved in the browser per subject and day.
- On reload it restores the same cards through `/flash-cards/by-ids` and skips any deleted or reported ones.
- A rating moves on only after the server accepts it. On failure the card stays with "Pokušaj ponovo", and a double press sends once.
- Leaving a checked card saves the suggested rating, as it does today.
- Late replies for a previous card or subject are ignored.

### Responsive rules
- **360 to 639 px:** bottom bar with three tabs, hidden while practising; ratings in one row of four; full-width main button.
- **640 to 1023 px:** top navigation, one column.
- **1024 px and up:** same 680 px column; only the chapter list uses two.
- Controls are at least 44 px high. No sideways scroll at 320 px or 200% zoom.

### Micro-interactions, from `emil-design-eng`
- **Press:** buttons scale to 0.97 in 160 ms with a strong ease-out.
- **Menus:** 150 ms, growing from their button. **Notices:** 400 ms, interruptible.
- **No animation** on next card, revealing the answer, or anything started from the keyboard. These happen dozens of times a day.
- **Checking:** the button keeps its width and reads "Provjeravam". The question never moves when the result appears.
- **Recording:** elapsed time and "Zaustavi", with no pulsing dot. Reduced-motion settings remove all movement.
- **Keys:** Ctrl+Enter checks, 1 to 4 rate, Esc closes the menu first and then practice.

### Real content to test with
- Questions run from 33 to 232 characters, and 19 are over 180. Answers run from 10 to 927, usually about 125.
- Literata lacks the "→" and "₂" used in some cards, so I will add a fallback font and check it by eye.
- One card or more contains Cyrillic "у" and "а" in Latin text. That is a data fix, reported separately.
- Test cards must also include one with a passage, one without an answer, and Greek letters.

## 3. Build steps and acceptance criteria

**0. Safe start.** With your OK, commit the uncommitted backend work the new screens depend on. Set up a local test database, because the default one is the shared cloud database.
- [ ] Every test that writes runs against the local database, confirmed before the first write.

**1. Tokens and shell.** Colours, type, spacing, buttons, navigation and addresses, built in `frontend/` and not in a demo folder.
- [ ] No font size, colour or gap outside the tokens; a search of the CSS proves it.
- [ ] Back, Forward and reload work on all four addresses.

**2. Danas and Vježbanje, fully working.** Real ratings, voice, edit, report and delete.
- [ ] A 10-card series is finished with mouse, with keyboard only, and on a 390 px screen.
- [ ] Reload on card 4 with half an answer typed returns to the same card and text.
- [ ] A card without a source shows no empty area or leftover label.
- [ ] On desktop the main button is at most 24 px below the answer controls.
- [ ] Each screen has one filled pink button at most, and no action is repeated in a list.
- [ ] With the logo hidden, a screenshot still clearly belongs to a pathology study app.
- [ ] The longest question and the 927-character answer fit at 360 px without cutting or overlap.
- **Stop here for your verdict on the look.** Pitaj and Biblioteka start only after your yes.

**3. Pitaj.**
- [ ] Every flow listed above works, and an old saved chat opens.
- [ ] "Prekini" brings the question back for editing.

**4. Biblioteka.**
- [ ] All 21 current files have readable titles, and every listed state has been seen on screen.
- [ ] No browser `alert`, `confirm` or `prompt` is left anywhere.

**5. Clean-up.** Delete `frontend/redesign/` and unused CSS and JS.
- [ ] No gendered wording is left, such as "Koliko si znala?" or "Ocijeni se sama".
- [ ] Light and dark screenshots at 360, 768, 1024 and 1440 px are checked for all screens.

## 4. Post-build gates
These run only on a screen that works with real data and has met its step's criteria: first after step 2, then after steps 3 and 4. They never choose the direction. Where a tool disagrees with this plan, the plan wins and I note why.

1. **`/impeccable critique`** on the running screen. It uses two helper agents and may first ask for a short product description. *Pass:* no serious finding left open.
2. **`unslop`** in its light polish mode, so it fixes signs of generic design without inventing a new look. *Pass:* every sign is fixed or has a written reason.
3. **`web-design-guidelines`** on the changed files, for accessibility, forms, focus and touch. *Pass:* no open accessibility finding. It must be installed first.
4. **`/impeccable polish`** last, for small fixes only.
5. **Recheck:** repeat the step's acceptance list and compare screenshots, because polish can break working flows.

At most two rounds per screen. If a screen still looks generic, the fix belongs in section 1, not in more polish.

## Risks
- **Few cards show sources** until new ones are made from the textbook. The screens must look finished without them.
- **Launch blocker:** the Robbins file name carries a "Medicalstudyzone.com" tag. Confirm you have the rights before charging.
- **Not possible without API work:** progress per chapter, undoing a rating, and showing which part of an answer was missing. The last one would help students most.
