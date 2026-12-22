"""JSON chat calls against any OpenAI-compatible provider."""

import json

from openai import OpenAI

from ..config import get_settings


class LLMError(RuntimeError):
    pass


def provider_config(name: str) -> tuple[str, str, str]:
    """(base_url, api_key, model)"""
    s = get_settings()
    configs = {
        "deepseek": ("https://api.deepseek.com", s.deepseek_api_key, s.card_model),
        "muse": (s.muse_base_url, s.muse_api_key, s.muse_model),
        "local": (s.local_base_url, "local", s.local_model),
    }
    if name not in configs:
        raise LLMError(f"Unknown model provider '{name}'")
    base_url, key, model = configs[name]
    if not (base_url and key and model):
        raise LLMError(f"Provider '{name}' is not configured in backend/.env")
    return base_url, key, model


def chat_json(system: str, payload: dict, provider: str = "deepseek") -> dict:
    base_url, key, model = provider_config(provider)
    try:
        client = OpenAI(base_url=base_url, api_key=key, timeout=240, max_retries=2)
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            ],
            temperature=0.2,
            max_tokens=32000,  # reasoning tokens count against this too
            response_format={"type": "json_object"},
        )
        content = (response.choices[0].message.content or "").strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[-1].rsplit("```", 1)[0]
        data = json.loads(content)
    except Exception as exc:  # network, auth and malformed-output errors alike
        raise LLMError(f"{provider}: {exc}") from exc
    if not isinstance(data, dict):
        raise LLMError(f"{provider}: expected a JSON object")
    return data
