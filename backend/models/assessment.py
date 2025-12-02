"""
Assessment Model - Store assessment sessions and results
"""
from sqlalchemy import Column, Integer, String, JSON, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base


class Assessment(Base):
    __tablename__ = 'assessments'
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    
    # Assessment Data
    questions = Column(JSON, nullable=False)  # Array of question objects
    answers = Column(JSON, nullable=False)  # Array of answer objects
    
    # AI Analysis
    cognitive_summary = Column(JSON, nullable=True)  # AI-generated cognitive profile
    thinking_style = Column(String(100), nullable=True)
    hidden_talents = Column(JSON, nullable=True)
    key_motivations = Column(JSON, nullable=True)
    cognitive_strengths = Column(JSON, nullable=True)
    
    # Session Metadata
    completed = Column(String(20), default='partial')  # partial, completed
    total_sets = Column(Integer, default=5)
    completed_sets = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="assessments")
    recommendations = relationship("CareerRecommendation", back_populates="assessment")
    
    def __repr__(self):
        return f"<Assessment id={self.id} user_id={self.user_id} status={self.completed}>"
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'questions': self.questions,
            'answers': self.answers,
            'cognitive_summary': self.cognitive_summary,
            'thinking_style': self.thinking_style,
            'hidden_talents': self.hidden_talents,
            'key_motivations': self.key_motivations,
            'cognitive_strengths': self.cognitive_strengths,
            'completed': self.completed,
            'total_sets': self.total_sets,
            'completed_sets': self.completed_sets,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'completed_at': self.completed_at.isoformat() if self.completed_at else None
        }

