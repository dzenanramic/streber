# Voice mode — plan (odluka od 2026-12-08)

## Odluka
Kada dođe vrijeme da dodamo voice mode, koristimo **batch varijantu** (ona koja je testirana i odobrena), **ne streaming**.

## Tok
1. Kartica se pojavi na ekranu (bez čitanja naglas).
2. Osoba odgovara glasom u mikrofon (jedan cijeli snimak).
3. Audio se pošalje na backend na transkripciju.
4. Transkript ide u LLM.

## Tehnologija
- **STT:** `faster-whisper`, model `medium`, `language="bs"`, CPU int8.
  - Pokreće se lokalno u backendu (Python paket, bez cloud API-ja i troška).
  - Model se skida jednom (~1,5 GB) i kešira.
  - Transkripcija odgovora od 10–30s: ~5–15s na CPU.
  - Poređenje sa `small`: `medium` je tačniji za bosanski/medicinske termine.
- **Backend:** novi endpoint `POST /voice/transcribe` (multipart audio → `{"text": "..."}`),
  novi servis `backend/app/services/voice_service.py`, router `backend/app/routers/voice_router.py`.
- **Frontend:** u modalu kartica (`frontend/index.html`) — dugme za snimanje (MediaRecorder),
  slanje audia, prikaz transkripta, pa slanje u postojeći LLM tok.

## Testiranje (urađeno)
- Test server i mockup (van projekta): `/tmp/streber-voice-test/` (`server.py`, `mockup.html`),
  pokreće se sa `uvicorn server:app --port 8011`.
- Testirana **batch** verzija: Snimaj → Zaustavi → Pošalji na transkripciju → transkript.
  **Odobrena — ovo koristimo.**
- Testirana i **streaming (komadi od 5s)** verzija: **odbijena** — ne koristiti.

## Otvoreno (za kasnije)
- Šta LLM radi sa usmenim odgovorom: ocjenjuje prema tačnom odgovoru sa kartice
  (tačno/netačno + objašnjenje) — prompt definisati kad dođe vrijeme.
- Da li se transkript prikazuje prije slanja LLM-u (predloženo: da, da korisnik vidi prepoznato).
