"""
Analytics Models - User feedback and system metrics for IEEE paper
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from config.database import Base


class UserFeedback(Base):
    """Store user feedback on recommendations - critical for IEEE paper metrics"""
    __tablename__ = 'user_feedback'
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    recommendation_id = Column(Integer, ForeignKey('career_recommendations.id'), nullable=False)
    
    # Feedback
    helpful = Column(Boolean, nullable=True)
    rating = Column(Integer, nullable=True)  # 1-5 stars
    comments = Column(Text, nullable=True)
    
    # Did user pursue this career?
    pursuing = Column(Boolean, default=False)
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    user = relationship("User", back_populates="feedback")
    recommendation = relationship("CareerRecommendation", back_populates="feedback")
    
    def __repr__(self):
        return f"<UserFeedback user={self.user_id} rec={self.recommendation_id} rating={self.rating}>"
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'recommendation_id': self.recommendation_id,
            'helpful': self.helpful,
            'rating': self.rating,
            'comments': self.comments,
            'pursuing': self.pursuing,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }


class SystemMetrics(Base):
    """Store system performance metrics for IEEE paper evaluation"""
    __tablename__ = 'system_metrics'
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Metrics Type
    metric_type = Column(String(100), nullable=False, index=True)  # ml_accuracy, gemini_latency, etc.
    metric_name = Column(String(255), nullable=False)
    
    # Metric Values
    value = Column(Float, nullable=False)
    unit = Column(String(50), nullable=True)
    
    # Context
    context = Column(String(500), nullable=True)  # Additional info about measurement
    extra_data = Column(String(1000), nullable=True)  # JSON string with extra data
    
    # Timestamp
    measured_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<SystemMetrics {self.metric_name}={self.value}{self.unit}>"
    
    def to_dict(self):
        return {
            'id': self.id,
            'metric_type': self.metric_type,
            'metric_name': self.metric_name,
            'value': self.value,
            'unit': self.unit,
            'context': self.context,
            'extra_data': self.extra_data,
            'measured_at': self.measured_at.isoformat() if self.measured_at else None
        }

