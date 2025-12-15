# from fastapi import APIRouter, Depends, HTTPException
# from fastapi.responses import FileResponse
# from sqlmodel import Session
# from reportlab.lib.pagesizes import letter
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
# from reportlab.lib.units import inch
# from reportlab.lib.enums import TA_LEFT
# from backend.models import Lecture, get_session
# from backend.config import settings
# import os

# router = APIRouter(prefix="/api/export", tags=["Export"])

# @router.get("/pdf/{lecture_id}")
# async def export_pdf(
#     lecture_id: int,
#     session: Session = Depends(get_session)
# ):
#     """Export lecture summary as PDF"""
#     lecture = session.get(Lecture, lecture_id)
#     if not lecture:
#         raise HTTPException(status_code=404, detail="Lecture not found")
    
#     if not lecture.abstract or not lecture.detailed_summary:
#         raise HTTPException(status_code=400, detail="Lecture must be summarized first")
    
#     # Create PDF
#     pdf_path = settings.BASE_DIR / "exports" / f"lecture_{lecture_id}.pdf"
#     pdf_path.parent.mkdir(exist_ok=True)
    
#     doc = SimpleDocTemplate(str(pdf_path), pagesize=letter)
#     styles = getSampleStyleSheet()
    
#     # Custom styles
#     title_style = ParagraphStyle(
#         'CustomTitle',
#         parent=styles['Heading1'],
#         fontSize=24,
#         textColor='#4B8BF4',
#         spaceAfter=30,
#     )
    
#     section_style = ParagraphStyle(
#         'SectionTitle',
#         parent=styles['Heading2'],
#         fontSize=16,
#         textColor='#10B981',
#         spaceAfter=12,
#     )
    
#     body_style = ParagraphStyle(
#         'CustomBody',
#         parent=styles['BodyText'],
#         fontSize=11,
#         leading=16,
#         alignment=TA_LEFT,
#     )
    
#     # Build content
#     elements = []
    
#     # Title
#     elements.append(Paragraph(f"Lecture Summary: {lecture.title}", title_style))
#     elements.append(Spacer(1, 0.3 * inch))
    
#     # Abstract
#     elements.append(Paragraph("📄 Brief Abstract", section_style))
#     elements.append(Paragraph(lecture.abstract, body_style))
#     elements.append(Spacer(1, 0.4 * inch))
    
#     # Detailed Summary
#     elements.append(Paragraph("📘 Detailed Summary", section_style))
#     for para in lecture.detailed_summary.split('\n\n'):
#         if para.strip():
#             elements.append(Paragraph(para.strip(), body_style))
#             elements.append(Spacer(1, 0.15 * inch))
    
#     # Build PDF
#     doc.build(elements)
    
#     return FileResponse(
#         pdf_path,
#         media_type='application/pdf',
#         filename=f"{lecture.title}_summary.pdf"
#     )

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from sqlmodel import Session
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT
from backend.models import Lecture, User, get_session
from backend.utils.auth import get_current_user
from backend.config import settings
import os

router = APIRouter(prefix="/api/export", tags=["Export"])

@router.get("/pdf/{lecture_id}")
async def export_pdf(
    lecture_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Export lecture summary as PDF (requires authentication)"""
    lecture = session.get(Lecture, lecture_id)
    if not lecture:
        raise HTTPException(status_code=404, detail="Lecture not found")
    
    # Check ownership
    if lecture.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to access this lecture")
    
    if not lecture.abstract or not lecture.detailed_summary:
        raise HTTPException(status_code=400, detail="Lecture must be summarized first")
    
    # Create PDF
    pdf_dir = settings.BASE_DIR / "exports"
    pdf_dir.mkdir(exist_ok=True)
    pdf_path = pdf_dir / f"lecture_{lecture_id}_user_{current_user.id}.pdf"
    
    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor='#4B8BF4',
        spaceAfter=30,
    )
    
    section_style = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor='#10B981',
        spaceAfter=12,
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        leading=16,
        alignment=TA_LEFT,
    )
    
    # Build content
    elements = []
    
    # Title
    elements.append(Paragraph(f"Lecture Summary: {lecture.title}", title_style))
    elements.append(Spacer(1, 0.3 * inch))
    
    # Abstract
    elements.append(Paragraph("📄 Brief Abstract", section_style))
    elements.append(Paragraph(lecture.abstract, body_style))
    elements.append(Spacer(1, 0.4 * inch))
    
    # Detailed Summary
    elements.append(Paragraph("📘 Detailed Summary", section_style))
    for para in lecture.detailed_summary.split('\n\n'):
        if para.strip():
            elements.append(Paragraph(para.strip(), body_style))
            elements.append(Spacer(1, 0.15 * inch))
    
    # Build PDF
    doc.build(elements)
    
    return FileResponse(
        pdf_path,
        media_type='application/pdf',
        filename=f"{lecture.title}_summary.pdf"
    )