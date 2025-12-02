"""
CareerAstra Flask Backend
AI-powered career guidance and recommendation system
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
import os
from dotenv import load_dotenv
import logging
from services.gemini_service import GeminiService
from services.college_service import CollegeService
from services.hybrid_recommender import HybridRecommender
from services.exam_service_db import ExamService  # Database-backed version
from services.roadmap_generator import RoadmapGenerator
from config.database import test_connection, init_db

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# JWT Configuration
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'careerastra-super-secret-jwt-key-change-in-production')
app.config['JWT_TOKEN_LOCATION'] = ['headers']
app.config['JWT_HEADER_NAME'] = 'Authorization'
app.config['JWT_HEADER_TYPE'] = 'Bearer'

# Initialize JWT
jwt = JWTManager(app)

# JWT Error Handlers
@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
    return jsonify({
        'success': False,
        'error': 'Token has expired. Please login again! 🔐'
    }), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):
    return jsonify({
        'success': False,
        'error': 'Invalid token. Please login again! 🔐'
    }), 422

@jwt.unauthorized_loader
def missing_token_callback(error):
    return jsonify({
        'success': False,
        'error': 'Authorization required. Please login! 🔐'
    }), 401

@jwt.needs_fresh_token_loader
def token_not_fresh_callback(jwt_header, jwt_payload):
    return jsonify({
        'success': False,
        'error': 'Fresh token required. Please login again! 🔐'
    }), 401

# Configure CORS (allow Authorization header for JWT)
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:3000", "http://127.0.0.1:5173"],
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize services
gemini_service = GeminiService()
college_service = CollegeService()
hybrid_recommender = HybridRecommender()
exam_service = ExamService()  # Now database-backed!
roadmap_generator = RoadmapGenerator(os.getenv('GEMINI_API_KEY'))

# Register authentication routes
from routes.auth import auth_bp
app.register_blueprint(auth_bp)

# Test database connection on startup (Flask 3.0 compatible)
with app.app_context():
    """Run startup checks"""
    if test_connection():
        logger.info("✅ Database connected successfully!")
    else:
        logger.warning("❌ Database connection failed! Check DATABASE_URL")


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    # Test database
    db_connected = test_connection()
    system_info = hybrid_recommender.get_system_info()
    system_info['database'] = 'Connected (PostgreSQL)' if db_connected else 'Disconnected'
    return jsonify({
        'status': 'healthy',
        'service': 'CareerAstra Backend',
        'version': '1.0.0',
        'ml_system': system_info
    })


@app.route('/api/generate-question-set', methods=['POST'])
def generate_question_set():
    """Generate a single set of 2 questions (for progressive testing)"""
    try:
        data = request.get_json()
        profile = data.get('profile', {})
        set_number = data.get('setNumber', 1)  # Which set (1-5)
        previous_answers = data.get('previousAnswers', [])  # Answers from previous sets
        
        # Use Gemini to generate just 2 questions
        questions = gemini_service.generate_question_set(
            profile, 
            set_number,
            previous_answers
        )
        
        return jsonify({
            'success': True,
            'questions': questions,
            'setNumber': set_number,
            'totalSets': 5
        })
    except Exception as e:
        logger.error(f"Error generating question set: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-cognitive-summary', methods=['POST'])
def generate_cognitive_summary():
    """Generate AI summary of cognitive profile from all answers"""
    try:
        data = request.get_json()
        profile = data.get('profile', {})
        all_answers = data.get('allAnswers', [])
        
        # Use Gemini to analyze the complete answer set
        summary = gemini_service.generate_cognitive_summary(profile, all_answers)
        
        return jsonify({
            'success': True,
            'summary': summary
        })
    except Exception as e:
        logger.error(f"Error generating cognitive summary: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-questions', methods=['POST'])
def generate_questions():
    """
    Generate dynamic assessment questions based on user profile
    
    Expected JSON body:
    {
        "name": "string",
        "grade": "10|12|Graduate",
        "favoriteSubjects": ["string"],
        "hobbies": ["string"],
        "superpowers": ["string"],
        "openText": "string",
        "currentStream": "Science|Commerce|Arts|Vocational"
    }
    """
    try:
        profile = request.get_json()
        
        # Validate required fields
        if not profile or not profile.get('name') or not profile.get('favoriteSubjects'):
            return jsonify({
                'error': 'Missing required fields: name and favoriteSubjects'
            }), 400
        
        logger.info(f"Generating questions for user: {profile.get('name')}")
        
        # Generate questions using Gemini
        questions = gemini_service.generate_dynamic_questions(profile)
        
        return jsonify({
            'success': True,
            'questions': questions
        })
    
    except Exception as e:
        logger.error(f"Error generating questions: {str(e)}", exc_info=True)
        return jsonify({
            'error': 'Failed to generate questions',
            'message': str(e)
        }), 500


@app.route('/api/generate-adaptive-questions', methods=['POST'])
def generate_adaptive_questions():
    """
    Generate adaptive follow-up questions based on previous answers
    This analyzes cognitive patterns and generates targeted follow-ups
    
    Expected JSON body:
    {
        "profile": { /* User profile */ },
        "previousAnswers": [
            {
                "question": "string",
                "answer": "string",
                "traitMeasured": "string"
            }
        ],
        "numQuestions": 3 // Optional, default 3
    }
    """
    try:
        data = request.get_json()
        profile = data.get('profile', {})
        previous_qa = data.get('previousAnswers', [])
        num_questions = data.get('numQuestions', 3)
        
        if not previous_qa:
            return jsonify({
                'error': 'No previous answers provided for adaptive questioning'
            }), 400
        
        logger.info(f"Generating {num_questions} adaptive questions after {len(previous_qa)} previous answers")
        
        # Generate adaptive questions
        result = gemini_service.generate_adaptive_followup_questions(
            profile=profile,
            previous_qa=previous_qa,
            num_questions=num_questions
        )
        
        return jsonify(result), 200
    
    except Exception as e:
        logger.error(f"Error in adaptive question generation: {str(e)}", exc_info=True)
        return jsonify({
            'error': 'Failed to generate adaptive questions',
            'details': str(e)
        }), 500


@app.route('/api/get-recommendations', methods=['POST'])
def get_recommendations():
    """
    Get career recommendations based on user profile and assessment answers
    Uses hybrid ML + Gemini system
    
    Expected JSON body:
    {
        "profile": { /* UserProfile object */ },
        "answers": [
            {
                "question": "string",
                "answer": "string or array"
            }
        ],
        "use_hybrid": true  // Optional, defaults to true
    }
    """
    try:
        data = request.get_json()
        
        if not data or not data.get('profile') or not data.get('answers'):
            return jsonify({
                'error': 'Missing required fields: profile and answers'
            }), 400
        
        profile = data['profile']
        answers = data['answers']
        use_hybrid = data.get('use_hybrid', True)
        
        logger.info(f"Generating recommendations for user: {profile.get('name')} (hybrid={use_hybrid})")
        
        # Generate recommendations using hybrid system or Gemini only
        if use_hybrid:
            recommendations = hybrid_recommender.generate_recommendations(profile, answers)
        else:
            recommendations = gemini_service.generate_career_recommendations(profile, answers)
        
        return jsonify({
            'success': True,
            'recommendations': recommendations,
            'method': 'hybrid' if use_hybrid else 'gemini'
        })
    
    except Exception as e:
        logger.error(f"Error generating recommendations: {str(e)}", exc_info=True)
        return jsonify({
            'error': 'Failed to generate recommendations',
            'message': str(e)
        }), 500


@app.route('/api/colleges', methods=['GET'])
def get_colleges():
    """
    Get list of government colleges with optional filters
    
    Query parameters:
    - district: Filter by district
    - course: Filter by course
    - search: Search in college name or courses
    """
    try:
        district = request.args.get('district')
        course = request.args.get('course')
        search = request.args.get('search', '').lower()
        
        colleges = college_service.get_colleges(
            district=district,
            course=course,
            search=search
        )
        
        return jsonify({
            'success': True,
            'colleges': colleges,
            'count': len(colleges)
        })
    
    except Exception as e:
        logger.error(f"Error fetching colleges: {str(e)}", exc_info=True)
        return jsonify({
            'error': 'Failed to fetch colleges',
            'message': str(e)
        }), 500


@app.route('/api/colleges/<college_id>', methods=['GET'])
def get_college_details(college_id):
    """Get detailed information about a specific college"""
    try:
        college = college_service.get_college_by_id(college_id)
        
        if not college:
            return jsonify({
                'error': 'College not found'
            }), 404
        
        return jsonify({
            'success': True,
            'college': college
        })
    
    except Exception as e:
        logger.error(f"Error fetching college details: {str(e)}", exc_info=True)
        return jsonify({
            'error': 'Failed to fetch college details',
            'message': str(e)
        }), 500


@app.route('/api/timeline', methods=['GET'])
def get_timeline():
    """Get timeline of important dates (exams, admissions, scholarships)"""
    try:
        events = [
            {
                'id': '1',
                'title': 'CUET UG Registration',
                'date': 'Feb 15 - Mar 30, 2025',
                'type': 'Exam',
                'description': 'Mandatory entrance test for Central Universities.'
            },
            {
                'id': '2',
                'title': 'JKCET Application',
                'date': 'Mar 10 - Apr 15, 2025',
                'type': 'Exam',
                'description': 'State level engineering entrance exam.'
            },
            {
                'id': '3',
                'title': 'Govt College Admissions',
                'date': 'June 01, 2025',
                'type': 'Admission',
                'description': 'Admissions open for B.A., B.Sc., B.Com across J&K colleges.'
            },
            {
                'id': '4',
                'title': 'Post-Matric Scholarship',
                'date': 'July 15, 2025',
                'type': 'Scholarship',
                'description': 'Financial aid for eligible minority students.'
            },
        ]
        
        return jsonify({
            'success': True,
            'events': events
        })
    
    except Exception as e:
        logger.error(f"Error fetching timeline: {str(e)}", exc_info=True)
        return jsonify({
            'error': 'Failed to fetch timeline',
            'message': str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'error': 'Endpoint not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f"Internal server error: {str(error)}", exc_info=True)
    return jsonify({
        'error': 'Internal server error'
    }), 500


@app.route('/api/exams', methods=['GET'])
def get_exams():
    """
    Get all exams or filter by category/level
    Query params: category, level
    """
    try:
        category = request.args.get('category')
        level = request.args.get('level')
        
        if category or level:
            exams = exam_service.filter_exams(category=category, level=level)
        else:
            exams = exam_service.get_all_exams()
        
        return jsonify({
            'success': True,
            'exams': exams,
            'count': len(exams)
        })
    except Exception as e:
        logger.error(f"Error fetching exams: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/exam/<exam_id>', methods=['GET'])
def get_exam_details(exam_id):
    """Get detailed information about a specific exam"""
    try:
        exam = exam_service.get_exam_by_id(exam_id)
        
        if not exam:
            return jsonify({'error': 'Exam not found'}), 404
        
        # Get study resources for this exam
        resources = exam_service.get_study_resources(exam_id)
        
        return jsonify({
            'success': True,
            'exam': exam,
            'resources': resources
        })
    except Exception as e:
        logger.error(f"Error fetching exam details: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/exams/upcoming', methods=['GET'])
def get_upcoming_exams():
    """Get upcoming exams in next N days"""
    try:
        days_ahead = int(request.args.get('days', 180))
        exams = exam_service.get_upcoming_exams(days_ahead=days_ahead)
        
        return jsonify({
            'success': True,
            'upcomingExams': exams,
            'count': len(exams)
        })
    except Exception as e:
        logger.error(f"Error fetching upcoming exams: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/exams/for-career', methods=['POST'])
def get_exams_for_career():
    """Get exams relevant to a specific career"""
    try:
        data = request.get_json()
        career = data.get('career')
        
        if not career:
            return jsonify({'error': 'Career is required'}), 400
        
        exams = exam_service.get_exams_for_career(career)
        
        return jsonify({
            'success': True,
            'career': career,
            'exams': exams,
            'count': len(exams)
        })
    except Exception as e:
        logger.error(f"Error fetching exams for career: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/scholarships', methods=['GET', 'POST'])
def find_scholarships():
    """Get all scholarships or find based on student profile (from database)"""
    try:
        # If GET request, return all scholarships from database
        if request.method == 'GET':
            scholarships = exam_service.get_all_scholarships()
        else:
            # If POST with profile, filter scholarships
            profile = request.get_json() or {}
            if profile:
                scholarships = exam_service.find_scholarships(profile)
            else:
                scholarships = exam_service.get_all_scholarships()
        
        return jsonify({
            'success': True,
            'scholarships': scholarships,
            'count': len(scholarships),
            'message': 'Apply to ALL that you qualify for. More applications = better chances!'
        })
    except Exception as e:
        logger.error(f"Error finding scholarships: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/resources', methods=['GET'])
def get_resources():
    """Get all study resources (from database)"""
    try:
        resources = exam_service.get_all_resources()
        return jsonify({
            'success': True,
            'resources': resources,
            'count': len(resources)
        })
    except Exception as e:
        logger.error(f"Error fetching resources: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate-roadmap', methods=['POST'])
def generate_roadmap():
    """
    Generate personalized study roadmap
    Body: {
        "examId": "jee-main",
        "examDate": "2025-04-15",
        "profile": {...},
        "prepLevel": "Beginner"
    }
    """
    try:
        data = request.get_json()
        
        exam_id = data.get('examId')
        exam_date = data.get('examDate')
        profile = data.get('profile', {})
        prep_level = data.get('prepLevel', 'Beginner')
        
        if not exam_id or not exam_date:
            return jsonify({'error': 'examId and examDate are required'}), 400
        
        # Get exam details
        exam = exam_service.get_exam_by_id(exam_id)
        if not exam:
            return jsonify({'error': 'Exam not found'}), 404
        
        exam_name = exam.get('name')
        
        # Generate roadmap using AI
        roadmap = roadmap_generator.generate_exam_roadmap(
            exam_name=exam_name,
            exam_date=exam_date,
            profile=profile,
            current_prep_level=prep_level
        )
        
        return jsonify({
            'success': True,
            'roadmap': roadmap,
            'sarcasm': 'You asked for a plan. Here it is. Now actually FOLLOW it. That\'s the hard part.'
        })
    except Exception as e:
        logger.error(f"Error generating roadmap: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/generate-skill-roadmap', methods=['POST'])
def generate_skill_roadmap():
    """
    Generate skill-building roadmap for a career
    Body: {
        "career": "Software Developer",
        "currentSkills": ["Python"],
        "timeline": 6
    }
    """
    try:
        data = request.get_json()
        
        career = data.get('career')
        current_skills = data.get('currentSkills', [])
        timeline = data.get('timeline', 6)
        
        if not career:
            return jsonify({'error': 'career is required'}), 400
        
        # Get target skills from career (simplified - could be improved)
        target_skills = data.get('targetSkills', [])
        
        roadmap = roadmap_generator.generate_skill_gap_roadmap(
            career=career,
            current_skills=current_skills,
            target_skills=target_skills,
            timeline_months=timeline
        )
        
        return jsonify({
            'success': True,
            'roadmap': roadmap,
            'reality': 'Learning takes time. Don\'t expect miracles in 1 month. Be patient.'
        })
    except Exception as e:
        logger.error(f"Error generating skill roadmap: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


@app.route('/api/exam-stats', methods=['GET'])
def get_exam_stats():
    """Get statistics about exams database"""
    try:
        stats = exam_service.get_exam_stats()
        return jsonify({
            'success': True,
            'stats': stats
        })
    except Exception as e:
        logger.error(f"Error fetching stats: {str(e)}", exc_info=True)
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    # Check if API key is configured
    if not os.getenv('GEMINI_API_KEY'):
        logger.warning("GEMINI_API_KEY not found in environment variables")
    
    # Run the Flask app
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_ENV') == 'development'
    
    logger.info(f"Starting CareerAstra Backend on port {port}")
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )

