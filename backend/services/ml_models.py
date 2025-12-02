"""
Machine Learning Models for CareerAstra
Combines HuggingFace models with custom ML for career prediction
"""

import os
import json
import logging
import numpy as np
import pandas as pd
from typing import Dict, List, Any, Tuple
import pickle

logger = logging.getLogger(__name__)

# Check if transformers is available
try:
    from transformers import pipeline, AutoTokenizer, AutoModel
    import torch
    HF_AVAILABLE = True
except ImportError:
    logger.warning("HuggingFace transformers not available. Install with: pip install transformers torch")
    HF_AVAILABLE = False

# Check if sklearn is available
try:
    from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
    from sklearn.preprocessing import LabelEncoder
    from sklearn.model_selection import train_test_split
    SKLEARN_AVAILABLE = True
except ImportError:
    logger.warning("Scikit-learn not available. Install with: pip install scikit-learn")
    SKLEARN_AVAILABLE = False


class CareerMLModels:
    """Machine Learning models for career prediction and analysis"""
    
    def __init__(self, dataset_path: str = None):
        """Initialize ML models"""
        self.dataset_path = dataset_path or os.path.join(os.path.dirname(__file__), '..', 'data', 'students_dataset.csv')
        self.models_loaded = False
        self.hf_models_loaded = False
        
        # Initialize HuggingFace models if available
        if HF_AVAILABLE:
            self._initialize_hf_models()
        else:
            logger.info("Using simple ML models (HuggingFace not available)")
        
        # Load dataset and train models if available
        if SKLEARN_AVAILABLE and os.path.exists(self.dataset_path):
            self._load_dataset()
            self._train_models()
        else:
            logger.info("Scikit-learn models will use fallback predictions")
        
        logger.info("CareerMLModels initialized")
    
    def _initialize_hf_models(self):
        """Initialize HuggingFace models for NLP tasks"""
        try:
            logger.info("Loading HuggingFace models...")
            
            # Emotion detection model
            self.emotion_analyzer = pipeline(
                "text-classification",
                model="j-hartmann/emotion-english-distilroberta-base",
                top_k=None
            )
            
            # Sentence embeddings for semantic similarity
            self.tokenizer = AutoTokenizer.from_pretrained(
                "sentence-transformers/all-MiniLM-L6-v2"
            )
            self.embedding_model = AutoModel.from_pretrained(
                "sentence-transformers/all-MiniLM-L6-v2"
            )
            
            logger.info("✓ HuggingFace models loaded successfully")
            self.hf_models_loaded = True
        except Exception as e:
            logger.error(f"Error loading HuggingFace models: {e}")
            self.hf_models_loaded = False
    
    def _load_dataset(self):
        """Load and prepare the dataset"""
        try:
            logger.info(f"Loading dataset from {self.dataset_path}")
            self.df = pd.read_csv(self.dataset_path)
            logger.info(f"✓ Dataset loaded: {len(self.df)} rows, {len(self.df.columns)} columns")
        except Exception as e:
            logger.error(f"Error loading dataset: {e}")
            self.df = None
    
    def _train_models(self):
        """Train custom ML models on the dataset"""
        if self.df is None or len(self.df) < 50:
            logger.warning("Insufficient data for training models")
            return
        
        try:
            logger.info("Training ML models...")
            
            # Prepare features
            self._prepare_features()
            
            # Train career satisfaction predictor
            self._train_satisfaction_model()
            
            # Train career matcher
            self._train_career_matcher()
            
            self.models_loaded = True
            logger.info("✓ All ML models trained successfully")
        except Exception as e:
            logger.error(f"Error training models: {e}")
            self.models_loaded = False
    
    def _prepare_features(self):
        """Prepare features for ML models"""
        # Encode categorical variables
        self.le_stream = LabelEncoder()
        self.le_gender = LabelEncoder()
        self.le_location = LabelEncoder()
        self.le_learning = LabelEncoder()
        
        self.df['stream_encoded'] = self.le_stream.fit_transform(self.df['stream'])
        self.df['gender_encoded'] = self.le_gender.fit_transform(self.df['gender'])
        self.df['location_encoded'] = self.le_location.fit_transform(self.df['location_type'])
        self.df['learning_encoded'] = self.le_learning.fit_transform(self.df['learning_style'])
        
        # Extract interest scores
        self.df['tech_interest'] = self.df['interests_score'].apply(
            lambda x: json.loads(x.replace('""', '"')).get('tech', 0) if pd.notna(x) else 0
        )
        self.df['social_interest'] = self.df['interests_score'].apply(
            lambda x: json.loads(x.replace('""', '"')).get('social', 0) if pd.notna(x) else 0
        )
        self.df['creative_interest'] = self.df['interests_score'].apply(
            lambda x: json.loads(x.replace('""', '"')).get('creative', 0) if pd.notna(x) else 0
        )
    
    def _train_satisfaction_model(self):
        """Train model to predict career satisfaction"""
        # Select features
        features = [
            'stream_encoded', 'gender_encoded', 'location_encoded', 'learning_encoded',
            'marks_percentage', 'family_income', 'career_awareness',
            'tech_interest', 'social_interest', 'creative_interest'
        ]
        
        # Filter students with career data
        train_df = self.df[self.df['career_stage'].isin(['Employed', 'Higher Studies'])].copy()
        
        if len(train_df) < 20:
            logger.warning("Insufficient data for satisfaction model")
            return
        
        X = train_df[features].fillna(0)
        y = train_df['career_satisfaction']
        
        # Train Random Forest Regressor
        self.satisfaction_model = RandomForestRegressor(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.satisfaction_model.fit(X, y)
        
        # Feature importance
        self.satisfaction_features = features
        self.satisfaction_importance = dict(zip(features, self.satisfaction_model.feature_importances_))
        
        logger.info("✓ Satisfaction model trained")
    
    def _train_career_matcher(self):
        """Train model to match students to careers"""
        features = [
            'stream_encoded', 'gender_encoded', 'location_encoded', 'learning_encoded',
            'marks_percentage', 'family_income', 'career_awareness',
            'tech_interest', 'social_interest', 'creative_interest'
        ]
        
        # Encode career labels
        self.le_career = LabelEncoder()
        self.df['career_encoded'] = self.le_career.fit_transform(self.df['career_chosen'])
        
        X = self.df[features].fillna(0)
        y = self.df['career_encoded']
        
        # Train Random Forest Classifier
        self.career_matcher = RandomForestClassifier(
            n_estimators=100,
            max_depth=15,
            random_state=42
        )
        self.career_matcher.fit(X, y)
        
        self.matcher_features = features
        
        logger.info("✓ Career matcher trained")
    
    def analyze_emotion(self, text: str) -> Dict[str, Any]:
        """
        Analyze emotions in student's passion text
        Returns dominant emotion and confidence scores
        """
        if not text:
            return {
                'dominant_emotion': 'neutral',
                'confidence': 0.5,
                'all_emotions': {}
            }
        
        # Try HuggingFace if available
        if HF_AVAILABLE and self.hf_models_loaded:
            try:
                results = self.emotion_analyzer(text)[0]
                emotions = {item['label']: item['score'] for item in results}
                dominant = max(emotions.items(), key=lambda x: x[1])
                
                return {
                    'dominant_emotion': dominant[0],
                    'confidence': dominant[1],
                    'all_emotions': emotions
                }
            except Exception as e:
                logger.error(f"Emotion analysis error: {e}")
        
        # Fallback to simple emotion analysis
        from .simple_ml_model import get_simple_predictor
        predictor = get_simple_predictor()
        return predictor.analyze_emotion(text)
    
    def get_text_embedding(self, text: str) -> np.ndarray:
        """Get semantic embedding for text"""
        if not HF_AVAILABLE or not self.hf_models_loaded:
            return np.zeros(384)
        
        try:
            inputs = self.tokenizer(text, return_tensors="pt", truncation=True, max_length=512)
            with torch.no_grad():
                outputs = self.embedding_model(**inputs)
            
            # Mean pooling
            embeddings = outputs.last_hidden_state.mean(dim=1)
            return embeddings.numpy()[0]
        except Exception as e:
            logger.error(f"Embedding error: {e}")
            return np.zeros(384)
    
    def predict_satisfaction(self, profile: Dict[str, Any], career: str = None) -> float:
        """Predict career satisfaction for a given profile"""
        # Try sklearn model first
        if self.models_loaded and hasattr(self, 'satisfaction_model'):
            try:
                features = {
                    'stream_encoded': self._encode_stream(profile.get('stream', 'Science')),
                    'gender_encoded': self._encode_gender(profile.get('gender', 'M')),
                    'location_encoded': self._encode_location(profile.get('location_type', 'Urban')),
                    'learning_encoded': self._encode_learning(profile.get('learning_style', 'Visual')),
                    'marks_percentage': profile.get('marks', 75),
                    'family_income': profile.get('income', 200000),
                    'career_awareness': profile.get('career_awareness', 3),
                    'tech_interest': profile.get('interests', {}).get('tech', 5),
                    'social_interest': profile.get('interests', {}).get('social', 5),
                    'creative_interest': profile.get('interests', {}).get('creative', 5),
                }
                
                X = pd.DataFrame([features])[self.satisfaction_features]
                prediction = self.satisfaction_model.predict(X)[0]
                
                return max(1.0, min(10.0, prediction))
            except Exception as e:
                logger.error(f"Satisfaction prediction error: {e}")
        
        # Fallback to simple predictor
        from .simple_ml_model import get_simple_predictor
        predictor = get_simple_predictor()
        return predictor.predict_satisfaction(profile, career or 'Engineering')
    
    def predict_career_match(self, profile: Dict[str, Any], top_k: int = 5) -> List[Tuple[str, float]]:
        """Predict top matching careers for a profile"""
        # Try sklearn models first
        if self.models_loaded and hasattr(self, 'career_matcher'):
            try:
                features = {
                    'stream_encoded': self._encode_stream(profile.get('stream', 'Science')),
                    'gender_encoded': self._encode_gender(profile.get('gender', 'M')),
                    'location_encoded': self._encode_location(profile.get('location_type', 'Urban')),
                    'learning_encoded': self._encode_learning(profile.get('learning_style', 'Visual')),
                    'marks_percentage': profile.get('marks', 75),
                    'family_income': profile.get('income', 200000),
                    'career_awareness': profile.get('career_awareness', 3),
                    'tech_interest': profile.get('interests', {}).get('tech', 5),
                    'social_interest': profile.get('interests', {}).get('social', 5),
                    'creative_interest': profile.get('interests', {}).get('creative', 5),
                }
                
                X = pd.DataFrame([features])[self.matcher_features]
                probabilities = self.career_matcher.predict_proba(X)[0]
                
                # Get top k careers
                top_indices = np.argsort(probabilities)[-top_k:][::-1]
                results = [
                    (self.le_career.inverse_transform([idx])[0], probabilities[idx])
                    for idx in top_indices
                ]
                
                return results
            except Exception as e:
                logger.error(f"Career matching error: {e}")
        
        # Fallback to simple predictor
        from .simple_ml_model import get_simple_predictor
        predictor = get_simple_predictor()
        return predictor.predict_careers(profile, top_k)
    
    def _encode_stream(self, stream: str) -> int:
        """Encode stream to numerical value"""
        try:
            return self.le_stream.transform([stream])[0]
        except:
            return 0
    
    def _encode_gender(self, gender: str) -> int:
        """Encode gender to numerical value"""
        try:
            return self.le_gender.transform([gender])[0]
        except:
            return 0
    
    def _encode_location(self, location: str) -> int:
        """Encode location to numerical value"""
        try:
            return self.le_location.transform([location])[0]
        except:
            return 0
    
    def _encode_learning(self, learning: str) -> int:
        """Encode learning style to numerical value"""
        try:
            return self.le_learning.transform([learning])[0]
        except:
            return 0
    
    def get_model_stats(self) -> Dict[str, Any]:
        """Get statistics about loaded models"""
        return {
            'hf_models_loaded': self.hf_models_loaded if HF_AVAILABLE else False,
            'custom_models_loaded': self.models_loaded,
            'dataset_size': len(self.df) if self.df is not None else 0,
            'sklearn_available': SKLEARN_AVAILABLE,
            'hf_available': HF_AVAILABLE
        }

