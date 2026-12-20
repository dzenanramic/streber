"""Lokalna transkripcija glasa (faster-whisper, batch).

Model se učitava lijeno jednom (singleton) — ~1.5 GB keširano nakon
prvog poziva. Vidi docs/voice-mode-plan.md.
"""

import tempfile
import threading
from pathlib import Path

from ..config import get_settings
from ..logging_config import get_logger

logger = get_logger(__name__)

_model = None
_lock = threading.Lock()


def _load_model():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel

        name = get_settings().whisper_model
        logger.info("Učitavam faster-whisper model: %s", name)
        _model = WhisperModel(name, device="cpu", compute_type="int8")
    return _model


def transcribe_audio(data: bytes, suffix: str = ".webm") -> str:
    """Audio bajtovi -> tekst. Jezik fiksno bosanski (bs)."""
    model = _load_model()
    with _lock:
        return _transcribe_locked(model, data, suffix)
def _transcribe_locked(model, data, suffix):
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as f:
        f.write(data)
        path = Path(f.name)
    try:
        segments, _info = model.transcribe(str(path), language=get_settings().whisper_language)
        return " ".join(s.text.strip() for s in segments).strip()
    finally:
        path.unlink(missing_ok=True)
