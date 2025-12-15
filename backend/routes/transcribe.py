# # from fastapi import APIRouter, Depends, HTTPException
# # from sqlmodel import Session
# # from pydantic import BaseModel
# # from backend.models import Lecture, get_session
# # from backend.services import transcription_service, youtube_service, embedding_service

# # router = APIRouter(prefix="/api/transcribe", tags=["Transcription"])

# # class YouTubeRequest(BaseModel):
# #     url: str

# # @router.post("/youtube")
# # async def transcribe_youtube(
# #     request: YouTubeRequest,
# #     session: Session = Depends(get_session)
# # ):
# #     """Transcribe YouTube video"""
# #     try:
# #         transcript = youtube_service.get_transcript(request.url)
        
# #         # Create lecture record
# #         lecture = Lecture(
# #             title=f"YouTube: {request.url[:50]}",
# #             source_type="youtube",
# #             source_value=request.url,
# #             transcript=transcript
# #         )
# #         session.add(lecture)
# #         session.commit()
# #         session.refresh(lecture)
        
# #         # Create embeddings
# #         embedding_service.create_vectorstore(lecture.id, transcript)
        
# #         return {
# #             "message": "YouTube transcript fetched",
# #             "lecture_id": lecture.id,
# #             "transcript_length": len(transcript)
# #         }
# #     except Exception as e:
# #         raise HTTPException(status_code=400, detail=str(e))

# # @router.post("/{lecture_id}")
# # async def transcribe_lecture(
# #     lecture_id: int,
# #     session: Session = Depends(get_session)
# # ):
# #     """Transcribe uploaded file"""
# #     lecture = session.get(Lecture, lecture_id)
# #     if not lecture:
# #         raise HTTPException(status_code=404, detail="Lecture not found")
    
# #     if lecture.source_type != "upload":
# #         raise HTTPException(status_code=400, detail="Only uploaded files can be transcribed")
    
# #     # Transcribe
# #     transcript = transcription_service.transcribe_file(lecture.source_value)
    
# #     # Update lecture
# #     lecture.transcript = transcript
# #     session.add(lecture)
# #     session.commit()
    
# #     # Create embeddings
# #     embedding_service.create_vectorstore(lecture.id, transcript)
    
# #     return {
# #         "message": "Transcription complete",
# #         "lecture_id": lecture.id,
# #         "transcript_length": len(transcript)
# #     }

# # @router.get("/{lecture_id}/view")
# # async def view_transcript(
# #     lecture_id: int,
# #     session: Session = Depends(get_session)
# # ):
# #     """Get full transcript for viewing"""
# #     lecture = session.get(Lecture, lecture_id)
# #     if not lecture:
# #         raise HTTPException(status_code=404, detail="Lecture not found")
    
# #     if not lecture.transcript:
# #         raise HTTPException(status_code=400, detail="Lecture not transcribed yet")
    
# #     return {
# #         "lecture_id": lecture_id,
# #         "title": lecture.title,
# #         "transcript": lecture.transcript,
# #         "length": len(lecture.transcript)
# #     }


# from fastapi import APIRouter, Depends, HTTPException
# from sqlmodel import Session
# from pydantic import BaseModel
# from backend.models import Lecture, get_session
# from backend.services import transcription_service, youtube_service, embedding_service
# from backend.services.title_generator import title_generator_service

# router = APIRouter(prefix="/api/transcribe", tags=["Transcription"])

# class YouTubeRequest(BaseModel):
#     url: str

# @router.post("/youtube")
# async def transcribe_youtube(
#     request: YouTubeRequest,
#     session: Session = Depends(get_session)
# ):
#     """Transcribe YouTube video"""
#     try:
#         print("📺 Fetching YouTube transcript...")
#         transcript = youtube_service.get_transcript(request.url)
        
#         # Generate smart title from content
#         print("🎯 Generating title from content...")
#         title = title_generator_service.generate_title(transcript)
        
#         # Create lecture record
#         lecture = Lecture(
#             title=title,
#             source_type="youtube",
#             source_value=request.url,
#             transcript=transcript
#         )
#         session.add(lecture)
#         session.commit()
#         session.refresh(lecture)
        
#         # Create embeddings
#         print("🔮 Creating embeddings...")
#         embedding_service.create_vectorstore(lecture.id, transcript)
        
#         return {
#             "message": "YouTube transcript fetched",
#             "lecture_id": lecture.id,
#             "title": title,
#             "transcript_length": len(transcript)
#         }
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @router.post("/{lecture_id}")
# async def transcribe_lecture(
#     lecture_id: int,
#     session: Session = Depends(get_session)
# ):
#     """Transcribe uploaded file and generate title"""
#     lecture = session.get(Lecture, lecture_id)
#     if not lecture:
#         raise HTTPException(status_code=404, detail="Lecture not found")
    
