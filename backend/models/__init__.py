# # from backend.models.lecture import Lecture, QAHistory
# # from backend.models.database import engine, create_db_and_tables, get_session

# # __all__ = ["Lecture", "QAHistory", "engine", "create_db_and_tables", "get_session"]

# from backend.models.lecture import Lecture, QAHistory, ChatMessage
# from backend.models.database import engine, create_db_and_tables, get_session

# __all__ = ["Lecture", "QAHistory", "ChatMessage", "engine", "create_db_and_tables", "get_session"]

from backend.models.lecture import Lecture, QAHistory, ChatMessage, User, LectureShare
from backend.models.database import engine, create_db_and_tables, get_session

__all__ = [
    "Lecture", 
    "QAHistory", 
    "ChatMessage", 
    "User", 
    "LectureShare",
    "engine", 
    "create_db_and_tables", 
    "get_session"
]