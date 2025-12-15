# # from fastapi import APIRouter, UploadFile, File, Depends
# # from sqlmodel import Session
# # from pathlib import Path
# # import shutil
# # from backend.models import Lecture, get_session
# # from backend.config import settings

# # router = APIRouter(prefix="/api/upload", tags=["Upload"])

# # @router.post("/file")
# # async def upload_file(
# #     file: UploadFile = File(...),
# #     session: Session = Depends(get_session)
# # ):
# #     """Upload audio/video file"""
    
# #     # Save file
# #     file_path = settings.UPLOAD_DIR / file.filename
# #     with open(file_path, "wb") as buffer:
# #         shutil.copyfileobj(file.file, buffer)
    
# #     # Create lecture record
# #     lecture = Lecture(
# #         title=Path(file.filename).stem,
# #         source_type="upload",
# #         source_value=str(file_path)
# #     )
# #     session.add(lecture)
# #     session.commit()
# #     session.refresh(lecture)
    
# #     return {
# #         "message": "File uploaded successfully",
# #         "lecture_id": lecture.id,
# #         "filename": file.filename
# #     }

# from fastapi import APIRouter, UploadFile, File, Depends
# from sqlmodel import Session
# from pathlib import Path
# import shutil
# from backend.models import Lecture, get_session
# from backend.config import settings

# router = APIRouter(prefix="/api/upload", tags=["Upload"])

# @router.post("/file")
# async def upload_file(
#     file: UploadFile = File(...),
#     session: Session = Depends(get_session)
# ):
#     """Upload audio/video file"""
    
#     # Save file
#     file_path = settings.UPLOAD_DIR / file.filename
#     with open(file_path, "wb") as buffer:
#         shutil.copyfileobj(file.file, buffer)
    
#     # Create lecture record with temporary title
#     lecture = Lecture(
#         title=f"Processing: {Path(file.filename).stem[:30]}...",  # Temporary title
#         source_type="upload",
#         source_value=str(file_path)
#     )
#     session.add(lecture)
#     session.commit()
#     session.refresh(lecture)
    
#     return {
#         "message": "File uploaded successfully",
#         "lecture_id": lecture.id,
#         "filename": file.filename
#     }

from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlmodel import Session
from pathlib import Path
import shutil
from backend.models import Lecture, User, get_session
from backend.config import settings
from backend.utils.auth import get_current_user

router = APIRouter(prefix="/api/upload", tags=["Upload"])

@router.post("/file")
async def upload_file(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Upload audio/video file (requires authentication)"""
    
    try:
        # Save file with user-specific naming
        file_path = settings.UPLOAD_DIR / f"user_{current_user.id}_{file.filename}"
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        print(f"✅ File saved: {file_path}")
        
        # Create lecture record with temporary title
        lecture = Lecture(
            title=f"Processing: {Path(file.filename).stem[:30]}...",
            source_type="upload",
            source_value=str(file_path),
            user_id=current_user.id
        )
        session.add(lecture)
        session.commit()
        session.refresh(lecture)
        
        print(f"✅ Lecture created with ID: {lecture.id}")
        
        return {
            "message": "File uploaded successfully",
            "lecture_id": lecture.id,
            "filename": file.filename
        }
    except Exception as e:
        print(f"❌ Upload error: {e}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")