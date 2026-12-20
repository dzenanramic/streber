import asyncio
import json

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse

from ..dependencies.question_dependencies import get_question_service
from ..models.question_model import QuestionModel, QuestionOut

router=APIRouter(prefix="/question",tags=["question"])
@router.post("/",response_model=QuestionOut)
async def get_answer(payload: QuestionModel, service=Depends(get_question_service)):
    return await asyncio.to_thread(service.get_answer_with_sources, payload.text)
@router.post("/stream")
async def get_answer_stream(payload: QuestionModel, service=Depends(get_question_service)):
    result=await asyncio.to_thread(service.get_answer_with_sources, payload.text)
    async def gen():
        yield f"data: {json.dumps({'type':'sources','sources':result['sources']},ensure_ascii=False)}\n\n"
        for i in range(0,len(result["answer"]),120):
            yield f"data: {json.dumps({'type':'chunk','text':result['answer'][i:i+120]},ensure_ascii=False)}\n\n"
        yield f"data: {json.dumps({'type':'done'},ensure_ascii=False)}\n\n"
    return StreamingResponse(gen(),media_type="text/event-stream",headers={"Cache-Control":"no-cache","X-Accel-Buffering":"no"})
