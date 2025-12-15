# from fastapi import APIRouter, Depends, HTTPException
# from sqlmodel import Session, select
# from pydantic import BaseModel
# from backend.models import Lecture, ChatMessage, get_session
# from backend.services import embedding_service
# import json

# router = APIRouter(prefix="/api/chat", tags=["Chat"])

# class MessageRequest(BaseModel):
#     content: str

# @router.post("/{lecture_id}/message")
# async def send_message(
#     lecture_id: int,
#     request: MessageRequest,
#     session: Session = Depends(get_session)
# ):
#     """Send a message and get response (stores in history)"""
#     lecture = session.get(Lecture, lecture_id)
#     if not lecture:
#         raise HTTPException(status_code=404, detail="Lecture not found")
    
#     if not lecture.transcript:
#         raise HTTPException(status_code=400, detail="Lecture must be transcribed first")
    
#     # Store user message
#     user_msg = ChatMessage(
#         lecture_id=lecture_id,
#         role="user",
#         content=request.content
#     )
#     session.add(user_msg)
    
#     # Get answer
#     try:
#         answer = embedding_service.query(lecture_id, request.content)
        
#         # Store assistant response
#         assistant_msg = ChatMessage(
#             lecture_id=lecture_id,
#             role="assistant",
#             content=answer
#         )
#         session.add(assistant_msg)
#         session.commit()
        
#         return {
#             "role": "assistant",
#             "content": answer
#         }
#     except Exception as e:
#         error_msg = ChatMessage(
#             lecture_id=lecture_id,
#             role="error",
#             content=str(e)
#         )
#         session.add(error_msg)
#         session.commit()
#         raise HTTPException(status_code=500, detail=str(e))

# @router.get("/{lecture_id}/history")
# async def get_chat_history(
#     lecture_id: int,
#     session: Session = Depends(get_session)
# ):
#     """Get complete chat history for a lecture"""
#     statement = select(ChatMessage).where(
#         ChatMessage.lecture_id == lecture_id
#     ).order_by(ChatMessage.created_at)
    
#     messages = session.exec(statement).all()
    
#     return {
#         "lecture_id": lecture_id,
#         "messages": [
#             {
#                 "id": msg.id,
#                 "role": msg.role,
#                 "content": msg.content if msg.role != "summary" else json.loads(msg.content),
#                 "created_at": msg.created_at.isoformat()
#             }
#             for msg in messages
#         ]
#     }

# @router.post("/{lecture_id}/summary")
# async def store_summary(
#     lecture_id: int,
#     session: Session = Depends(get_session)
# ):
#     """Generate and store summary in chat history"""
#     from backend.services import summarization_service
    
#     lecture = session.get(Lecture, lecture_id)
#     if not lecture or not lecture.transcript:
#         raise HTTPException(status_code=400, detail="Lecture must be transcribed first")
    
#     # Generate summaries
#     abstract, detailed = summarization_service.summarize_transcript(lecture.transcript)
    
#     # Update lecture
#     lecture.abstract = abstract
#     lecture.detailed_summary = detailed
    
#     # Store user request
#     user_msg = ChatMessage(
#         lecture_id=lecture_id,
#         role="user",
#         content="Generate summary"
#     )
#     session.add(user_msg)
    
#     # Store summary as chat message
#     summary_content = json.dumps({
#         "abstract": abstract,
#         "detailed": detailed
#     })
    
#     summary_msg = ChatMessage(
#         lecture_id=lecture_id,
#         role="summary",
#         content=summary_content
#     )
#     session.add(summary_msg)
#     session.commit()
    
#     return {
#         "role": "summary",
#         "content": {
#             "abstract": abstract,
#             "detailed": detailed
#         }
#     }


from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from pydantic import BaseModel
from backend.models import Lecture, ChatMessage, User, get_session
from backend.services import embedding_service
from backend.utils.auth import get_current_user
import json

router = APIRouter(prefix="/api/chat", tags=["Chat"])

class MessageRequest(BaseModel):
    content: str

@router.post("/{lecture_id}/message")
async def send_message(
    lecture_id: int,
    request: MessageRequest,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Send a message and get response (requires authentication)"""
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    # Check ownership
    if lecture.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if not lecture.transcript:
        raise HTTPException(status_code=400, detail="Lecture must be transcribed first")
    
    # Store user message
    user_msg = ChatMessage(
        lecture_id=lecture_id,
        role="user",
        content=request.content
    )
    session.add(user_msg)
    
    # Get answer
    try:
        answer = embedding_service.query(lecture_id, request.content)
        
        assistant_msg = ChatMessage(
            lecture_id=lecture_id,
            role="assistant",
            content=answer
        )
        session.add(assistant_msg)
        session.commit()
        
        return {
            "role": "assistant",
            "content": answer
        }
    except Exception as e:
        error_msg = ChatMessage(
            lecture_id=lecture_id,
            role="error",
            content=str(e)
        )
        session.add(error_msg)
        session.commit()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{lecture_id}/history")
async def get_chat_history(
    lecture_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get complete chat history for a lecture (requires authentication)"""
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    # Check ownership
    if lecture.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    statement = select(ChatMessage).where(
        ChatMessage.lecture_id == lecture_id
    ).order_by(ChatMessage.created_at)
    
    messages = session.exec(statement).all()
    
    return {
        "lecture_id": lecture_id,
        "messages": [
            {
                "id": msg.id,
                "role": msg.role,
                "content": msg.content if msg.role != "summary" else json.loads(msg.content),
                "created_at": msg.created_at.isoformat()
            }
            for msg in messages
        ]
    }

@router.post("/{lecture_id}/summary")
async def store_summary(
    lecture_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Generate and store summary in chat history (requires authentication)"""
    from backend.services import summarization_service
    
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    # Check ownership
    if lecture.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")
    
    if not lecture.transcript:
        raise HTTPException(status_code=400, detail="Lecture must be transcribed first")
    
    # Generate summaries
    abstract, detailed = summarization_service.summarize_transcript(lecture.transcript)
    
    # Update lecture
    lecture.abstract = abstract
    lecture.detailed_summary = detailed
    
    # Store user request
    user_msg = ChatMessage(
        lecture_id=lecture_id,
        role="user",
        content="Generate summary"
    )
    session.add(user_msg)
    
    # Store summary as chat message
    summary_content = json.dumps({
        "abstract": abstract,
        "detailed": detailed
    })
    
    summary_msg = ChatMessage(
        lecture_id=lecture_id,
        role="summary",
        content=summary_content
    )
    session.add(summary_msg)
    session.commit()
    
    return {
        "role": "summary",
        "content": {
            "abstract": abstract,
            "detailed": detailed
        }
    }