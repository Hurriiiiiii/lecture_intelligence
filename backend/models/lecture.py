# # # from sqlmodel import SQLModel, Field
# # # from datetime import datetime
# # # from typing import Optional

# # # class Lecture(SQLModel, table=True):
# # #     """Main lecture model"""
# # #     id: Optional[int] = Field(default=None, primary_key=True)
# # #     title: str
# # #     source_type: str  # "upload" or "youtube"
# # #     source_value: str  # filename or URL
# # #     transcript: Optional[str] = None
# # #     abstract: Optional[str] = None
# # #     detailed_summary: Optional[str] = None
# # #     created_at: datetime = Field(default_factory=datetime.utcnow)
# # #     updated_at: datetime = Field(default_factory=datetime.utcnow)

# # # class QAHistory(SQLModel, table=True):
# # #     """Q&A conversation history"""
# # #     id: Optional[int] = Field(default=None, primary_key=True)
# # #     lecture_id: int = Field(foreign_key="lecture.id")
# # #     question: str
# # #     answer: str
# # #     created_at: datetime = Field(default_factory=datetime.utcnow)

# # from sqlmodel import SQLModel, Field, Relationship
# # from datetime import datetime
# # from typing import Optional, List

# # class Lecture(SQLModel, table=True):
# #     """Main lecture model"""
# #     id: Optional[int] = Field(default=None, primary_key=True)
# #     title: str
# #     source_type: str  # "upload" or "youtube"
# #     source_value: str  # filename or URL
# #     transcript: Optional[str] = None
# #     abstract: Optional[str] = None
# #     detailed_summary: Optional[str] = None
# #     created_at: datetime = Field(default_factory=datetime.utcnow)
# #     updated_at: datetime = Field(default_factory=datetime.utcnow)
    
# #     # Relationship to chat messages
# #     messages: List["ChatMessage"] = Relationship(back_populates="lecture")

# # class ChatMessage(SQLModel, table=True):
# #     """Store all chat messages for conversation history"""
# #     id: Optional[int] = Field(default=None, primary_key=True)
# #     lecture_id: int = Field(foreign_key="lecture.id")
# #     role: str  # "user", "assistant", "summary", "error"
# #     content: str  # For summary type, this will be JSON string
# #     created_at: datetime = Field(default_factory=datetime.utcnow)
    
# #     # Relationship
# #     lecture: Optional[Lecture] = Relationship(back_populates="messages")

# # class QAHistory(SQLModel, table=True):
# #     """Deprecated - keeping for backward compatibility"""
# #     id: Optional[int] = Field(default=None, primary_key=True)
# #     lecture_id: int = Field(foreign_key="lecture.id")
# #     question: str
# #     answer: str
# #     created_at: datetime = Field(default_factory=datetime.utcnow)

# from sqlmodel import SQLModel, Field, Relationship
# from datetime import datetime
# from typing import Optional, List

# class Lecture(SQLModel, table=True):
#     """Main lecture model"""
#     id: Optional[int] = Field(default=None, primary_key=True)
#     title: str
#     source_type: str  # "upload" or "youtube"
#     source_value: str  # filename or URL
#     transcript: Optional[str] = None
#     abstract: Optional[str] = None
#     detailed_summary: Optional[str] = None
#     created_at: datetime = Field(default_factory=datetime.utcnow)
#     updated_at: datetime = Field(default_factory=datetime.utcnow)
    
#     # Relationship to chat messages
#     messages: List["ChatMessage"] = Relationship(back_populates="lecture")

# class ChatMessage(SQLModel, table=True):
#     """Store all chat messages for conversation history"""
#     id: Optional[int] = Field(default=None, primary_key=True)
#     lecture_id: int = Field(foreign_key="lecture.id")
#     role: str  # "user", "assistant", "summary", "error"
#     content: str  # For summary type, this will be JSON string
#     created_at: datetime = Field(default_factory=datetime.utcnow)
    
#     # Relationship
#     lecture: Optional[Lecture] = Relationship(back_populates="messages")

# class QAHistory(SQLModel, table=True):
#     """Deprecated - keeping for backward compatibility"""
#     id: Optional[int] = Field(default=None, primary_key=True)
#     lecture_id: int = Field(foreign_key="lecture.id")
#     question: str
#     answer: str
#     created_at: datetime = Field(default_factory=datetime.utcnow)
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional, List

class User(SQLModel, table=True):
    """User model for authentication"""
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    username: str = Field(unique=True, index=True)
    hashed_password: str
    full_name: Optional[str] = None
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationships
    lectures: List["Lecture"] = Relationship(back_populates="user")

class Lecture(SQLModel, table=True):
    """Main lecture model"""
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    source_type: str  # "upload" or "youtube"
    source_value: str  # filename or URL
    transcript: Optional[str] = None
    abstract: Optional[str] = None
    detailed_summary: Optional[str] = None
    
    # User relationship
    user_id: int = Field(foreign_key="user.id")
    user: Optional[User] = Relationship(back_populates="lectures")
    
    # Tags/categories
    tags: Optional[str] = None  # Comma-separated
    category: Optional[str] = None
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to chat messages
    messages: List["ChatMessage"] = Relationship(back_populates="lecture")

class ChatMessage(SQLModel, table=True):
    """Store all chat messages for conversation history"""
    id: Optional[int] = Field(default=None, primary_key=True)
    lecture_id: int = Field(foreign_key="lecture.id")
    role: str  # "user", "assistant", "summary", "error"
    content: str  # For summary type, this will be JSON string
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship
    lecture: Optional[Lecture] = Relationship(back_populates="messages")

class LectureShare(SQLModel, table=True):
    """Share lectures between users"""
    id: Optional[int] = Field(default=None, primary_key=True)
    lecture_id: int = Field(foreign_key="lecture.id")
    shared_by_user_id: int = Field(foreign_key="user.id")
    shared_with_user_id: int = Field(foreign_key="user.id")
    can_edit: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

class QAHistory(SQLModel, table=True):
    """Deprecated - keeping for backward compatibility"""
    id: Optional[int] = Field(default=None, primary_key=True)
    lecture_id: int = Field(foreign_key="lecture.id")
    question: str
    answer: str
    created_at: datetime = Field(default_factory=datetime.utcnow)