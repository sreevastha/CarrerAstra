"""
Exam Service - Database-backed version
Maps careers to entrance exams and provides exam recommendations
"""
import logging
from typing import Dict, List, Any, Optional
from config.database import get_db
from repositories.exam_repository import ExamRepository, ScholarshipRepository, ResourceRepository

logger = logging.getLogger(__name__)


class ExamService:
    """Exam service using database instead of JSON"""
    
    def __init__(self):
        """Initialize exam service"""
        logger.info("[OK] Exam Service initialized (Database-backed)")
    
    def _get_exam_repo(self):
        """Get exam repository with fresh DB session"""
        db = next(get_db())
        return ExamRepository(db), db
    
    def _get_scholarship_repo(self):
        """Get scholarship repository with fresh DB session"""
        db = next(get_db())
        return ScholarshipRepository(db), db
    
    def _get_resource_repo(self):
        """Get resource repository with fresh DB session"""
        db = next(get_db())
        return ResourceRepository(db), db
    
    def get_all_exams(self) -> List[Dict[str, Any]]:
        """Get all exams from database"""
        try:
            repo, db = self._get_exam_repo()
            exams = repo.get_all_exams()
            db.close()
            return exams
        except Exception as e:
            logger.error(f"Error fetching all exams: {e}")
            return []
    
    def get_exam_by_id(self, exam_id: str) -> Optional[Dict[str, Any]]:
        """Get exam by ID from database"""
        try:
            repo, db = self._get_exam_repo()
            exam = repo.get_exam_by_id(exam_id)
            db.close()
            return exam
        except Exception as e:
            logger.error(f"Error fetching exam {exam_id}: {e}")
            return None
    
    def get_exams_by_category(self, category: str) -> List[Dict[str, Any]]:
        """Get exams by category from database"""
        try:
            repo, db = self._get_exam_repo()
            exams = repo.get_exams_by_category(category)
            db.close()
            return exams
        except Exception as e:
            logger.error(f"Error fetching exams for category {category}: {e}")
            return []
    
    def get_exams_for_career(self, career_title: str) -> List[Dict[str, Any]]:
        """Get relevant entrance exams for a career"""
        try:
            repo, db = self._get_exam_repo()
            exams = repo.get_exams_by_career(career_title)
            db.close()
            return exams
        except Exception as e:
            logger.error(f"Error fetching exams for career {career_title}: {e}")
            return []
    
    def get_all_scholarships(self) -> List[Dict[str, Any]]:
        """Get all scholarships from database"""
        try:
            repo, db = self._get_scholarship_repo()
            scholarships = repo.get_all_scholarships()
            db.close()
            return scholarships
        except Exception as e:
            logger.error(f"Error fetching scholarships: {e}")
            return []
    
    def get_scholarship_by_id(self, scholarship_id: str) -> Optional[Dict[str, Any]]:
        """Get scholarship by ID"""
        try:
            repo, db = self._get_scholarship_repo()
            scholarship = repo.get_scholarship_by_id(scholarship_id)
            db.close()
            return scholarship
        except Exception as e:
            logger.error(f"Error fetching scholarship {scholarship_id}: {e}")
            return None
    
    def find_scholarships(self, profile: Dict) -> List[Dict[str, Any]]:
        """Find scholarships matching user profile"""
        try:
            repo, db = self._get_scholarship_repo()
            scholarships = repo.find_scholarships_for_profile(profile)
            db.close()
            return scholarships
        except Exception as e:
            logger.error(f"Error finding scholarships: {e}")
            return []
    
    def get_all_resources(self) -> List[Dict[str, Any]]:
        """Get all study resources"""
        try:
            repo, db = self._get_resource_repo()
            resources = repo.get_all_resources()
            db.close()
            return resources
        except Exception as e:
            logger.error(f"Error fetching resources: {e}")
            return []
    
    def get_study_resources(self, exam_id: str) -> List[Dict[str, Any]]:
        """Get study resources for a specific exam"""
        try:
            repo, db = self._get_resource_repo()
            resources = repo.get_resources_by_exam(exam_id)
            db.close()
            return resources
        except Exception as e:
            logger.error(f"Error fetching resources for {exam_id}: {e}")
            return []
    
    def get_resources_by_category(self, category: str) -> List[Dict[str, Any]]:
        """Get resources by category"""
        try:
            repo, db = self._get_resource_repo()
            resources = repo.get_resources_by_category(category)
            db.close()
            return resources
        except Exception as e:
            logger.error(f"Error fetching resources for category {category}: {e}")
            return []

