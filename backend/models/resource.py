"""
Study Resource Model - Store study resources
"""
from sqlalchemy import Column, Integer, String, JSON, DateTime, Text
from datetime import datetime
from config.database import Base


class StudyResource(Base):
    __tablename__ = 'study_resources'
    
    id = Column(Integer, primary_key=True, index=True)
    resource_id = Column(String(100), unique=True, nullable=False, index=True)
    
    # Basic Information
    exam_id = Column(String(100), nullable=True, index=True)  # Can be general or exam-specific
    category = Column(String(100), nullable=False)  # YouTube, Books, Mock Tests, PDFs
    title = Column(String(500), nullable=False)
    
    # Resource Details
    url = Column(String(1000), nullable=True)
    author = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    
    # Additional Info
    subjects = Column(JSON, nullable=True)  # Array of subjects covered
    difficulty_level = Column(String(50), nullable=True)
    is_free = Column(String(20), default='yes')
    price = Column(String(100), nullable=True)
    
    # Ratings (can be populated later)
    rating = Column(Integer, nullable=True)  # 1-5
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<StudyResource {self.title} ({self.category})>"
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.resource_id,
            'examId': self.exam_id,
            'category': self.category,
            'title': self.title,
            'url': self.url,
            'author': self.author,
            'description': self.description,
            'subjects': self.subjects,
            'difficultyLevel': self.difficulty_level,
            'isFree': self.is_free,
            'price': self.price,
            'rating': self.rating
        }

