"""
Authentication Routes - Registration, Login, Profile Management
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from datetime import timedelta
import logging
from config.database import get_db
from models.user import User
from models.profile import StudentProfile

logger = logging.getLogger(__name__)

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    """
    User registration
    Body: {
        "email": "user@example.com",
        "password": "password123",
        "name": "John Doe",
        "grade": "12",
        "stream": "Science"
    }
    """
    db = None
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['email', 'password', 'name']
        if not all(field in data for field in required_fields):
            return jsonify({
                'success': False,
                'error': 'Missing required fields: email, password, name'
            }), 400
        
        email = data['email'].lower().strip()
        password = data['password']
        name = data['name'].strip()
        
        # Basic validation
        if len(password) < 6:
            return jsonify({
                'success': False,
                'error': 'Password must be at least 6 characters. We believe in you!'
            }), 400
        
        db = next(get_db())
        
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == email).first()
        if existing_user:
            return jsonify({
                'success': False,
                'error': 'Email already registered. Try logging in instead? 🤷'
            }), 409
        
        # Create user
        user = User(email=email, name=name)
        user.set_password(password)
        db.add(user)
        db.commit()
        db.refresh(user)
        
        # Create student profile if grade/stream provided
        if 'grade' in data or 'stream' in data:
            profile = StudentProfile(
                user_id=user.id,
                grade=data.get('grade', '12'),
                stream=data.get('stream', 'Not specified'),
                marks_percentage=data.get('marks_percentage'),
                district=data.get('district'),
                location_type=data.get('location_type'),
                family_income=data.get('family_income')
            )
            db.add(profile)
            db.commit()
        
        # Generate JWT token
        access_token = create_access_token(
            identity=user.id,
            expires_delta=timedelta(days=30)
        )
        
        return jsonify({
            'success': True,
            'message': 'Welcome aboard! Your journey to career clarity starts now. 🚀',
            'token': access_token,
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        logger.error(f"Registration error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': 'Registration failed. Try again or blame the server. 😅'
        }), 500
    finally:
        if db:
            db.close()


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    User login
    Body: {
        "email": "user@example.com",
        "password": "password123"
    }
    """
    db = None
    try:
        data = request.get_json()
        
        if not data or 'email' not in data or 'password' not in data:
            return jsonify({
                'success': False,
                'error': 'Email and password required. Basic stuff, really. 🙄'
            }), 400
        
        email = data['email'].lower().strip()
        password = data['password']
        
        db = next(get_db())
        
        # Find user
        user = db.query(User).filter(User.email == email).first()
        
        if not user or not user.check_password(password):
            return jsonify({
                'success': False,
                'error': 'Invalid email or password. Double-check and try again! 🔐'
            }), 401
        
        if not user.is_active:
            return jsonify({
                'success': False,
                'error': 'Account is inactive. Contact support (if we had one). 😬'
            }), 403
        
        # Update last login
        from datetime import datetime
        user.last_login = datetime.utcnow()
        db.commit()
        
        # Generate JWT token
        access_token = create_access_token(
            identity=user.id,
            expires_delta=timedelta(days=30)
        )
        
        return jsonify({
            'success': True,
            'message': 'Welcome back! Ready to discover your future? 🎯',
            'token': access_token,
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        logger.error(f"Login error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': 'Login failed. Server had a moment. Try again! 🤖'
        }), 500
    finally:
        if db:
            db.close()


@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get user profile (requires JWT token)"""
    db = None
    try:
        user_id = get_jwt_identity()
        db = next(get_db())
        
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            return jsonify({
                'success': False,
                'error': 'User not found. Did you get deleted? 👻'
            }), 404
        
        # Get student profile
        profile = db.query(StudentProfile).filter(
            StudentProfile.user_id == user_id
        ).first()
        
        return jsonify({
            'success': True,
            'user': user.to_dict(),
            'profile': profile.to_dict() if profile else None
        }), 200
        
    except Exception as e:
        logger.error(f"Get profile error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': 'Failed to fetch profile. Try refreshing! 🔄'
        }), 500
    finally:
        if db:
            db.close()


@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """Update user profile (requires JWT token)"""
    db = None
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        db = next(get_db())
        
        # Update student profile
        profile = db.query(StudentProfile).filter(
            StudentProfile.user_id == user_id
        ).first()
        
        if not profile:
            # Create new profile
            profile = StudentProfile(user_id=user_id)
            db.add(profile)
        
        # Update fields
        updatable_fields = [
            'grade', 'stream', 'district', 'marks_percentage',
            'favorite_subjects', 'hobbies', 'extracurricular',
            'passion_text', 'personality_traits', 'skills',
            'learning_style', 'family_income', 'location_type',
            'willing_to_relocate', 'career_awareness', 'financial_constraint'
        ]
        
        for field in updatable_fields:
            if field in data:
                setattr(profile, field, data[field])
        
        db.commit()
        db.refresh(profile)
        
        return jsonify({
            'success': True,
            'message': 'Profile updated! You\'re one step closer to clarity. ✨',
            'profile': profile.to_dict()
        }), 200
        
    except Exception as e:
        logger.error(f"Update profile error: {e}", exc_info=True)
        return jsonify({
            'success': False,
            'error': 'Profile update failed. The server is shy. Try again! 😳'
        }), 500
    finally:
        if db:
            db.close()


@auth_bp.route('/validate', methods=['GET'])
@jwt_required()
def validate_token():
    """Validate JWT token"""
    db = None
    try:
        user_id = get_jwt_identity()
        db = next(get_db())
        
        user = db.query(User).filter(User.id == user_id).first()
        
        if not user or not user.is_active:
            return jsonify({
                'success': False,
                'valid': False
            }), 401
        
        return jsonify({
            'success': True,
            'valid': True,
            'user_id': user_id
        }), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'valid': False
        }), 401
    finally:
        if db:
            db.close()

