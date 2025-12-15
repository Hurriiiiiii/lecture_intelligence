from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from backend.models import Lecture, get_session
from backend.services import summarization_service

router = APIRouter(prefix="/api/summarize", tags=["Summarization"])

@router.post("/{lecture_id}")
async def summarize_lecture(
    lecture_id: int,
    session: Session = Depends(get_session)
):
    """Generate summary for lecture"""
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    if not lecture.transcript:
        raise HTTPException(status_code=400, detail="Lecture must be transcribed first")
    
    # Generate summaries
    abstract, detailed = summarization_service.summarize_transcript(lecture.transcript)
    
    # Update lecture
    lecture.abstract = abstract
    lecture.detailed_summary = detailed
    session.add(lecture)
    session.commit()
    
    return {
        "message": "Summary generated",
        "lecture_id": lecture.id,
        "abstract": abstract,
        "detailed_summary": detailed
    }