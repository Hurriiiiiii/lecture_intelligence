

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.models import create_db_and_tables
from backend.routes import (
    upload_router, 
    transcribe_router, 
    summarize_router, 
    qa_router, 
    export_router, 
    lectures_router, 
    chat_router
)
from backend.routes.auth import router as auth_router
from backend.config import settings

app = FastAPI(
    title="Lecture Intelligence API",
    description="AI-powered lecture transcription, summarization, and Q&A with user authentication",
    version="2.0.0"
)

# CORS - MUST BE BEFORE ROUTES
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods
    allow_headers=["*"],  # Allow all headers
)

@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    print("✅ Database initialized")
    print(f"✅ API running at http://{settings.HOST}:{settings.PORT}")

@app.get("/")
async def root():
    return {"message": "Lecture Intelligence API v2.0", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Lecture Intelligence API is running"}

# Include routers
app.include_router(auth_router)
app.include_router(upload_router)
app.include_router(transcribe_router)
app.include_router(summarize_router)
app.include_router(qa_router)
app.include_router(chat_router)
app.include_router(export_router)
app.include_router(lectures_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True
    )