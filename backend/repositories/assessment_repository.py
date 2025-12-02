"""
Assessment Repository - Database access for assessments and recommendations
"""
from sqlalchemy.orm import Session
from models.assessment import Assessment
from models.recommendation import CareerRecommendation
from models.profile import StudentProfile
from typing import List, Optional, Dict
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class AssessmentRepository:
    """Repository for Assessment database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_assessment(self, user_id: int, questions: List, answers: List) -> Optional[Assessment]:
        """Create new assessment"""
        try:
            assessment = Assessment(
                user_id=user_id,
                questions=questions,
                answers=answers,
                completed='partial',
                completed_sets=0
            )
            self.db.add(assessment)
            self.db.commit()
            self.db.refresh(assessment)
            return assessment
        except Exception as e:
            logger.error(f"Error creating assessment: {e}")
            self.db.rollback()
            return None
    
    def update_assessment(self, assessment_id: int, **kwargs) -> bool:
        """Update assessment fields"""
        try:
            assessment = self.db.query(Assessment).filter(Assessment.id == assessment_id).first()
            if not assessment:
                return False
            
            for key, value in kwargs.items():
                if hasattr(assessment, key):
                    setattr(assessment, key, value)
            
            self.db.commit()
            return True
        except Exception as e:
            logger.error(f"Error updating assessment: {e}")
            self.db.rollback()
            return False
    
    def get_assessment_by_id(self, assessment_id: int) -> Optional[Assessment]:
        """Get assessment by ID"""
        try:
            return self.db.query(Assessment).filter(Assessment.id == assessment_id).first()
        except Exception as e:
            logger.error(f"Error fetching assessment: {e}")
            return None
    
    def get_user_assessments(self, user_id: int) -> List[Assessment]:
        """Get all assessments for a user"""
        try:
            return self.db.query(Assessment).filter(
                Assessment.user_id == user_id
            ).order_by(Assessment.created_at.desc()).all()
        except Exception as e:
            logger.error(f"Error fetching user assessments: {e}")
            return []


class RecommendationRepository:
    """Repository for Career Recommendation database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_recommendations(self, assessment_id: int, recommendations: List[Dict]) -> bool:
        """Create multiple recommendations"""
        try:
            for rank, rec_data in enumerate(recommendations, 1):
                recommendation = CareerRecommendation(
                    assessment_id=assessment_id,
                    career_title=rec_data.get('title'),
                    stream_required=rec_data.get('streamRequired'),
                    match_score=rec_data.get('matchScore', 0),
                    rank=rank,
                    rationale=rec_data.get('rationale'),
                    skill_gaps=rec_data.get('skillGaps', []),
                    reality_check=rec_data.get('realityCheck'),
                    ml_score=rec_data.get('mlScore'),
                    gemini_score=rec_data.get('geminiScore'),
                    emotion_score=rec_data.get('emotionScore'),
                    future_outlook=rec_data.get('futureOutlook'),
                    education_path=rec_data.get('educationPath'),
                    salary_range=rec_data.get('salaryRange')
                )
                self.db.add(recommendation)
            
            self.db.commit()
            return True
        except Exception as e:
            logger.error(f"Error creating recommendations: {e}")
            self.db.rollback()
            return False
    
    def get_recommendations_by_assessment(self, assessment_id: int) -> List[Dict]:
        """Get all recommendations for an assessment"""
        try:
            recommendations = self.db.query(CareerRecommendation).filter(
                CareerRecommendation.assessment_id == assessment_id
            ).order_by(CareerRecommendation.rank).all()
            return [rec.to_dict() for rec in recommendations]
        except Exception as e:
            logger.error(f"Error fetching recommendations: {e}")
            return []


class ProfileRepository:
    """Repository for Student Profile database operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_or_update_profile(self, user_id: int, profile_data: Dict) -> bool:
        """Create or update student profile"""
        try:
            profile = self.db.query(StudentProfile).filter(
                StudentProfile.user_id == user_id
            ).first()
            
            if profile:
                # Update existing
                for key, value in profile_data.items():
                    if hasattr(profile, key):
                        setattr(profile, key, value)
            else:
                # Create new
                profile = StudentProfile(user_id=user_id, **profile_data)
                self.db.add(profile)
            
            self.db.commit()
            return True
        except Exception as e:
            logger.error(f"Error creating/updating profile: {e}")
            self.db.rollback()
            return False
    
    def get_profile_by_user_id(self, user_id: int) -> Optional[Dict]:
        """Get student profile"""
        try:
            profile = self.db.query(StudentProfile).filter(
                StudentProfile.user_id == user_id
            ).first()
            return profile.to_dict() if profile else None
        except Exception as e:
            logger.error(f"Error fetching profile: {e}")
            return None

