"""
Career Recommendation Model - Store career recommendations
"""
from sqlalchemy import Column, Integer, String, JSON, Float, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base


class CareerRecommendation(Base):
    __tablename__ = 'career_recommendations'
    
    id = Column(Integer, primary_key=True, index=True)
    assessment_id = Column(Integer, ForeignKey('assessments.id'), nullable=False)
    
    # Career Information
    career_title = Column(String(255), nullable=False, index=True)
    stream_required = Column(String(50), nullable=True)
    match_score = Column(Integer, nullable=False)  # 0-100
    rank = Column(Integer, nullable=True)  # Rank in recommendation list
    
    # AI Rationale
    rationale = Column(Text, nullable=True)
    skill_gaps = Column(JSON, nullable=True)  # Array of skills to develop
    reality_check = Column(Text, nullable=True)
    
    # Source Breakdown
    ml_score = Column(Float, nullable=True)
    gemini_score = Column(Float, nullable=True)
    emotion_score = Column(Float, nullable=True)
    
    # Career Details
    future_outlook = Column(JSON, nullable=True)
    education_path = Column(JSON, nullable=True)
    salary_range = Column(JSON, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    assessment = relationship("Assessment", back_populates="recommendations")
    feedback = relationship("UserFeedback", back_populates="recommendation")
    
    def __repr__(self):
        return f"<CareerRecommendation {self.career_title} score={self.match_score}>"
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'assessment_id': self.assessment_id,
            'career_title': self.career_title,
            'stream_required': self.stream_required,
            'match_score': self.match_score,
            'rank': self.rank,
            'rationale': self.rationale,
            'skill_gaps': self.skill_gaps,
            'reality_check': self.reality_check,
            'ml_score': self.ml_score,
            'gemini_score': self.gemini_score,
            'emotion_score': self.emotion_score,
            'future_outlook': self.future_outlook,
            'education_path': self.education_path,
            'salary_range': self.salary_range,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

