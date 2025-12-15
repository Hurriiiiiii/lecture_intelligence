# from backend.routes.upload import router as upload_router
# from backend.routes.transcribe import router as transcribe_router
# from backend.routes.summarize import router as summarize_router
# from backend.routes.qa import router as qa_router
# from backend.routes.export import router as export_router
# from backend.routes.lectures import router as lectures_router

# __all__ = ["upload_router", "transcribe_router", "summarize_router", "qa_router", "export_router", "lectures_router"]

from backend.routes.upload import router as upload_router
from backend.routes.transcribe import router as transcribe_router
from backend.routes.summarize import router as summarize_router
from backend.routes.qa import router as qa_router
from backend.routes.export import router as export_router
from backend.routes.lectures import router as lectures_router
from backend.routes.chat import router as chat_router

__all__ = ["upload_router", "transcribe_router", "summarize_router", "qa_router", "export_router", "lectures_router", "chat_router"]