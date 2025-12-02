"""
Initialize Database - Create all tables and seed initial data
Run this once to set up the database schema
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.database import init_db, test_connection, engine
from sqlalchemy import text
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """Initialize database"""
    print("\n" + "="*60)
    print("CareerAstra Database Initialization")
    print("="*60 + "\n")
    
    # Step 1: Test connection
    print("Step 1: Testing database connection...")
    if not test_connection():
        print("❌ Failed to connect to database. Check your DATABASE_URL")
        return False
    print("✅ Database connection successful\n")
    
    # Step 2: Create tables
    print("Step 2: Creating database tables...")
    if not init_db():
        print("❌ Failed to create tables")
        return False
    print("✅ All tables created successfully\n")
    
    # Step 3: Verify tables
    print("Step 3: Verifying created tables...")
    try:
        with engine.connect() as conn:
            result = conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
                ORDER BY table_name
            """))
            tables = [row[0] for row in result]
            
            print(f"✅ Found {len(tables)} tables:")
            for table in tables:
                print(f"   - {table}")
    except Exception as e:
        logger.error(f"Error verifying tables: {e}")
        return False
    
    print("\n" + "="*60)
    print("✅ Database initialization complete!")
    print("="*60)
    print("\nNext step: Run 'python scripts/migrate_json_to_db.py' to import data\n")
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

