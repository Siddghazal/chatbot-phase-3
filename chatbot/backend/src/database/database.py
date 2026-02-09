from sqlmodel import create_engine, Session
from sqlalchemy.pool import QueuePool
from ..config.settings import settings
import os


# Database URL for Neon PostgreSQL
DATABASE_URL = settings.DATABASE_URL

# Create engine with connection pooling for production use
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Set to False in production
    poolclass=QueuePool,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True,
    pool_recycle=300,
)


def get_session():
    """Get database session"""
    with Session(engine) as session:
        yield session