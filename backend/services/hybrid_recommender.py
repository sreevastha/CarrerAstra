"""
Hybrid Recommendation System
Combines ML models + HuggingFace + Gemini for optimal recommendations
"""

import logging
from typing import Dict, List, Any
import numpy as np

from .ml_models import CareerMLModels
from .gemini_service import GeminiService

logger = logging.getLogger(__name__)


class HybridRecommender:
    """Hybrid career recommendation system"""
    
    def __init__(self):
        """Initialize hybrid recommender"""
        self.ml_models = CareerMLModels()
        self.gemini_service = GeminiService()
        logger.info("Hybrid Recommender initialized")
    
    def generate_recommendations(
        self,
        profile: Dict[str, Any],
        answers: List[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Generate career recommendations using hybrid approach
        
        Workflow:
        1. ML Model predictions (70% weight)
        2. Emotion analysis from passion text
        3. Gemini enhancement (30% weight)
        4. Ensemble and ranking
        """
        try:
            logger.info(f"Generating hybrid recommendations for {profile.get('name')}")
            
            # Stage 1: ML-based predictions
            ml_scores = self._get_ml_predictions(profile)
            
            # Stage 2: NLP analysis on passion text
            emotion_data = self._analyze_passion_text(profile.get('openText', ''))
            
            # Stage 3: Gemini enhancement
            gemini_recommendations = self.gemini_service.generate_career_recommendations(
                profile, answers or []
            )
            
            # Stage 4: Hybrid combination
            final_recommendations = self._combine_recommendations(
                ml_scores,
                emotion_data,
                gemini_recommendations,
                profile
            )
            
            logger.info(f"Generated {len(final_recommendations)} hybrid recommendations")
            return final_recommendations
        
        except Exception as e:
            logger.error(f"Hybrid recommendation error: {e}", exc_info=True)
            # Fallback to Gemini only
            return self.gemini_service.generate_career_recommendations(profile, answers or [])
    
    def _get_ml_predictions(self, profile: Dict[str, Any]) -> Dict[str, float]:
        """Get predictions from custom ML models"""
        career_matches = self.ml_models.predict_career_match(profile, top_k=10)
        satisfaction_score = self.ml_models.predict_satisfaction(profile)
        
        # Convert to dictionary
        ml_scores = {career: score for career, score in career_matches}
        
        # Add satisfaction as a factor
        for career in ml_scores:
            ml_scores[career] *= (satisfaction_score / 10.0)  # Normalize
        
        logger.info(f"ML predictions: {len(ml_scores)} careers scored")
        return ml_scores
    
    def _analyze_passion_text(self, text: str) -> Dict[str, Any]:
        """Analyze emotion and sentiment in passion text"""
        if not text:
            return {
                'emotion': 'neutral',
                'confidence': 0.5,
                'enthusiasm_score': 5.0
            }
        
        emotion_result = self.ml_models.analyze_emotion(text)
        
        # Calculate enthusiasm score from emotions
        positive_emotions = ['joy', 'surprise', 'love']
        enthusiasm_score = sum(
            emotion_result.get('all_emotions', {}).get(e, 0) * 10
            for e in positive_emotions
        )
        
        return {
            'emotion': emotion_result['dominant_emotion'],
            'confidence': emotion_result['confidence'],
            'enthusiasm_score': max(1, min(10, enthusiasm_score)),
            'all_emotions': emotion_result.get('all_emotions', {})
        }
    
    def _combine_recommendations(
        self,
        ml_scores: Dict[str, float],
        emotion_data: Dict[str, Any],
        gemini_recommendations: List[Dict[str, Any]],
        profile: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Combine ML and Gemini recommendations with intelligent weighting
        
        Formula:
        Final Score = 0.7 * ML_Score + 0.2 * Gemini_Score + 0.1 * Emotion_Score
        """
        # Create a dictionary to accumulate scores
        career_scores = {}
        career_data = {}
        
        # Add ML predictions (70% weight)
        for career, ml_score in ml_scores.items():
            # Normalize ml_score from 0-100 to 0-1
            normalized_score = ml_score / 100.0
            career_scores[career] = normalized_score * 0.7
            career_data[career] = {'source': 'ml', 'ml_confidence': ml_score}
        
        # Add Gemini recommendations (20% weight)
        for gem_rec in gemini_recommendations:
            career_title = gem_rec.get('title', '')
            gemini_score = gem_rec.get('matchScore', 70) / 100.0
            
            if career_title in career_scores:
                career_scores[career_title] += gemini_score * 0.2
                career_data[career_title]['gemini_data'] = gem_rec
            else:
                career_scores[career_title] = gemini_score * 0.2
                career_data[career_title] = {
                    'source': 'gemini',
                    'gemini_data': gem_rec
                }
        
        # Add emotion boost (10% weight)
        enthusiasm_factor = emotion_data['enthusiasm_score'] / 10.0
        for career in career_scores:
            career_scores[career] += enthusiasm_factor * 0.1
        
        # VALIDATION: Filter out careers that don't match student's subject profile
        logger.info(f"🔍 Pre-validation: {len(career_scores)} careers scored")
        validated_scores = self._validate_career_subject_match(career_scores, profile)
        logger.info(f"✅ Post-validation: {len(validated_scores)} careers passed")
        
        # Rank and select top 3
        sorted_careers = sorted(validated_scores.items(), key=lambda x: x[1], reverse=True)[:3]
        
        # Build final recommendations
        final_recommendations = []
        for rank, (career_title, final_score) in enumerate(sorted_careers, 1):
            data = career_data[career_title]
            
            # Ensure realistic match score (cap at 95%, minimum 60%)
            match_percentage = min(95, max(60, int(final_score * 100)))
            
            # Use Gemini data if available, otherwise create from ML
            if 'gemini_data' in data:
                recommendation = data['gemini_data'].copy()
                # Update match score with hybrid score (realistic range)
                recommendation['matchScore'] = match_percentage
                recommendation['id'] = f"rec{rank}"
                recommendation['hybrid_confidence'] = final_score
                recommendation['ml_component'] = data.get('ml_confidence', 0)
            else:
                # Generate from ML data
                recommendation = self._create_ml_recommendation(
                    career_title,
                    final_score,
                    profile,
                    rank,
                    match_percentage
                )
            
            # Add emotion analysis
            recommendation['emotion_analysis'] = emotion_data
            
            final_recommendations.append(recommendation)
        
        return final_recommendations
    
    def _validate_career_subject_match(self, career_scores: Dict[str, float], profile: Dict[str, Any]) -> Dict[str, float]:
        """
        Validate that recommended careers match student's subject profile
        Remove careers that are fundamentally incompatible
        """
        subjects = [s.lower() for s in profile.get('favoriteSubjects', [])]
        
        # Define subject categories
        medical_subjects = ['biology', 'chemistry', 'zoology', 'botany', 'biochemistry']
        tech_subjects = ['computer science', 'computer basics', 'it basics', 'information technology']
        commerce_subjects = ['accountancy', 'economics', 'business studies', 'commerce', 'finance']
        
        has_biology = any(subj in subjects for subj in medical_subjects)
        has_tech = any(subj in subjects for subj in tech_subjects)
        has_commerce = any(subj in subjects for subj in commerce_subjects)
        
        # Define career categories (careers that REQUIRE specific subjects)
        strict_medical_careers = ['Doctor', 'Nurse', 'Pharmacist', 'Veterinarian', 'Biomedical Scientist', 'MBBS', 'BDS', 'BAMS']
        strict_commerce_careers = ['Chartered Accountant', 'CA', 'Company Secretary', 'Investment Banker', 'Financial Analyst']
        strict_tech_careers = ['Software Developer', 'Data Scientist', 'Software Engineer', 'AI Engineer', 'Cybersecurity']
        
        validated = {}
        for career, score in career_scores.items():
            # Check if career is in a strict category
            is_medical = any(med in career for med in strict_medical_careers)
            is_commerce = any(com in career for com in strict_commerce_careers)
            is_tech = any(tech in career for tech in strict_tech_careers)
            
            # Validation rules
            if is_medical and not has_biology:
                logger.warning(f"❌ REJECTED: {career} (Medical career but student doesn't have Biology)")
                continue
            
            if is_commerce and not has_commerce:
                logger.warning(f"❌ REJECTED: {career} (Commerce career but student doesn't have Commerce subjects)")
                continue
            
            if is_tech and not has_tech:
                # Allow if student has math (common for engineering)
                if 'mathematics' not in subjects and 'math' not in subjects:
                    logger.warning(f"❌ REJECTED: {career} (Tech career but student doesn't have CS/Math)")
                    continue
            
            # Reverse check: Biology student shouldn't get pure tech careers
            if has_biology and not has_tech and is_tech:
                logger.warning(f"❌ REJECTED: {career} (Biology student getting tech career)")
                continue
            
            # Commerce student shouldn't get medical/pure tech careers
            if has_commerce and not has_biology and is_medical:
                logger.warning(f"❌ REJECTED: {career} (Commerce student getting medical career)")
                continue
            
            # Passed validation
            validated[career] = score
        
        return validated
    
    def _create_ml_recommendation(
        self,
        career_title: str,
        score: float,
        profile: Dict[str, Any],
        rank: int,
        match_percentage: int = None
    ) -> Dict[str, Any]:
        """Create recommendation structure from ML prediction"""
        # Use provided match percentage or calculate with cap
        if match_percentage is None:
            match_percentage = min(95, max(60, int(score * 100)))
        
        # Basic career mapping
        career_info = {
            'Engineering': {
                'stream': 'Science',
                'degrees': ['B.Tech', 'B.E.', 'Diploma'],
                'jobs': ['Engineer', 'Developer', 'Researcher']
            },
            'Doctor': {
                'stream': 'Science',
                'degrees': ['MBBS', 'BDS', 'BAMS'],
                'jobs': ['Physician', 'Surgeon', 'General Practitioner']
            },
            'Civil Services': {
                'stream': 'Any',
                'degrees': ['Any Bachelor Degree', 'UPSC Preparation'],
                'jobs': ['IAS', 'IPS', 'Administrative Officer']
            },
            # Add more mappings as needed
        }
        
        info = career_info.get(career_title, {
            'stream': profile.get('stream', 'Any'),
            'degrees': [f"Related to {career_title}"],
            'jobs': [career_title]
        })
        
        return {
            'id': f"rec{rank}",
            'title': career_title,
            'matchScore': match_percentage,
            'description': f"AI-predicted career path based on your profile",
            'requiredStream': info['stream'],
            'degreePaths': info['degrees'],
            'jobRoles': info['jobs'],
            'outlook': 'Predicted based on similar successful students',
            'rationale': f"ML model confidence: {match_percentage}%. Matched with similar profiles.",
            'dayInTheLife': {
                'morning': 'Professional activities',
                'afternoon': 'Core work responsibilities',
                'evening': 'Skill development and planning',
                'workLifeBalance': '7/10'
            },
            'realityCheck': {
                'pros': ['Good career prospects', 'Matches your profile'],
                'cons': ['Requires dedication', 'Competitive field']
            },
            'skillGap': ['Domain-specific skills', 'Practical experience'],
            'hybrid_confidence': score,
            'ml_based': True
        }
    
    def get_system_info(self) -> Dict[str, Any]:
        """Get information about the hybrid system"""
        return {
            'ml_stats': self.ml_models.get_model_stats(),
            'gemini_available': True,
            'hybrid_algorithm': 'Weighted Ensemble (ML: 70%, Gemini: 20%, Emotion: 10%)'
        }


