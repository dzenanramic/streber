"""Jev (TypeSafe AI) klijent — evaluacija otvorenog odgovora.

Jedan POST /v1/systemone poziv sa dva pitanja:
- "correct" (Noul): da li je korisnikov odgovor tačan u odnosu na referentni.
- "quality" (Score 1-5): koliko je odgovor potpun.

Referenca: https://docs.typesafe.ai/api/system-one
Env: TYPESAFE_API_KEY (config.typesafe_api_key), TYPESAFE_API_URL,
     TYPESAFE_MODEL.
"""

import httpx

from ..config import get_settings
from ..logging_config import get_logger

logger = get_logger(__name__)


class JevError(RuntimeError):
    """TypeSafe API nije dostupan / vratio grešku — ruta vraća 502."""


def _num(d: dict, *keys):
    for k in keys:
        v = d.get(k)
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return float(v)
    return None


class JevClient:
    def __init__(self, api_key: str | None = None, base_url: str | None = None,
                 model: str | None = None, timeout: float = 20.0):
        s = get_settings()
        self.api_key = api_key if api_key is not None else s.typesafe_api_key
        self.base_url = (base_url or s.typesafe_api_url).rstrip("/")
        self.model = model or s.typesafe_model
        self.timeout = timeout

    async def evaluate_answer(self, question: str, reference_answer: str,
                              user_answer: str) -> dict:
        """Vrati {"probability": float 0-1, "score": int|None}."""
        payload = {
            "model": self.model,
            "state": {
                "question": question,
                "reference_answer": reference_answer,
                "user_answer": user_answer,
            },
            "questions": {
                "correct": {
                    "type": "noul",
                    "instructions": (
                        "Is `user_answer` a correct answer to `question`, judging "
                        "semantically against `reference_answer`? Ignore wording "
                        "and language differences; missing key facts = false."
                    ),
                },
                "quality": {
                    "type": "score",
                    "instructions": (
                        "How complete and correct is `user_answer` as an answer "
                        "to `question`, compared with `reference_answer`?"
                    ),
                    "criteria": [
                        {"what": "Wrong, empty or unrelated"},
                        {"what": "mostly wrong, missing the key point"},
                        {"what": "Partially correct — main point present, details missing"},
                        {"what": "Correct with minor omissions"},
                        {"what": "Fully correct and complete"},
                    ],
                },
            },
        }
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                res = await client.post(
                    f"{self.base_url}/v1/systemone",
                    json=payload,
                    headers={"Authorization": f"Bearer {self.api_key}",
                             "Content-Type": "application/json"},
                )
                res.raise_for_status()
                data = res.json()
        except (httpx.HTTPError, ValueError) as exc:
            logger.warning("Jev poziv nije uspio: %s", exc)
            raise JevError(f"Jev evaluacija nije dostupna: {exc}") from exc

        answers = data.get("answers") or {}
        correct = answers.get("correct") or {}
        quality = answers.get("quality") or {}
        probability = _num(correct, "noul", "probability", "value")
        if probability is None:
            raise JevError("Jev odgovor bez Noul vjerovatnoće")
        raw_score = _num(quality, "score", "value")
        score = round(raw_score) if raw_score is not None else None
        return {"probability": max(0.0, min(1.0, probability)), "score": score}


def get_jev_client() -> JevClient:
    return JevClient()
