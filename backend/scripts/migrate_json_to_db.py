"""
Migrate JSON data to PostgreSQL
Imports exams, scholarships, and study resources from JSON files to database
"""
import sys
import os
import json
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.database import SessionLocal
from models.exam import Exam
from models.scholarship import Scholarship
from models.resource import StudyResource
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_json_file(filepath):
    """Load JSON file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        logger.error(f"Error loading {filepath}: {e}")
        return None


def parse_date(date_str):
    """Parse date string to date object"""
    if not date_str:
        return None
    try:
        return datetime.strptime(date_str, '%Y-%m-%d').date()
    except:
        return None


def migrate_exams(db):
    """Migrate exams from JSON to database"""
    print("\n📚 Migrating Exams...")
    
    data = load_json_file('data/entrance_exams.json')
    if not data or 'exams' not in data:
        print("❌ Failed to load exams data")
        return False
    
    exams_data = data['exams']
    success_count = 0
    
    for exam_data in exams_data:
        try:
            # Check if exam already exists
            existing = db.query(Exam).filter(Exam.exam_id == exam_data['id']).first()
            if existing:
                print(f"   ⏭️  Skipping {exam_data['name']} (already exists)")
                continue
            
            # Create exam object
            exam = Exam(
                exam_id=exam_data['id'],
                name=exam_data['name'],
                full_name=exam_data.get('fullName'),
                category=exam_data['category'],
                level=exam_data['level'],
                conducting_body=exam_data.get('conductingBody'),
                official_website=exam_data.get('officialWebsite'),
                description=exam_data.get('description'),
                sarcastic_note=exam_data.get('sarcasticNote'),
                eligibility=exam_data.get('eligibility'),
                pattern=exam_data.get('pattern'),
                registration_start=parse_date(exam_data.get('dates', {}).get('registrationStart')),
                registration_end=parse_date(exam_data.get('dates', {}).get('registrationEnd')),
                exam_date=parse_date(exam_data.get('dates', {}).get('examDate')),
                result_date=parse_date(exam_data.get('dates', {}).get('resultDate')),
                difficulty_level=exam_data.get('difficultyLevel'),
                total_seats=exam_data.get('totalSeats'),
                participating_colleges=exam_data.get('participatingColleges')
            )
            
            db.add(exam)
            success_count += 1
            print(f"   ✅ {exam_data['name']}")
            
        except Exception as e:
            logger.error(f"Error adding exam {exam_data.get('name')}: {e}")
            continue
    
    db.commit()
    print(f"\n✅ Migrated {success_count} exams")
    return True


def migrate_scholarships(db):
    """Migrate scholarships from JSON to database"""
    print("\n💰 Migrating Scholarships...")
    
    data = load_json_file('data/scholarships.json')
    if not data or 'scholarships' not in data:
        print("❌ Failed to load scholarships data")
        return False
    
    scholarships_data = data['scholarships']
    success_count = 0
    
    for scholarship_data in scholarships_data:
        try:
            # Check if scholarship already exists
            existing = db.query(Scholarship).filter(
                Scholarship.scholarship_id == scholarship_data['id']
            ).first()
            if existing:
                print(f"   ⏭️  Skipping {scholarship_data['name']} (already exists)")
                continue
            
            # Create scholarship object
            scholarship = Scholarship(
                scholarship_id=scholarship_data['id'],
                name=scholarship_data['name'],
                full_name=scholarship_data.get('fullName'),
                provider=scholarship_data['provider'],
                category=scholarship_data['category'],
                level=scholarship_data['level'],
                official_website=scholarship_data.get('officialWebsite'),
                description=scholarship_data.get('description'),
                sarcastic_note=scholarship_data.get('sarcasticNote'),
                eligibility=scholarship_data.get('eligibility'),
                benefits=scholarship_data.get('benefits'),
                application_process=scholarship_data.get('applicationProcess'),
                deadline=parse_date(scholarship_data.get('deadline')),
                reality_check=scholarship_data.get('realityCheck')
            )
            
            db.add(scholarship)
            success_count += 1
            print(f"   ✅ {scholarship_data['name']}")
            
        except Exception as e:
            logger.error(f"Error adding scholarship {scholarship_data.get('name')}: {e}")
            continue
    
    db.commit()
    print(f"\n✅ Migrated {success_count} scholarships")
    return True


def migrate_resources(db):
    """Migrate study resources from JSON to database"""
    print("\n📖 Migrating Study Resources...")
    
    data = load_json_file('data/study_resources.json')
    if not data or 'resources' not in data:
        print("❌ Failed to load resources data")
        return False
    
    resources_by_exam = data['resources']
    success_count = 0
    resource_counter = 0
    
    # Iterate through each exam's resources
    for exam_id, exam_resources in resources_by_exam.items():
        if not isinstance(exam_resources, dict):
            continue
            
        # Get exam name
        exam_name = exam_resources.get('examName', exam_id)
        
        # Process each category (youtube, books, mockTests, pdfs)
        for category, items in exam_resources.items():
            if category in ['examId', 'examName'] or not isinstance(items, list):
                continue
            
            # Process each item in the category
            for item in items:
                try:
                    resource_counter += 1
                    resource_id = f"{exam_id}_{category}_{resource_counter}"
                    
                    # Check if resource already exists
                    existing = db.query(StudyResource).filter(
                        StudyResource.resource_id == resource_id
                    ).first()
                    if existing:
                        continue
                    
                    # Extract title based on category
                    title = item.get('channel') or item.get('book') or item.get('platform') or item.get('title', 'Unknown')
                    
                    # Create resource object
                    resource = StudyResource(
                        resource_id=resource_id,
                        exam_id=exam_id,
                        category=category.capitalize(),
                        title=title,
                        url=item.get('url'),
                        author=item.get('author'),
                        description=item.get('note') or item.get('description'),
                        subjects=item.get('subjects'),
                        difficulty_level=item.get('difficulty'),
                        is_free='yes' if item.get('price') == 'Free' or not item.get('price') else 'no',
                        price=item.get('price'),
                        rating=None
                    )
                    
                    db.add(resource)
                    success_count += 1
                    
                except Exception as e:
                    logger.error(f"Error adding resource: {e}")
                    continue
    
    db.commit()
    print(f"\n✅ Migrated {success_count} resources across all exams")
    return True


def main():
    """Main migration function"""
    print("\n" + "="*60)
    print("CareerAstra Data Migration: JSON → PostgreSQL")
    print("="*60)
    
    db = SessionLocal()
    
    try:
        # Migrate all data
        migrate_exams(db)
        migrate_scholarships(db)
        migrate_resources(db)
        
        print("\n" + "="*60)
        print("✅ All data migrated successfully!")
        print("="*60 + "\n")
        
        # Print summary
        exam_count = db.query(Exam).count()
        scholarship_count = db.query(Scholarship).count()
        resource_count = db.query(StudyResource).count()
        
        print(f"Database Summary:")
        print(f"   📚 Exams: {exam_count}")
        print(f"   💰 Scholarships: {scholarship_count}")
        print(f"   📖 Resources: {resource_count}")
        print()
        
        return True
        
    except Exception as e:
        logger.error(f"Migration failed: {e}")
        db.rollback()
        return False
    finally:
        db.close()


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

