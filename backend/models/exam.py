"""
Exam Model - Store entrance exam information
"""
from sqlalchemy import Column, Integer, String, JSON, DateTime, Text, Date
from datetime import datetime
from config.database import Base


class Exam(Base):
    __tablename__ = 'exams'
    
    id = Column(Integer, primary_key=True, index=True)
    exam_id = Column(String(100), unique=True, nullable=False, index=True)
    
    # Basic Information
    name = Column(String(255), nullable=False)
    full_name = Column(String(500), nullable=True)
    category = Column(String(100), nullable=False)  # Engineering, Medical, etc.
    level = Column(String(50), nullable=False)  # National, State
    
    # Exam Details
    conducting_body = Column(String(255), nullable=True)
    official_website = Column(String(500), nullable=True)
    description = Column(Text, nullable=True)
    sarcastic_note = Column(Text, nullable=True)
    
    # Eligibility
    eligibility = Column(JSON, nullable=True)
    
    # Exam Pattern
    pattern = Column(JSON, nullable=True)
    
    # Important Dates
    registration_start = Column(Date, nullable=True)
    registration_end = Column(Date, nullable=True)
    exam_date = Column(Date, nullable=True)
    result_date = Column(Date, nullable=True)
    
    # Additional Info
    difficulty_level = Column(String(50), nullable=True)
    total_seats = Column(Integer, nullable=True)
    participating_colleges = Column(Integer, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Exam {self.name} ({self.category})>"
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.exam_id,
            'name': self.name,
            'fullName': self.full_name,
            'category': self.category,
            'level': self.level,
            'conductingBody': self.conducting_body,
            'officialWebsite': self.official_website,
            'description': self.description,
            'sarcasticNote': self.sarcastic_note,
            'eligibility': self.eligibility,
            'pattern': self.pattern,
            'dates': {
                'registrationStart': self.registration_start.isoformat() if self.registration_start else None,
                'registrationEnd': self.registration_end.isoformat() if self.registration_end else None,
                'examDate': self.exam_date.isoformat() if self.exam_date else None,
                'resultDate': self.result_date.isoformat() if self.result_date else None
            },
            'difficultyLevel': self.difficulty_level,
            'totalSeats': self.total_seats,
            'participatingColleges': self.participating_colleges
        }

