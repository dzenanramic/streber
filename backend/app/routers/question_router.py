import asyncio
import json

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from ..database import get_db
from ..dependencies.question_dependencies import get_question_service
from ..models.question_model import QuestionModel, QuestionOut
from ..services.subject_service import normalize_subject
from ..services.topic_service import textbook_scope

router=APIRouter(prefix="/question",tags=["question"])


def get_scope(payload: QuestionModel, db=Depends(get_db)):
    subject = normalize_subject(payload.subject or "")
    return textbook_scope(db, subject) if subject else None


@router.post("/",response_model=QuestionOut)
async def get_answer(payload: QuestionModel, service=Depends(get_question_service),
                     scope=Depends(get_scope)):
    return await asyncio.to_thread(service.get_answer_with_sources, payload.text, scope=scope)


@router.post("/stream")
async def get_answer_stream(payload: QuestionModel, service=Depends(get_question_service),
                            scope=Depends(get_scope)):
    result=await asyncio.to_thread(service.get_answer_with_sources, payload.text, scope=scope)
    async def gen():
        yield f"data: {json.dumps({'type':'sources','sources':result['sources']},ensure_ascii=False)}\n\n"
        for i in range(0,len(result["answer"]),120):
            yield f"data: {json.dumps({'type':'chunk','text':result['answer'][i:i+120]},ensure_ascii=False)}\n\n"
        yield f"data: {json.dumps({'type':'done'},ensure_ascii=False)}\n\n"
    return StreamingResponse(gen(),media_type="text/event-stream",headers={"Cache-Control":"no-cache","X-Accel-Buffering":"no"})
