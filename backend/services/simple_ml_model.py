"""
Simple ML Model - No External Dependencies
Uses basic pattern matching and rule-based ML without HuggingFace
"""

import json
import re
from typing import Dict, List, Any
import logging

logger = logging.getLogger(__name__)


class SimpleCareerPredictor:
    """Simple career prediction using pattern matching and rules"""
    
    def __init__(self):
        """Initialize with career knowledge base"""
        self.career_patterns = self._load_career_patterns()
        self.emotion_keywords = self._load_emotion_keywords()
        logger.info("Simple ML model initialized")
    
    def _load_career_patterns(self) -> Dict[str, Any]:
        """Load career patterns and requirements"""
        return {
            'Engineering': {
                'keywords': ['build', 'machine', 'solve', 'puzzle', 'logic', 'math', 'technology', 'computer', 'robot'],
                'subjects': ['Mathematics', 'Physics', 'Computer Science', 'Math', 'Computer Basics'],
                'traits': ['Analytical', 'Logical', 'Problem-Solving', 'Innovative'],
                'stream': 'Science',
                'match_base': 70
            },
            'Data Scientist': {
                'keywords': ['data', 'analyze', 'statistics', 'pattern', 'research', 'numbers', 'insight'],
                'subjects': ['Mathematics', 'Statistics', 'Computer Science', 'Math'],
                'traits': ['Analytical', 'Detail-Oriented', 'Curious'],
                'stream': 'Science',
                'match_base': 75
            },
            'Doctor': {
                'keywords': ['help', 'heal', 'sick', 'patient', 'health', 'care', 'medical', 'cure', 'doctor', 'medicine'],
                'subjects': ['Biology', 'Chemistry', 'Science', 'Zoology', 'Botany'],
                'traits': ['Empathetic', 'Patient', 'Caring', 'Analytical'],
                'stream': 'Science',
                'match_base': 85
            },
            'Biomedical Scientist': {
                'keywords': ['research', 'lab', 'biology', 'medical', 'experiment', 'disease', 'genetics', 'cells'],
                'subjects': ['Biology', 'Chemistry', 'Science'],
                'traits': ['Analytical', 'Curious', 'Detail-Oriented'],
                'stream': 'Science',
                'match_base': 80
            },
            'Pharmacist': {
                'keywords': ['medicine', 'drug', 'pharmacy', 'health', 'chemical', 'prescription', 'treatment'],
                'subjects': ['Biology', 'Chemistry', 'Science'],
                'traits': ['Detail-Oriented', 'Patient', 'Caring'],
                'stream': 'Science',
                'match_base': 78
            },
            'Nurse': {
                'keywords': ['care', 'patient', 'hospital', 'health', 'help', 'medical', 'support'],
                'subjects': ['Biology', 'Chemistry', 'Science'],
                'traits': ['Empathetic', 'Patient', 'Caring', 'Strong'],
                'stream': 'Science',
                'match_base': 75
            },
            'Veterinarian': {
                'keywords': ['animal', 'pet', 'care', 'veterinary', 'dog', 'cat', 'wildlife', 'zoo'],
                'subjects': ['Biology', 'Chemistry', 'Science', 'Zoology'],
                'traits': ['Empathetic', 'Patient', 'Caring', 'Animal-Lover'],
                'stream': 'Science',
                'match_base': 80
            },
            'Biotechnology Researcher': {
                'keywords': ['biotech', 'genetics', 'DNA', 'research', 'lab', 'innovation', 'biology', 'technology'],
                'subjects': ['Biology', 'Chemistry', 'Science'],
                'traits': ['Analytical', 'Innovative', 'Curious'],
                'stream': 'Science',
                'match_base': 82
            },
            'Civil Services': {
                'keywords': ['serve', 'nation', 'government', 'society', 'policy', 'justice', 'public'],
                'subjects': ['History', 'Political Science', 'Economics', 'English', 'Social Science'],
                'traits': ['Leadership', 'Assertive', 'Patient'],
                'stream': 'Any',
                'match_base': 75
            },
            'Software Developer': {
                'keywords': ['code', 'program', 'app', 'software', 'website', 'game', 'developer', 'coding'],
                'subjects': ['Computer Science', 'Mathematics', 'Computer Basics', 'IT Basics'],
                'traits': ['Logical', 'Creative', 'Problem-Solving'],
                'stream': 'Science',
                'match_base': 80
            },
            'Teacher': {
                'keywords': ['teach', 'educate', 'student', 'learn', 'explain', 'knowledge', 'mentor'],
                'subjects': ['Any'],
                'traits': ['Patient', 'Empathetic', 'Leadership', 'Communication'],
                'stream': 'Any',
                'match_base': 70
            },
            'Banking': {
                'keywords': ['money', 'finance', 'account', 'calculate', 'banking', 'numbers', 'stable'],
                'subjects': ['Economics', 'Accountancy', 'Mathematics', 'Commerce'],
                'traits': ['Detail-Oriented', 'Patient', 'Analytical'],
                'stream': 'Commerce',
                'match_base': 70
            },
            'Lawyer': {
                'keywords': ['justice', 'law', 'argue', 'defend', 'court', 'rights', 'legal'],
                'subjects': ['Political Science', 'English', 'History', 'Sociology'],
                'traits': ['Assertive', 'Leadership', 'Critical Thinking'],
                'stream': 'Arts',
                'match_base': 75
            },
            'Graphic Designer': {
                'keywords': ['design', 'art', 'creative', 'visual', 'draw', 'color', 'aesthetic'],
                'subjects': ['Art', 'Computer Basics', 'Design'],
                'traits': ['Creative', 'Artistic', 'Attention to Detail'],
                'stream': 'Arts',
                'match_base': 70
            },
            'Content Creator': {
                'keywords': ['create', 'story', 'photo', 'video', 'social', 'express', 'capture'],
                'subjects': ['English', 'Art', 'Social Science'],
                'traits': ['Creative', 'Outgoing', 'Storytelling'],
                'stream': 'Arts',
                'match_base': 65
            },
            'Chartered Accountant': {
                'keywords': ['accounting', 'finance', 'audit', 'tax', 'money', 'numbers', 'business'],
                'subjects': ['Accountancy', 'Economics', 'Commerce', 'Mathematics', 'Business Studies'],
                'traits': ['Detail-Oriented', 'Analytical', 'Patient'],
                'stream': 'Commerce',
                'match_base': 80
            },
            'MBA / Business Manager': {
                'keywords': ['business', 'management', 'strategy', 'leadership', 'entrepreneur', 'company'],
                'subjects': ['Economics', 'Commerce', 'Business Studies', 'English'],
                'traits': ['Leadership', 'Strategic', 'Decision-Making'],
                'stream': 'Commerce',
                'match_base': 75
            },
            'Investment Banker': {
                'keywords': ['finance', 'investment', 'stocks', 'trading', 'money', 'market', 'banking'],
                'subjects': ['Economics', 'Mathematics', 'Commerce', 'Accountancy'],
                'traits': ['Analytical', 'Risk-Taking', 'Strategic'],
                'stream': 'Commerce',
                'match_base': 82
            },
            'Company Secretary': {
                'keywords': ['company', 'corporate', 'legal', 'compliance', 'governance', 'secretary', 'law'],
                'subjects': ['Commerce', 'Economics', 'Business Studies', 'Accountancy'],
                'traits': ['Detail-Oriented', 'Organized', 'Analytical'],
                'stream': 'Commerce',
                'match_base': 78
            },
            'Marketing Manager': {
                'keywords': ['marketing', 'sales', 'brand', 'promotion', 'advertising', 'customer', 'campaign'],
                'subjects': ['Business Studies', 'Economics', 'Commerce', 'English'],
                'traits': ['Creative', 'Outgoing', 'Strategic', 'Communication'],
                'stream': 'Commerce',
                'match_base': 75
            },
            'Financial Analyst': {
                'keywords': ['finance', 'analysis', 'data', 'investment', 'report', 'numbers', 'research'],
                'subjects': ['Economics', 'Mathematics', 'Commerce', 'Accountancy', 'Statistics'],
                'traits': ['Analytical', 'Detail-Oriented', 'Logical'],
                'stream': 'Commerce',
                'match_base': 80
            },
            'Hotel Management': {
                'keywords': ['hotel', 'hospitality', 'service', 'guest', 'travel', 'tourism', 'management'],
                'subjects': ['English', 'Business Studies', 'Any'],
                'traits': ['People-Skills', 'Leadership', 'Service-Oriented'],
                'stream': 'Any',
                'match_base': 70
            },
            'Architect': {
                'keywords': ['design', 'building', 'structure', 'architecture', 'construction', 'space'],
                'subjects': ['Mathematics', 'Physics', 'Art', 'Drawing'],
                'traits': ['Creative', 'Technical', 'Spatial-Thinking'],
                'stream': 'Science',
                'match_base': 78
            },
            'Psychologist': {
                'keywords': ['psychology', 'mental', 'counseling', 'behavior', 'therapy', 'mind', 'emotions'],
                'subjects': ['Psychology', 'Biology', 'Sociology', 'English'],
                'traits': ['Empathetic', 'Patient', 'Analytical'],
                'stream': 'Science',
                'match_base': 77
            },
            'Journalist': {
                'keywords': ['news', 'report', 'write', 'media', 'journalism', 'investigate', 'story'],
                'subjects': ['English', 'History', 'Political Science', 'Sociology'],
                'traits': ['Curious', 'Communication', 'Writing'],
                'stream': 'Arts',
                'match_base': 73
            },
            'Fashion Designer': {
                'keywords': ['fashion', 'clothing', 'design', 'style', 'textile', 'trend', 'creative'],
                'subjects': ['Art', 'Design', 'English'],
                'traits': ['Creative', 'Artistic', 'Trendy'],
                'stream': 'Arts',
                'match_base': 72
            },
            'Mechanical Engineer': {
                'keywords': ['machine', 'mechanical', 'engine', 'automobile', 'manufacturing', 'robotics'],
                'subjects': ['Physics', 'Mathematics', 'Chemistry'],
                'traits': ['Technical', 'Problem-Solving', 'Hands-On'],
                'stream': 'Science',
                'match_base': 78
            },
            'Electrical Engineer': {
                'keywords': ['electrical', 'electronics', 'circuit', 'power', 'energy', 'voltage'],
                'subjects': ['Physics', 'Mathematics'],
                'traits': ['Technical', 'Analytical', 'Problem-Solving'],
                'stream': 'Science',
                'match_base': 77
            }
        }
    
    def _load_emotion_keywords(self) -> Dict[str, List[str]]:
        """Load emotion detection keywords"""
        return {
            'joy': ['love', 'happy', 'excited', 'passion', 'enjoy', 'dream', 'favorite', 'wonderful'],
            'confidence': ['always', 'best', 'excellent', 'confident', 'sure', 'definitely'],
            'fear': ['afraid', 'worried', 'anxious', 'uncertain', 'doubt'],
            'determination': ['will', 'must', 'determined', 'committed', 'dedicated']
        }
    
    def predict_careers(self, profile: Dict[str, Any], top_k: int = 5) -> List[Dict[str, float]]:
        """
        Predict career matches based on profile
        Returns list of (career, score) tuples with STRICT subject filtering
        """
        scores = {}
        
        # Extract profile data
        passion_text = (profile.get('openText', '') or '').lower()
        subjects = [s.lower() for s in profile.get('favoriteSubjects', [])]
        hobbies = [h.lower() for h in profile.get('hobbies', [])]
        traits = [t.lower() for t in profile.get('superpowers', [])]
        stream = profile.get('stream', profile.get('currentStream', 'Any'))
        
        logger.info(f"🔍 ML PREDICTION - Student Subjects: {subjects}, Stream: {stream}")
        
        # Define subject category groups for strict filtering
        medical_subjects = ['biology', 'chemistry', 'zoology', 'botany', 'biochemistry']
        tech_subjects = ['computer science', 'computer basics', 'it basics', 'information technology', 'programming', 'coding']
        commerce_subjects = ['accountancy', 'economics', 'business studies', 'commerce', 'finance', 'accounting']
        math_subjects = ['mathematics', 'math', 'statistics', 'maths']
        arts_subjects = ['history', 'geography', 'political science', 'sociology', 'psychology', 'english', 'literature']
        
        # Detect student's subject category
        has_biology = any(subj in subjects for subj in medical_subjects)
        has_tech = any(subj in subjects for subj in tech_subjects)
        has_commerce = any(subj in subjects for subj in commerce_subjects)
        has_math = any(subj in subjects for subj in math_subjects)
        has_arts = any(subj in subjects for subj in arts_subjects)
        
        logger.info(f"📊 Subject Profile - Biology:{has_biology}, Tech:{has_tech}, Commerce:{has_commerce}, Math:{has_math}, Arts:{has_arts}")
        
        # Calculate match for each career
        for career, pattern in self.career_patterns.items():
            # STRICT PRE-FILTERING: Block careers that require subjects student doesn't have
            if pattern['subjects'] != ['Any']:
                career_subjects_lower = [s.lower() for s in pattern['subjects']]
                
                # Check if career requires medical subjects
                requires_medical = any(subj in career_subjects_lower for subj in medical_subjects)
                # Check if career requires tech subjects
                requires_tech = any(subj in career_subjects_lower for subj in tech_subjects)
                # Check if career requires commerce subjects
                requires_commerce = any(subj in career_subjects_lower for subj in commerce_subjects)
                
                # HARD BLOCK: If career requires subjects student doesn't have, score = 0
                if requires_medical and not has_biology:
                    logger.debug(f"❌ BLOCKED: {career} (requires Biology, student doesn't have)")
                    scores[career] = 0
                    continue
                
                if requires_tech and not has_tech and not has_math:
                    logger.debug(f"❌ BLOCKED: {career} (requires Tech/CS, student doesn't have)")
                    scores[career] = 0
                    continue
                
                if requires_commerce and not has_commerce:
                    # Only block if it's strictly commerce career (not if it's "Any" stream)
                    if pattern['stream'] == 'Commerce':
                        logger.debug(f"❌ BLOCKED: {career} (requires Commerce, student doesn't have)")
                        scores[career] = 0
                        continue
                
                # REVERSE BLOCK: Student has subjects career doesn't need
                if has_biology and requires_tech and not requires_medical:
                    logger.debug(f"❌ BLOCKED: {career} (Biology student, tech career)")
                    scores[career] = 0
                    continue
                
                if has_commerce and (requires_medical or (requires_tech and not has_math)):
                    logger.debug(f"❌ BLOCKED: {career} (Commerce student, medical/tech career)")
                    scores[career] = 0
                    continue
            
            # If not blocked, calculate score normally
            score = pattern['match_base']
            
            # Subject matching (40 points)
            subject_matches = 0
            if pattern['subjects'] != ['Any']:
                for subj in subjects:
                    for pattern_subj in pattern['subjects']:
                        if pattern_subj.lower() in subj or subj in pattern_subj.lower():
                            subject_matches += 1
                            break
                
                # Heavy weight for subject match (20 points per match, max 40)
                score += min(subject_matches * 20, 40)
            
            # Keyword matching in passion text (25 points)
            keyword_matches = sum(1 for keyword in pattern['keywords'] if keyword in passion_text)
            score += min(keyword_matches * 2.5, 25)
            
            # Trait matching (15 points)
            trait_matches = sum(1 for trait in traits if any(pt.lower() in trait for pt in pattern['traits']))
            score += min(trait_matches * 5, 15)
            
            # Hobby relevance (10 points)
            hobby_matches = sum(1 for hobby in hobbies if any(keyword in hobby for keyword in pattern['keywords']))
            score += min(hobby_matches * 5, 10)
            
            # Stream matching (10 points bonus)
            if pattern['stream'] == 'Any' or pattern['stream'] == stream:
                score += 10
            
            # Ensure minimum 0, maximum 100
            scores[career] = max(0, min(score, 100))
            
            if score > 50:
                logger.debug(f"✅ {career}: {score} points (subj:{subject_matches}, keywords:{keyword_matches})")
        
        # Filter out careers with 0 score
        scores = {k: v for k, v in scores.items() if v > 0}
        
        # Sort and return top k
        sorted_careers = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        logger.info(f"🎯 Top {min(top_k, len(sorted_careers))} careers: {[(c, f'{s:.0f}') for c, s in sorted_careers[:top_k]]}")
        
        return [(career, score) for career, score in sorted_careers[:top_k]]
    
    def analyze_emotion(self, text: str) -> Dict[str, Any]:
        """
        Simple emotion analysis using keyword matching
        """
        if not text:
            return {
                'dominant_emotion': 'neutral',
                'confidence': 0.5,
                'enthusiasm_score': 5.0,
                'all_emotions': {}
            }
        
        text_lower = text.lower()
        emotion_scores = {}
        
        # Calculate scores for each emotion
        for emotion, keywords in self.emotion_keywords.items():
            matches = sum(1 for keyword in keywords if keyword in text_lower)
            emotion_scores[emotion] = matches / len(keywords) if keywords else 0
        
        # Find dominant emotion
        if emotion_scores:
            dominant = max(emotion_scores.items(), key=lambda x: x[1])
            dominant_emotion = dominant[0]
            confidence = min(dominant[1] * 2, 1.0)
        else:
            dominant_emotion = 'neutral'
            confidence = 0.5
        
        # Calculate enthusiasm score (1-10)
        enthusiasm = (
            emotion_scores.get('joy', 0) * 10 +
            emotion_scores.get('confidence', 0) * 8 +
            emotion_scores.get('determination', 0) * 7 -
            emotion_scores.get('fear', 0) * 5
        )
        enthusiasm_score = max(1, min(10, enthusiasm + 5))
        
        return {
            'dominant_emotion': dominant_emotion,
            'confidence': confidence,
            'enthusiasm_score': enthusiasm_score,
            'all_emotions': emotion_scores
        }
    
    def predict_satisfaction(self, profile: Dict[str, Any], career: str) -> float:
        """
        Predict career satisfaction (1-10) based on profile and career match
        """
        # Get career match score
        matches = self.predict_careers(profile, top_k=10)
        career_scores = dict(matches)
        
        match_score = career_scores.get(career, 60) / 100.0
        
        # Analyze passion
        emotion_data = self.analyze_emotion(profile.get('openText', ''))
        enthusiasm = emotion_data['enthusiasm_score'] / 10.0
        
        # Calculate satisfaction (weighted average)
        satisfaction = (match_score * 0.7 + enthusiasm * 0.3) * 10
        
        return max(1.0, min(10.0, satisfaction))


# Singleton instance
_simple_predictor = None

def get_simple_predictor() -> SimpleCareerPredictor:
    """Get or create simple predictor instance"""
    global _simple_predictor
    if _simple_predictor is None:
        _simple_predictor = SimpleCareerPredictor()
    return _simple_predictor

