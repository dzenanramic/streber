"""Konvertuj postojeće kartice u otvorena pitanja i ukloni legacy kolone.

Redoslijed (vidi implementation_plan.md):
1. Pokreni ovu skriptu DOK legacy kolone (type/options/correct_answers) još
   postoje u DB-u — skripta ih čita preko raw SQL-a da bi MCQ pitanja
   mogla preformulisati u otvorena.
2. Zatim pokreni sa --drop-legacy-columns da obrišeš kolone
   (ALTER TABLE flashcards DROP COLUMN IF EXISTS ...).

Primjeri:
    uv run python scripts/convert_to_open_questions.py --dry-run
    uv run python scripts/convert_to_open_questions.py --subject patologija
    uv run python scripts/convert_to_open_questions.py --drop-legacy-columns
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from sqlalchemy import inspect, text  # noqa: E402

from app.database import SessionLocal, engine  # noqa: E402
from app.schemas.flash_cards_schema import content_hash_of  # noqa: E402

TABLE = "flashcards"
LEGACY_COLUMNS = ("type", "options", "correct_answers")

REWRITE_PROMPT = """Ti si alat koji pretvara pitanja za učenje u OTVORENA pitanja.
Dobijaš pitanje, ponuđene opcije (ako ih ima) i postojeće odgovore (ako ih ima).

Zadatak:
1. Preformuliši pitanje u samostalno otvoreno pitanje koje traži isti sadržaj.
   Ukloni fraze tipa "Koji od sljedećih...", "Tačno ili netačno", dopunu crtama itd.,
   ali NE mijenjaj značenje i ne dodaj vlastito znanje.
2. Odgovor je TAČNO JEDAN sažet, direktan referentni odgovor (1-3 rečenice,
   na bosanskom), izveden iz opcija/odgovora ispod. Ako je pitanje bilo
   višestruki izbor sa više tačnih opcija, odgovor navodi sve tačne stavke.
   Ako iz opcija i odgovora odgovor nije izvodiv, vrati prazan string za "answer".

