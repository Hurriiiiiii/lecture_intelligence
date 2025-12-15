# from sqlmodel import SQLModel, create_engine, Session
# from backend.config import settings

# # Create engine
# engine = create_engine(
#     settings.DATABASE_URL,
#     connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {}
# )

# def create_db_and_tables():
#     """Initialize database and create all tables"""
#     SQLModel.metadata.create_all(engine)

# def get_session():
#     """Dependency for getting DB session"""
#     with Session(engine) as session:
#         yield session

from sqlmodel import SQLModel, create_engine, Session
from backend.config import settings

# Create PostgreSQL engine with connection pool
engine = create_engine(
    settings.DATABASE_URL,
    echo=False,  # Set to True for SQL query logging
    pool_pre_ping=True,  # Verify connections before using
    pool_size=10,  # Connection pool size
    max_overflow=20  # Max connections beyond pool_size
)

def create_db_and_tables():
    """Initialize database and create all tables"""
    print("🗄️  Creating database tables...")
    SQLModel.metadata.create_all(engine)
    print("✅ Database tables created")

def get_session():
    """Dependency for getting DB session"""
    with Session(engine) as session:
        yield session