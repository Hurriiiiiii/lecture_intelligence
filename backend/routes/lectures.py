# from fastapi import APIRouter, Depends
# from sqlmodel import Session, select
# from backend.models import Lecture, get_session

# router = APIRouter(prefix="/api/lectures", tags=["Lectures"])

# @router.get("")
# async def list_lectures(session: Session = Depends(get_session)):
#     """Get all lectures"""
#     statement = select(Lecture).order_by(Lecture.created_at.desc())
#     lectures = session.exec(statement).all()
#     return lectures

from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from backend.models import Lecture, User, get_session
from backend.utils.auth import get_current_user
from typing import List

router = APIRouter(prefix="/api/lectures", tags=["Lectures"])

@router.get("", response_model=List[dict])
async def list_lectures(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get all lectures for current user (requires authentication)"""
    statement = select(Lecture).where(
        Lecture.user_id == current_user.id
    ).order_by(Lecture.created_at.desc())
    
    lectures = session.exec(statement).all()
    
    # Convert to list of dicts
    return [
        {
            "id": lecture.id,
            "title": lecture.title,
            "source_type": lecture.source_type,
            "source_value": lecture.source_value,
            "abstract": lecture.abstract,
            "created_at": lecture.created_at.isoformat(),
            "updated_at": lecture.updated_at.isoformat()
        }
        for lecture in lectures
    ]