IZLAZ: samo JSON objekat oblika {"question": string, "answer": string}.
Bez objašnjenja i bez markdown blokova.
"""


# --- čiste pomoćne funkcije (testirane bez DB-a / mreže) ---------------------

def needs_conversion(row: dict) -> bool:
    """Kartica treba konverziju ako nije otvoreno, ima opcije ili nema odgovor."""
    card_type = (row.get("type") or "").strip().lower()
    options = row.get("options") or []
    answers = row.get("answers") or []
    if card_type and card_type != "otvoreno":
        return True
    if options:
        return True
    if not any(str(a).strip() for a in answers):
        return True
    return False


def parse_rewrite(raw: str) -> dict:
    """Parsiraj LLM odgovor u {"question": str, "answer": str}."""
    if raw is None:
        raise ValueError("LLM nije vratio odgovor")
    text = raw.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
    data = json.loads(text)
    if not isinstance(data, dict):
        raise ValueError(f"Neočekivan oblik LLM odgovora: {type(data).__name__}")
    return {
        "question": str(data.get("question") or "").strip(),
        "answer": str(data.get("answer") or "").strip(),
    }


def build_rewrite_payload(row: dict) -> str:
    lines = [f"Pitanje: {row.get('question') or ''}"]
    if row.get("type"):
        lines.append(f"Tip: {row['type']}")
    if row.get("options"):
        lines.append(f"Opcije: {json.dumps(row['options'], ensure_ascii=False)}")
    if row.get("correct_answers"):
        lines.append(f"Tačne opcije: {row['correct_answers']}")
    if row.get("answers"):
        lines.append(f"Postojeći odgovori: {json.dumps(row['answers'], ensure_ascii=False)}")
    return "\n".join(lines)


# --- DB pristup --------------------------------------------------------------

def _columns(conn) -> set[str]:
    return {c["name"] for c in inspect(conn).get_columns(TABLE)}


def fetch_candidate_rows(db, subject: str | None = None) -> list[dict]:
    """Sve kartice (sa dostupnim legacy kolonama) koje trebaju konverziju."""
    conn = db.connection()
    cols = _columns(conn)
    select_cols = ["id", "subject", "question", "answers"]
    for legacy in LEGACY_COLUMNS:
        if legacy in cols:
            select_cols.append(legacy)
    sql = f"SELECT {', '.join(select_cols)} FROM {TABLE}"  # noqa: S608 - fiksna lista kolona
    if subject:
        sql += " WHERE subject = :subject"
    rows = [dict(r) for r in db.execute(text(sql), {"subject": subject}).mappings()]
    return [r for r in rows if needs_conversion(r)]


def fetch_row(db, card_id: int) -> dict | None:
    conn = db.connection()
    cols = _columns(conn)
    select_cols = ["id", "subject", "question", "answers"]
    for legacy in LEGACY_COLUMNS:
        if legacy in cols:
            select_cols.append(legacy)
    row = db.execute(
        text(f"SELECT {', '.join(select_cols)} FROM {TABLE} WHERE id = :id"),  # noqa: S608
        {"id": card_id},
    ).mappings().first()
    return dict(row) if row else None


def hash_taken(db, card_hash: str, exclude_id: int) -> bool:
    existing = db.scalar(
        text(f"SELECT id FROM {TABLE} WHERE content_hash = :h AND id != :id LIMIT 1"),  # noqa: S608
        {"h": card_hash, "id": exclude_id},
    )
    return existing is not None


def drop_legacy_columns(db) -> list[str]:
    """Obriši legacy kolone ako postoje; vrati obrisane."""
    dropped = []
    for col in LEGACY_COLUMNS:
        db.execute(text(f"ALTER TABLE {TABLE} DROP COLUMN IF EXISTS {col}"))  # noqa: S608
        dropped.append(col)
    db.commit()
    return dropped


# --- LLM / RAG ----------------------------------------------------------------

def rewrite_with_llm(row: dict) -> dict:
    from app.clients.deepseek_client import client

    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": REWRITE_PROMPT},
            {"role": "user", "content": build_rewrite_payload(row)},
        ],
        temperature=0.2,
        response_format={"type": "json_object"},
    )
    return parse_rewrite(response.choices[0].message.content)


def _rag_fallback_answer(question: str) -> str:
    from app.config import get_settings
    from app.dependencies.embed_dependencies import get_embed_model
    from app.services.question_service import QuestionService

    service = QuestionService(settings=get_settings(), embed_model=get_embed_model())
    answer = service.get_answers(question)
    return str(answer).strip() if answer else ""


# --- glavna logika --------------------------------------------------------------

def convert_card(db, row: dict, *, dry_run: bool, rag_fallback=None, rewrite=None) -> str:
    """Vrti jednu karticu. Vraća status: 'converted' | 'dry-run' | 'skipped'."""
    rewrite = rewrite or rewrite_with_llm
    rag_fallback = rag_fallback or _rag_fallback_answer

    rewritten = rewrite(row)
    new_question = rewritten.get("question") or (row.get("question") or "").strip()
    answer = rewritten.get("answer") or ""
    if not answer:
        answers = row.get("answers") or []
        if answers and any(str(a).strip() for a in answers):
            answer = str(answers[0]).strip()
    if not answer:
        answer = rag_fallback(new_question)
    if answer.strip().lower().startswith("na osnovu dostupnih podataka ne mogu"):
        print(f"  [preskačem id={row['id']}] RAG nema odgovor u kontekstu")
        return "skipped"
    if not new_question or not answer:
        print(f"  [preskačem id={row['id']}] nema pitanja/odgovora nakon konverzije")
        return "skipped"

    print(f"  id={row['id']} ({row.get('subject')}): {row.get('question')!r}")
    print(f"    -> {new_question!r}")
    print(f"    -> answers={answer!r}")
    if dry_run:
        return "dry-run"

    new_hash = content_hash_of(row.get("subject") or "", new_question)
    if hash_taken(db, new_hash, row["id"]):
        print(f"  [preskačem id={row['id']}] hash kolizija sa postojećom karticom")
        return "skipped"

    db.execute(
        text(f"UPDATE {TABLE} SET question = :q, answers = CAST(:a AS JSON), content_hash = :h WHERE id = :id"),  # noqa: S608
        {"q": new_question, "a": json.dumps([answer], ensure_ascii=False), "h": new_hash, "id": row["id"]},
    )
    # Očisti legacy kolone ako još postoje (čita ih tek sljedeći prolaz).
    cols = _columns(db.connection())
    if "type" in cols:
        db.execute(text(f"UPDATE {TABLE} SET type = 'otvoreno' WHERE id = :id"), {"id": row["id"]})  # noqa: S608
    if "options" in cols:
        db.execute(text(f"UPDATE {TABLE} SET options = CAST(:o AS JSON) WHERE id = :id"), {"id": row["id"], "o": "[]"})  # noqa: S608
    if "correct_answers" in cols:
        db.execute(text(f"UPDATE {TABLE} SET correct_answers = NULL WHERE id = :id"), {"id": row["id"]})  # noqa: S608
    db.commit()  # commit po kartici
    return "converted"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="Samo pregled, bez izmjena u DB-u")
    parser.add_argument("--subject", default=None, help="Konvertuj samo kartice ovog predmeta")
    parser.add_argument("--limit", type=int, default=None, help="Maksimalan broj kartica (npr. za probu)")
    parser.add_argument(
        "--drop-legacy-columns",
        action="store_true",
        help="Nakon konverzije obriši kolone type/options/correct_answers iz tabele",
    )
    args = parser.parse_args(argv)

    db = SessionLocal()
    try:
        rows = fetch_candidate_rows(db, subject=args.subject)
        if args.limit is not None:
            rows = rows[:args.limit]
        print(f"Pronađeno {len(rows)} kartica za konverziju"
              f"{f' (subject={args.subject})' if args.subject else ''}.")
        counts = {"converted": 0, "dry-run": 0, "skipped": 0}
        for row in rows:
            try:
                status = convert_card(db, row, dry_run=args.dry_run)
            except Exception as exc:  # jedna loša kartica ne ruši seriju
                db.rollback()
                print(f"  [greška id={row.get('id')}] {exc}")
                status = "skipped"
            counts[status] = counts.get(status, 0) + 1
        print(f"Gotovo: {counts}")

        if args.drop_legacy_columns and not args.dry_run:
            remaining = fetch_candidate_rows(db, subject=args.subject)
            if remaining:
                print(f"NE brišem kolone: još {len(remaining)} kartica treba konverziju.")
                return 1
            dropped = drop_legacy_columns(db)
            print(f"Obrisane legacy kolone: {', '.join(dropped)}")
        return 0
    finally:
        db.close()


if __name__ == "__main__":
    sys.exit(main())
