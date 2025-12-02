"""
Exam Repository - Database access layer for exams, scholarships, and resources
"""
from sqlalchemy.orm import Session
from models.exam import Exam
from models.scholarship import Scholarship
from models.resource import StudyResource
from typing import List, Optional, Dict
import logging

logger = logging.getLogger(__name__)


class ExamRepository:
    """Repository for Exam database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_exams(self) -> List[Dict]:
        """Get all exams"""
        try:
            exams = self.db.query(Exam).all()
            return [exam.to_dict() for exam in exams]
        except Exception as e:
            logger.error(f"Error fetching exams: {e}")
            return []
    
    def get_exam_by_id(self, exam_id: str) -> Optional[Dict]:
        """Get single exam by ID"""
        try:
            exam = self.db.query(Exam).filter(Exam.exam_id == exam_id).first()
            return exam.to_dict() if exam else None
        except Exception as e:
            logger.error(f"Error fetching exam {exam_id}: {e}")
            return None
    
    def get_exams_by_category(self, category: str) -> List[Dict]:
        """Get exams by category"""
        try:
            exams = self.db.query(Exam).filter(Exam.category == category).all()
            return [exam.to_dict() for exam in exams]
        except Exception as e:
            logger.error(f"Error fetching exams for category {category}: {e}")
            return []
    
    def get_exams_by_career(self, career_title: str) -> List[Dict]:
        """Get relevant exams for a career"""
        # Simple keyword matching - can be enhanced with better logic
        keywords = career_title.lower().split()
        try:
            exams = self.db.query(Exam).all()
            relevant_exams = []
            
            for exam in exams:
                exam_text = f"{exam.name} {exam.category} {exam.description or ''}".lower()
                if any(keyword in exam_text for keyword in keywords):
                    relevant_exams.append(exam.to_dict())
            
            return relevant_exams[:5]  # Return top 5
        except Exception as e:
            logger.error(f"Error fetching exams for career {career_title}: {e}")
            return []


class ScholarshipRepository:
    """Repository for Scholarship database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_scholarships(self) -> List[Dict]:
        """Get all scholarships"""
        try:
            scholarships = self.db.query(Scholarship).all()
            return [s.to_dict() for s in scholarships]
        except Exception as e:
            logger.error(f"Error fetching scholarships: {e}")
            return []
    
    def get_scholarship_by_id(self, scholarship_id: str) -> Optional[Dict]:
        """Get single scholarship by ID"""
        try:
            scholarship = self.db.query(Scholarship).filter(
                Scholarship.scholarship_id == scholarship_id
            ).first()
            return scholarship.to_dict() if scholarship else None
        except Exception as e:
            logger.error(f"Error fetching scholarship {scholarship_id}: {e}")
            return None
    
    def find_scholarships_for_profile(self, profile: Dict) -> List[Dict]:
        """Find scholarships matching user profile"""
        try:
            scholarships = self.db.query(Scholarship).all()
            # TODO: Add intelligent filtering based on profile
            # For now, return all scholarships
            return [s.to_dict() for s in scholarships]
        except Exception as e:
            logger.error(f"Error finding scholarships: {e}")
            return []


class ResourceRepository:
    """Repository for Study Resource database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_all_resources(self) -> List[Dict]:
        """Get all resources"""
        try:
            resources = self.db.query(StudyResource).all()
            return [r.to_dict() for r in resources]
        except Exception as e:
            logger.error(f"Error fetching resources: {e}")
            return []
    
    def get_resources_by_exam(self, exam_id: str) -> List[Dict]:
        """Get resources for specific exam"""
        try:
            resources = self.db.query(StudyResource).filter(
                StudyResource.exam_id == exam_id
            ).all()
            return [r.to_dict() for r in resources]
        except Exception as e:
            logger.error(f"Error fetching resources for {exam_id}: {e}")
            return []
    
    def get_resources_by_category(self, category: str) -> List[Dict]:
        """Get resources by category (YouTube, Books, etc.)"""
        try:
            resources = self.db.query(StudyResource).filter(
                StudyResource.category == category
            ).all()
            return [r.to_dict() for r in resources]
        except Exception as e:
            logger.error(f"Error fetching resources for category {category}: {e}")
            return []

