"""
Scholarship Model - Store scholarship information
"""
from sqlalchemy import Column, Integer, String, JSON, DateTime, Text, Date
from datetime import datetime
from config.database import Base


class Scholarship(Base):
    __tablename__ = 'scholarships'
    
    id = Column(Integer, primary_key=True, index=True)
    scholarship_id = Column(String(100), unique=True, nullable=False, index=True)
    
    # Basic Information
    name = Column(String(255), nullable=False)
    full_name = Column(String(500), nullable=True)
    provider = Column(String(255), nullable=False)
    category = Column(String(100), nullable=False)  # Merit-based, Need-based, etc.
    level = Column(String(50), nullable=False)  # National, State
    
    # Details
    official_website = Column(String(500), nullable=True)
    description = Column(Text, nullable=True)
    sarcastic_note = Column(Text, nullable=True)
    
    # Eligibility
    eligibility = Column(JSON, nullable=True)
    
    # Benefits
    benefits = Column(JSON, nullable=True)
    
    # Application Process
    application_process = Column(JSON, nullable=True)
    deadline = Column(Date, nullable=True)
    
    # Additional Info
    reality_check = Column(Text, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Scholarship {self.name} ({self.provider})>"
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.scholarship_id,
            'name': self.name,
            'fullName': self.full_name,
            'provider': self.provider,
            'category': self.category,
            'level': self.level,
            'officialWebsite': self.official_website,
            'description': self.description,
            'sarcasticNote': self.sarcastic_note,
            'eligibility': self.eligibility,
            'benefits': self.benefits,
            'applicationProcess': self.application_process,
            'deadline': self.deadline.isoformat() if self.deadline else None,
            'realityCheck': self.reality_check
        }