#     if lecture.source_type != "upload":
#         raise HTTPException(status_code=400, detail="Only uploaded files can be transcribed")
    
#     # Transcribe
#     print("🎙️ Transcribing audio...")
#     transcript = transcription_service.transcribe_file(lecture.source_value)
    
#     # Generate smart title from content
#     print("🎯 Generating title from content...")
#     title = title_generator_service.generate_title(transcript)
    
#     # Update lecture
#     lecture.transcript = transcript
#     lecture.title = title
#     session.add(lecture)
#     session.commit()
    
#     # Create embeddings
#     print("🔮 Creating embeddings...")
#     embedding_service.create_vectorstore(lecture.id, transcript)
    
#     return {
#         "message": "Transcription complete",
#         "lecture_id": lecture.id,
#         "title": title,
#         "transcript_length": len(transcript)
#     }

# @router.get("/{lecture_id}/view")
# async def view_transcript(
#     lecture_id: int,
#     session: Session = Depends(get_session)
# ):
#     """Get full transcript for viewing"""
#     lecture = session.get(Lecture, lecture_id)
#     if not lecture:
#         raise HTTPException(status_code=404, detail="Lecture not found")
    
#     if not lecture.transcript:
#         raise HTTPException(status_code=400, detail="Lecture not transcribed yet")
    
#     return {
#         "lecture_id": lecture_id,
#         "title": lecture.title,
#         "transcript": lecture.transcript,
#         "length": len(lecture.transcript)
#     }

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from pydantic import BaseModel
from backend.models import Lecture, User, get_session
from backend.services import transcription_service, youtube_service, embedding_service
from backend.services.title_generator import title_generator_service
from backend.utils.auth import get_current_user

router = APIRouter(prefix="/api/transcribe", tags=["Transcription"])

class YouTubeRequest(BaseModel):
    url: str

@router.post("/youtube")
async def transcribe_youtube(
    request: YouTubeRequest,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Transcribe YouTube video (requires authentication)"""
    try:
        print(f"📺 Fetching YouTube transcript for user {current_user.username}...")
        transcript = youtube_service.get_transcript(request.url)
        
        print("🎯 Generating title from content...")
        title = title_generator_service.generate_title(transcript)
        
        # Create lecture record for this user
        lecture = Lecture(
            title=title,
            source_type="youtube",
            source_value=request.url,
            transcript=transcript,
            user_id=current_user.id
        )
        session.add(lecture)
        session.commit()
        session.refresh(lecture)
        
        print(f"✅ Lecture created with ID: {lecture.id}")
        
        print("🔮 Creating embeddings...")
        embedding_service.create_vectorstore(lecture.id, transcript)
        
        return {
            "message": "YouTube transcript fetched",
            "lecture_id": lecture.id,
            "title": title,
            "transcript_length": len(transcript)
        }
    except Exception as e:
        print(f"❌ YouTube error: {e}")
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{lecture_id}")
async def transcribe_lecture(
    lecture_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Transcribe uploaded file and generate title (requires authentication)"""
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    # Check ownership
    if lecture.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this lecture")
    
    if lecture.source_type != "upload":
        raise HTTPException(status_code=400, detail="Only uploaded files can be transcribed")
    
    try:
        print(f"🎙️ Transcribing audio for lecture {lecture_id}...")
        transcript = transcription_service.transcribe_file(lecture.source_value)
        
        print("🎯 Generating title from content...")
        title = title_generator_service.generate_title(transcript)
        
        lecture.transcript = transcript
        lecture.title = title
        session.add(lecture)
        session.commit()
        
        print(f"✅ Transcription complete with title: {title}")
        
        print("🔮 Creating embeddings...")
        embedding_service.create_vectorstore(lecture.id, transcript)
        
        return {
            "message": "Transcription complete",
            "lecture_id": lecture.id,
            "title": title,
            "transcript_length": len(transcript)
        }
    except Exception as e:
        print(f"❌ Transcription error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{lecture_id}/view")
async def view_transcript(
    lecture_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get full transcript for viewing (requires authentication)"""
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    # Check ownership
    if lecture.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this lecture")
    
    if not lecture.transcript:
        raise HTTPException(status_code=400, detail="Lecture not transcribed yet")
    
    return {
        "lecture_id": lecture_id,
        "title": lecture.title,
        "transcript": lecture.transcript,
        "length": len(lecture.transcript)
    }