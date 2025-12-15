from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from pydantic import BaseModel
from backend.models import Lecture, QAHistory, get_session
from backend.services import embedding_service

router = APIRouter(prefix="/api/qa", tags=["Q&A"])

class QuestionRequest(BaseModel):
    question: str

@router.post("/{lecture_id}")
async def ask_question(
    lecture_id: int,
    request: QuestionRequest,
    session: Session = Depends(get_session)
):
    """Ask question about lecture"""
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    if not lecture.transcript:
        raise HTTPException(status_code=400, detail="Lecture must be transcribed first")
    
    # Get answer
    answer = embedding_service.query(lecture.id, request.question)
    
    # Save to history
    qa = QAHistory(
        lecture_id=lecture.id,
        question=request.question,
        answer=answer
    )
    session.add(qa)
    session.commit()
    
    return {
        "question": request.question,
        "answer": answer
    }

@router.get("/{lecture_id}/history")
async def get_qa_history(
    lecture_id: int,
    session: Session = Depends(get_session)
):
    """Get Q&A history for lecture"""
    from sqlmodel import select
    
    statement = select(QAHistory).where(QAHistory.lecture_id == lecture_id)
    history = session.exec(statement).all()
    
    return {"history": history}