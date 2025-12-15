import whisper
import torch
from pathlib import Path
from backend.config import settings

class TranscriptionService:
    def __init__(self):
        # Auto-detect device
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {self.device}")
        
        print(f"Loading Whisper model: {settings.WHISPER_MODEL}")
        self.model = whisper.load_model(settings.WHISPER_MODEL, device=self.device)
        print("✅ Whisper model loaded")
    
    def transcribe_file(self, file_path: str) -> str:
        """Transcribe audio/video file"""
        print(f"Transcribing: {file_path}")
        result = self.model.transcribe(file_path)
        transcript = result["text"].strip()
        print(f"✅ Transcription complete: {len(transcript)} characters")
        return transcript

# Singleton instance
transcription_service = TranscriptionService()