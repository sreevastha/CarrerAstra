"""
Student Profile Model - Store student information
"""
from sqlalchemy import Column, Integer, String, Float, JSON, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base


class StudentProfile(Base):
    __tablename__ = 'student_profiles'
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), unique=True, nullable=False)
    
    # Academic Information
    grade = Column(String(10), nullable=False)
    stream = Column(String(50), nullable=False)  # Science, Commerce, Arts
    district = Column(String(100), nullable=True)
    marks_percentage = Column(Float, nullable=True)
    
    # Subject and Interests
    favorite_subjects = Column(JSON, nullable=True)  # Array of subjects
    hobbies = Column(JSON, nullable=True)  # Array of hobbies
    extracurricular = Column(JSON, nullable=True)
    
    # Personality & Aspirations
    passion_text = Column(String(1000), nullable=True)
    personality_traits = Column(JSON, nullable=True)
    skills = Column(JSON, nullable=True)
    learning_style = Column(String(50), nullable=True)  # Visual, Auditory, Kinesthetic
    
    # Financial & Location
    family_income = Column(Integer, nullable=True)
    location_type = Column(String(20), nullable=True)  # Urban, Rural
    willing_to_relocate = Column(String(20), nullable=True)
    
    # Career Awareness
    career_awareness = Column(Integer, nullable=True)  # 1-5 scale
    financial_constraint = Column(String(20), nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="profile")
    
    def __repr__(self):
        return f"<StudentProfile user_id={self.user_id} grade={self.grade} stream={self.stream}>"
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'grade': self.grade,
            'stream': self.stream,
            'district': self.district,
            'marks_percentage': self.marks_percentage,
            'favorite_subjects': self.favorite_subjects,
            'hobbies': self.hobbies,
            'extracurricular': self.extracurricular,
            'passion_text': self.passion_text,
            'personality_traits': self.personality_traits,
            'skills': self.skills,
            'learning_style': self.learning_style,
            'family_income': self.family_income,
            'location_type': self.location_type,
            'willing_to_relocate': self.willing_to_relocate,
            'career_awareness': self.career_awareness,
            'financial_constraint': self.financial_constraint,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

