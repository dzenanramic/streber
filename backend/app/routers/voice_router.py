import asyncio

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile

from ..config import Settings, get_settings
from ..logging_config import get_logger
from ..services.voice_service import transcribe_audio

logger=get_logger(__name__)
_transcribe=transcribe_audio
router=APIRouter(prefix="/voice",tags=["voice"])
ALLOWED={".webm",".wav",".mp3",".ogg",".m4a",".mp4",".flac"}
@router.post("/transcribe")
async def transcribe(audio: UploadFile=File(...), settings: Settings=Depends(get_settings)):
    data=await audio.read()
    if not data: raise HTTPException(422,"Prazan audio fajl")
    if len(data)>settings.max_audio_bytes: raise HTTPException(413,"Audio prevelik")
    suffix="."+(audio.filename.rsplit(".",1)[-1].lower() if audio.filename and "." in audio.filename else "webm")
    if suffix not in ALLOWED: raise HTTPException(415,f"Nepodržan format {suffix}")
    if suffix==".mp4": suffix=".m4a"
    try: text=await asyncio.to_thread(_transcribe,data,suffix)
    except Exception as exc:
        logger.exception("Transkripcija nije uspjela"); raise HTTPException(502,f"Transkripcija: {exc}") from exc
    return {"text":text}
