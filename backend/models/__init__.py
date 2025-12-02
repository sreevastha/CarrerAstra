"""
Database Models for CareerAstra
"""
from models.user import User
from models.profile import StudentProfile
from models.assessment import Assessment
from models.recommendation import CareerRecommendation
from models.exam import Exam
from models.scholarship import Scholarship
from models.resource import StudyResource
from models.analytics import UserFeedback, SystemMetrics

__all__ = [
    'User',
    'StudentProfile',
    'Assessment',
    'CareerRecommendation',
    'Exam',
    'Scholarship',
    'StudyResource',
    'UserFeedback',
    'SystemMetrics'
]

