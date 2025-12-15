
# from pydantic_settings import BaseSettings
# from pathlib import Path
# import os

# class Settings(BaseSettings):
#     # Paths
#     BASE_DIR: Path = Path(__file__).parent.parent
#     UPLOAD_DIR: Path = BASE_DIR / "uploads"
#     TRANSCRIPT_DIR: Path = BASE_DIR / "transcripts"
    
#     # Database - PostgreSQL
#     POSTGRES_USER: str = "postgres"
#     POSTGRES_PASSWORD: str = "yourpass"  # Change this!
#     POSTGRES_HOST: str = "localhost"
#     POSTGRES_PORT: str = "5432"
#     POSTGRES_DB: str = "lecture_intelligence"
    
#     # Construct DATABASE_URL
#     @property
#     def DATABASE_URL(self) -> str:
#         return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
    
#     # Models
#     WHISPER_MODEL: str = "small"
#     LLM_MODEL: str = "llama3.2:latest"
#     EMBED_MODEL: str = "nomic-embed-text"
    
#     # JWT Secret (generate with: python -c "import secrets; print(secrets.token_hex(32))")
#     JWT_SECRET_KEY: str = "yourkey"
#     JWT_ALGORITHM: str = "HS256"
#     ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    
#     # API Settings
#     HOST: str = "0.0.0.0"
#     PORT: int = 8000
    
#     class Config:
#         env_file = ".env"

# # Create directories
# settings = Settings()
# settings.UPLOAD_DIR.mkdir(exist_ok=True)
# settings.TRANSCRIPT_DIR.mkdir(exist_ok=True)

from pydantic_settings import BaseSettings
from pathlib import Path

class Settings(BaseSettings):
    # -------------------------
    # Paths
    # -------------------------
    BASE_DIR: Path = Path(__file__).parent.parent
    UPLOAD_DIR: Path = BASE_DIR / "uploads"
    TRANSCRIPT_DIR: Path = BASE_DIR / "transcripts"

    # -------------------------
    # Database 
    # -------------------------
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql://{self.POSTGRES_USER}:"
            f"{self.POSTGRES_PASSWORD}@"
            f"{self.POSTGRES_HOST}:"
            f"{self.POSTGRES_PORT}/"
            f"{self.POSTGRES_DB}"
        )

    # -------------------------
    # AI Models 
    # -------------------------
    WHISPER_MODEL: str = "small"
    LLM_MODEL: str = "llama3.2:latest"
    EMBED_MODEL: str = "nomic-embed-text"

    # -------------------------
    # JWT (SECRET MUST COME FROM ENV)
    # -------------------------
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours

    # -------------------------
    # API
    # -------------------------
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()

# Create directories safely
settings.UPLOAD_DIR.mkdir(exist_ok=True)
settings.TRANSCRIPT_DIR.mkdir(exist_ok=True)
