"""
Database Configuration for CareerAstra
Uses Neon DB (Serverless PostgreSQL)
"""
import os
from sqlalchemy import create_engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, scoped_session
from sqlalchemy.pool import NullPool
import logging

logger = logging.getLogger(__name__)

# Neon DB Connection String
# Use postgresql+psycopg for psycopg3
DATABASE_URL = os.getenv(
    'DATABASE_URL',
    'postgresql://neondb_owner:npg_xwEgJGf4kOj2@ep-muddy-glade-a4cnv9u9-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require'
)

# Convert to psycopg3 dialect if needed
if DATABASE_URL and not DATABASE_URL.startswith('postgresql+psycopg'):
    DATABASE_URL = DATABASE_URL.replace('postgresql://', 'postgresql+psycopg://')

# Create SQLAlchemy engine with connection pooling
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Verify connections before using
    pool_size=10,         # Connection pool size
    max_overflow=20,      # Max overflow connections
    pool_recycle=3600,    # Recycle connections after 1 hour
    echo=False            # Set to True for SQL query logging
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create scoped session for thread safety
db_session = scoped_session(SessionLocal)

# Base class for all models
Base = declarative_base()
Base.query = db_session.query_property()


def get_db():
    """
    Dependency function for getting database session
    Use in API routes: db = next(get_db())
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database - create all tables
    Call this once on application startup
    """
    try:
        # Import all models here to ensure they're registered
        from models import user, profile, assessment, recommendation, exam, scholarship, resource, analytics
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        logger.info("✅ Database initialized successfully")
        return True
    except Exception as e:
        logger.error(f"❌ Database initialization failed: {str(e)}")
        return False


def test_connection():
    """
    Test database connection
    """
    try:
        from sqlalchemy import text
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        logger.info("✅ Database connection successful")
        return True
    except Exception as e:
        logger.error(f"❌ Database connection failed: {str(e)}")
        return False


# Event listeners for connection management
@event.listens_for(engine, "connect")
def receive_connect(dbapi_conn, connection_record):
    logger.debug("Database connection established")


@event.listens_for(engine, "close")
def receive_close(dbapi_conn, connection_record):
    logger.debug("Database connection closed")

