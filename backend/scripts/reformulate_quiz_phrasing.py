"""Reformulise kartice čija pitanja i dalje zvuče kao kviz („Koje tvrdnje su tačne…“, „Označite…“, „Koji od navedenih…“)
u samostalna otvorena pitanja, i preformuliše odgovor u pozitivnu tvrdnju o činjenicama.

Upotreba (iz backend/):
    uv run python scripts/reformulate_quiz_phrasing.py --dry-run
    uv run python scripts/reformulate_quiz_phrasing.py
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import text  # noqa: E402

from app.clients import deepseek_client  # noqa: E402
from app.database import SessionLocal  # noqa: E402
from app.schemas.flash_cards_schema import content_hash_of  # noqa: E402

TABLE = "flashcards"

QUIZ_PATTERN = re.compile(
    r"(koje (su )?tvrdnj|koja (je |su )?tvrdnja|koje su (ne)?tačne|tačn[ea] tvrdnj|naveden"
    r"|koji od (sljede|navedenih)|koja od (sljede|navedenih)|ozna(č|c)i|zaokruži"
    r"|procijen|šta (nije |je )?tačno|šta od navedenog|nisu tačne|su tačne\?)",
    re.IGNORECASE,
)
# Frazе koje pitanje NE smije sadržavati nakon reformulacije.
BANNED = ("tvrdnj", "označi", "zaokruži", "naveden", "sljedeć", "tačn", "netačn", "procijen")

REWRITE_PROMPT = """Preformuliši flash karticu u samostalno otvoreno pitanje. Trenutno pitanje zvuči kao kviz (npr. „Koje tvrdnje su tačne/t)",
a odgovor navodi koje su tvrdnje tačne/netačne. Tvoj zadatak:
- Novo pitanje mora pitati direktno za sadržaj (činjenice), bez spominjanja tvrdnji, opcija, „tačno/netačno“ i bez upućivanja na kviz.
- Ako prvobitno pitanje pita šta je netačno, novo pitanje pitaj za stvarne činjenice o temi (pravilan odgovor), a ne „šta nije tačno“.
- Novi odgovor mora biti sažeta pozitivna tvrdnja/tačan sadržaj — bez fraza „tačna je tvrdnja da“, „netačne su tvrdnje da“, „ostale tvrdnje su tačne“.
- Ne izmišljaj nove činjenice; koristi samo sadržaj postojećeg odgovora i pitanja.
- Pitanje na bosanskom, odgovor 1-3 rečenice.

Odgovori SAMO JSON: {"question": "...", "answer": "..."}"""


def is_quiz_phrased(question: str) -> bool:
    return bool(question and QUIZ_PATTERN.search(question))


def parse_rewrite(raw: str) -> dict | None:
    if not raw:
        return None
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw.strip())
    try:
        data = json.loads(cleaned)
    except (json.JSONDecodeError, TypeError):
        return None
    if not isinstance(data, dict):
        return None
    question = str(data.get("question") or "").strip()
    answer = str(data.get("answer") or "").strip()
    if not question or not answer:
        return None
    if any(b in question.lower() for b in BANNED):
        return None
    return {"question": question, "answer": answer}


def fetch_quiz_rows(db) -> list[dict]:
    rows = db.execute(text(f"SELECT id, subject, question, answers FROM {TABLE} ORDER BY id")).mappings().all()  # noqa: S608
    return [dict(r) for r in rows if is_quiz_phrased(str(r["question"] or ""))]


def rewrite_with_llm(row: dict) -> dict | None:
    answers = row.get("answers") or []
    payload = f"Pitanje: {row['question']}\nOdgovor: {answers[0] if answers else ''}"
    resp = deepseek_client.client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": REWRITE_PROMPT},
            {"role": "user", "content": payload},
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
    )
    return parse_rewrite(resp.choices[0].message.content or "")


def reformulate_card(db, row: dict, *, dry_run: bool, rewrite=None) -> str:
    rewrite = rewrite or rewrite_with_llm
    result = rewrite(row)
    if not result:
        print(f"  [preskačem id={row['id']}] LLM nije dao upotrebljivu reformulaciju")
        return "skipped"
    if dry_run:
        return "dry-run"
    new_hash = content_hash_of(row["subject"], result["question"])
    clash = db.execute(
        text(f"SELECT id FROM {TABLE} WHERE content_hash = :h AND id != :id"),  # noqa: S608
        {"h": new_hash, "id": row["id"]},
    ).first()
    if clash:
        print(f"  [preskačem id={row['id']}] hash kolizija sa postojećom karticom")
        return "skipped"
    db.execute(
        text(f"UPDATE {TABLE} SET question = :q, answers = CAST(:a AS JSON), content_hash = :h WHERE id = :id"),  # noqa: S608
        {"q": result["question"], "a": json.dumps([result["answer"]], ensure_ascii=False),
         "h": new_hash, "id": row["id"]},
    )
    db.commit()
    return "converted"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    db = SessionLocal()
    try:
        rows = fetch_quiz_rows(db)
        print(f"Pronađeno {len(rows)} kartica s kviz frazom.")
        counts: dict[str, int] = {}
        for row in rows:
            try:
                status = reformulate_card(db, row, dry_run=args.dry_run)
            except Exception as exc:  # noqa: BLE001
                db.rollback()
                print(f"  [greška id={row['id']}] {exc}")
                status = "skipped"
            counts[status] = counts.get(status, 0) + 1
            print(f"  id={row['id']}: {status}")
        print(f"Gotovo: {counts}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
