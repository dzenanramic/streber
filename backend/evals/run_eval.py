"""Run the golden set against the live system and save results for RAGAS.

Usage (from backend/, stack must be up):
    UV_CACHE_DIR=/tmp/uv-cache uv run python evals/run_eval.py

For each question: retrieves chunks + generates an answer via the same
QuestionService the REST/MCP layers use, then writes evals/results.json.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.config import get_settings
from app.dependencies.embed_dependencies import get_embed_model
from app.logging_config import setup_logging
from app.services.question_service import QuestionService

setup_logging()

EVALS_DIR = Path(__file__).resolve().parent


def main() -> None:
    golden = json.loads((EVALS_DIR / "golden_set.json").read_text(encoding="utf-8"))
    service = QuestionService(settings=get_settings(), embed_model=get_embed_model())

    results = []
    for item in golden:
        chunks = service.retrieve(item["question"], top_k=5)
        response = service.get_answers(item["question"], top_k=5)
        results.append(
            {
                "id": item["id"],
                "question": item["question"],
                "retrieved_contexts": [c.text for c in chunks],
                "retrieved_files": [c.file_name for c in chunks],
                "response": response,
                "expected_keywords": item["expected_keywords"],
                "source_file": item["source_file"],
            }
        )
        print(f"{item['id']}: {len(chunks)} chunk(s)")

    out = EVALS_DIR / "results.json"
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")

    hits = sum(
        1
        for r in results
        if any(kw.lower() in r["response"].lower() for kw in r["expected_keywords"])
    )
    print(f"\nDone: {len(results)} questions -> {out}")
    print(f"Responses containing at least one expected keyword: {hits}/{len(results)}")


if __name__ == "__main__":
    main()
