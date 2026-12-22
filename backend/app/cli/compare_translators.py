"""Blind comparison: the same English cards translated by each configured model.

    python -m app.cli.compare_translators --limit 30

Writes a file for the reader (translators shown only as A, B, C) and a key.
"""

import argparse
import random
from datetime import datetime
from pathlib import Path

from sqlalchemy import select

from ..clients.llm import LLMError, chat_json, provider_config
from ..database import SessionLocal
from ..models import FlashCard
from ..services import card_prompts as prompts

OUT = Path(__file__).resolve().parents[2] / "data" / "comparisons"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=30)
    parser.add_argument("--providers", default="deepseek,muse,local")
    args = parser.parse_args(argv)

    providers = []
    for name in args.providers.split(","):
        try:
            provider_config(name)
            providers.append(name)
        except LLMError as exc:
            print(f"Skipping: {exc}")
    with SessionLocal() as db:
        cards = db.scalars(select(FlashCard).where(FlashCard.question_en.is_not(None))
                           .order_by(FlashCard.id.desc()).limit(args.limit)).all()
    if len(providers) < 2 or not cards:
        print("Need at least two configured translators and some generated cards.")
        return 1

    source = [{"id": c.id, "question": c.question_en, "answer": c.answer_en,
               "passage": c.quote_en} for c in cards]
    results = {}
    for name in providers:
        translated = {}
        for i in range(0, len(source), 5):
            try:
                data = chat_json(prompts.TRANSLATE,
                                 {"glossary": prompts.GLOSSARY, "cards": source[i:i + 5]}, provider=name)
                translated.update({c.get("id"): c for c in data.get("cards") or []})
            except LLMError as exc:
                print(exc)
        results[name] = translated
        print(f"{name}: {len(translated)}/{len(source)}")

    order = random.sample(providers, len(providers))
    letters = dict(zip("ABC", order, strict=False))
    lines = ["# Koji prijevod je najbolji? A, B ili C", ""]
    for n, card in enumerate(source, 1):
        lines += [f"## Kartica {n}", ""]
        for letter, name in letters.items():
            item = results[name].get(card["id"]) or {}
            lines += [f"**{letter}. Pitanje:** {item.get('question', '—')}",
                      f"**{letter}. Odgovor:** {item.get('answer', '—')}", ""]
    OUT.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M")
    (OUT / f"{stamp}.md").write_text("\n".join(lines), encoding="utf-8")
    (OUT / f"{stamp}-key.txt").write_text(
        "".join(f"{k} = {v}\n" for k, v in letters.items()), encoding="utf-8")
    print(f"Read {OUT / (stamp + '.md')}; the key is in {stamp}-key.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
