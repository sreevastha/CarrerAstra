"""
Gemini AI Service
Handles all interactions with Google's Gemini API for career recommendations
"""

import os
import json
import logging
import time
from typing import List, Dict, Any
import google.generativeai as genai

logger = logging.getLogger(__name__)


class GeminiService:
    """Service class for Gemini AI integration"""
    
    def __init__(self):
        """Initialize Gemini service with API key"""
        api_key = os.getenv('GEMINI_API_KEY')
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")
        
        genai.configure(api_key=api_key)
        # Using gemini-2.5-flash-lite (fastest, most cost-effective)
        self.model = genai.GenerativeModel('gemini-2.5-flash-lite')
        
        # ALWAYS USE GEMINI FOR QUESTIONS NOW (user wants AI-generated!)
        self.use_gemini_for_questions = True  # FORCED ON
        self.question_cache = {}  # Cache generated questions
        
        logger.info(f"Gemini service initialized (ALWAYS using AI for questions)")
    
    def _get_profile_hash(self, profile: Dict[str, Any]) -> str:
        """Generate a hash key for caching based on profile"""
        key_parts = [
            profile.get('grade', ''),
            profile.get('currentStream', profile.get('stream', '')),
            ','.join(sorted(profile.get('favoriteSubjects', []))),
            ','.join(sorted(profile.get('hobbies', [])))
        ]
        return '|'.join(key_parts)
    
    def generate_question_set(self, profile: Dict[str, Any], set_number: int = 1, previous_answers: List[Dict] = None) -> List[Dict[str, Any]]:
        """Generate a single set of 2 questions (progressive testing)"""
        if previous_answers is None:
            previous_answers = []
        
        # Determine focus area based on set number
        set_focuses = {
            1: "Basic thinking style and problem-solving approach",
            2: "Hidden talents and unconventional abilities",
            3: "Team dynamics and interpersonal skills",
            4: "Motivation and values under pressure",
            5: "Deep cognitive profiling and career alignment"
        }
        
        focus = set_focuses.get(set_number, "General assessment")
        
        # Build context from previous answers
        context = ""
        if previous_answers:
            context = f"\n\nPrevious answers context:\n"
            for ans in previous_answers:
                context += f"- Q: {ans.get('question', 'N/A')[:60]}... A: {ans.get('answer', 'N/A')[:40]}...\n"
        
        prompt = f"""Generate exactly 2 situational career assessment questions for Indian student.
Profile: Grade {profile.get('grade')}, Subjects: {', '.join(profile.get('favoriteSubjects', []))}, Stream: {profile.get('currentStream', 'Not specified')}
{context}
Focus Area: {focus}

Return JSON with 2 questions:
{{"questions": [{{"id": "q{set_number*2-1}", "text": "...", "options": ["A", "B", "C", "D"], "traitMeasured": "...", "type": "single_choice"}}, {{"id": "q{set_number*2}", "text": "...", "options": ["A", "B", "C", "D"], "traitMeasured": "...", "type": "single_choice"}}]}}

ONLY JSON, no markdown."""
        
        if not self.use_gemini_for_questions:
            logger.info("Gemini disabled, using fallback set")
            return self._get_fallback_question_set(profile, set_number)
        
        try:
            logger.info(f"Calling Gemini API for Set {set_number} (2 questions)...")
            start_time = time.time()
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=0.7,
                    top_p=0.9,
                    max_output_tokens=800,  # Only 2 questions = smaller response
                ),
                request_options={'timeout': 10}
            )
            
            elapsed = time.time() - start_time
            logger.info(f"Gemini API responded in {elapsed:.2f}s for Set {set_number}")
            
            # Parse JSON
            response_text = response.text.strip()
            if response_text.startswith('```'):
                parts = response_text.split('```')
                if len(parts) >= 2:
                    response_text = parts[1]
                    if response_text.startswith('json'):
                        response_text = response_text[4:].strip()
            
            data = json.loads(response_text)
            questions = data.get('questions', [])
            
            if len(questions) >= 2:
                logger.info(f"Successfully generated Set {set_number} with {len(questions)} questions")
                return questions[:2]  # Return exactly 2
            else:
                logger.warning(f"Gemini returned only {len(questions)} questions, using fallback")
                return self._get_fallback_question_set(profile, set_number)
                
        except Exception as e:
            logger.error(f"Error generating Set {set_number}: {str(e)[:100]}")
            return self._get_fallback_question_set(profile, set_number)
    
    def _get_fallback_question_set(self, profile: Dict[str, Any], set_number: int) -> List[Dict[str, Any]]:
        """Get 2 questions for a specific set (fallback)"""
        all_questions = self._get_fallback_questions(profile)
        start_idx = (set_number - 1) * 2
        end_idx = start_idx + 2
        return all_questions[start_idx:end_idx] if start_idx < len(all_questions) else all_questions[:2]

    def generate_cognitive_summary(self, profile: Dict[str, Any], all_answers: List[Dict]) -> Dict[str, Any]:
        """Generate a comprehensive cognitive profile summary from all test answers"""
        
        # Build answer context
        answer_summary = "\n".join([
            f"Q: {ans.get('question', 'N/A')[:80]}...\nA: {ans.get('answer', 'N/A')}\nTrait: {ans.get('trait', 'N/A')}\n"
            for ans in all_answers
        ])
        
        prompt = f"""You are Dr. Maya Patel, Cognitive Psychology PhD from Stanford, analyzing a student's thinking patterns.

STUDENT DATA:
- Grade {profile.get('grade')}, Subjects: {', '.join(profile.get('favoriteSubjects', []))}, Stream: {profile.get('currentStream', 'Not specified')}

COMPLETE ASSESSMENT RESPONSES:
{answer_summary}

ANALYSIS FRAMEWORK:
1. **Thinking Style**: How does this student process information?
   - Analytical (logic-driven, systematic)
   - Creative (idea-generation, lateral thinking)
   - Practical (hands-on, action-oriented)
   - Social (people-focused, empathetic)

2. **Hidden Talents**: What abilities emerged that they might not be aware of?
   - Look for patterns across multiple answers
   - Identify contradictions that reveal depth
   - Note unique combinations of traits

3. **Motivation Drivers**: What truly energizes them?
   - Intrinsic vs extrinsic motivation
   - Values revealed through choices
   - Long-term vs short-term thinking

4. **Cognitive Strengths**: What are their mental processing advantages?
   - Pattern recognition
   - Problem decomposition
   - Emotional intelligence
   - Strategic thinking
   - Detail orientation

5. **Career Fit**: What work environments would they thrive in?
   - Consider pace (fast vs methodical)
   - Autonomy vs collaboration preference
   - Structure vs flexibility needs

Return ONLY this JSON (be specific and insightful):
{{
  "thinkingStyle": "Specific style + brief evidence from answers",
  "hiddenTalents": ["Specific talent with context", "Another talent", "Third talent"],
  "motivationDrivers": ["Specific driver from answers", "Another driver"],
  "cognitiveStrengths": ["Specific strength", "Another strength", "Third strength"],
  "careerFitSummary": "2-3 sentences describing ideal work environment based on analysis"
}}

ONLY JSON."""
        
        try:
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=0.7,
                    top_p=0.9,
                    max_output_tokens=600,
                ),
                request_options={'timeout': 10}
            )
            
            response_text = response.text.strip()
            if response_text.startswith('```'):
                parts = response_text.split('```')
                if len(parts) >= 2:
                    response_text = parts[1]
                    if response_text.startswith('json'):
                        response_text = response_text[4:].strip()
            
            data = json.loads(response_text)
            logger.info("Successfully generated cognitive summary")
            return data
            
        except Exception as e:
            logger.error(f"Error generating cognitive summary: {str(e)[:100]}")
            # Fallback summary
            return {
                "thinkingStyle": "Balanced multi-dimensional thinker",
                "hiddenTalents": ["Adaptability", "Quick learning", "Problem-solving"],
                "motivationDrivers": ["Personal growth", "Making an impact"],
                "cognitiveStrengths": ["Strong analytical skills", "Creative thinking", "Attention to detail"],
                "areasForGrowth": ["Time management", "Public speaking"],
                "careerFitSummary": "Well-suited for careers that combine analytical thinking with creative problem-solving. Best in environments offering continuous learning and growth opportunities."
            }

    def generate_dynamic_questions(self, profile: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Generate dynamic assessment questions based on user profile
        
        COST OPTIMIZATION:
        - By default, uses intelligent fallback questions (no API cost)
        - Only uses Gemini API if explicitly enabled (set USE_GEMINI_FOR_QUESTIONS=true in .env)
        - Caches results to avoid duplicate API calls
        
        Args:
            profile: User profile dictionary with keys:
                - name, grade, favoriteSubjects, hobbies, superpowers, openText
        
        Returns:
            List of question dictionaries
        """
        # ALWAYS use Gemini now (user wants AI-generated questions!)
        # No longer checking use_gemini_for_questions flag
        
        # COST SAVING: Check cache first
        cache_key = self._get_profile_hash(profile)
        if cache_key in self.question_cache:
            logger.info("Returning cached questions (no API call)")
            return self.question_cache[cache_key]
        
        try:
            prompt = f"""Create 8 career assessment questions for Indian student. Grade: {profile.get('grade')}, Subjects: {', '.join(profile.get('favoriteSubjects', []))}, Stream: {profile.get('currentStream', 'Not specified')}

Make situational questions revealing thinking style, problem-solving, and career interests.

Return JSON:
{{
  "questions": [
    {{"id": "q1", "text": "Question text", "options": ["A", "B", "C", "D"], "traitMeasured": "Trait", "type": "single_choice"}}
  ]
}}

ONLY valid JSON, no markdown."""
            
            logger.info("Calling Gemini API for question generation...")
            
            # Set a timeout to fail fast if API is slow/rate-limited
            import time
            start_time = time.time()
            
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config=genai.GenerationConfig(
                        temperature=0.9,
                        top_p=0.95,
                        max_output_tokens=2048,
                    ),
                    request_options={'timeout': 10}  # 10 second timeout
                )
                elapsed = time.time() - start_time
                logger.info(f"Gemini API responded in {elapsed:.2f}s")
            except Exception as api_error:
                elapsed = time.time() - start_time
                logger.warning(f"Gemini API failed after {elapsed:.2f}s: {str(api_error)[:100]}")
                raise api_error
            
            logger.info("Received response from Gemini API")
            
            # Parse the response
            response_text = response.text.strip()
            logger.debug(f"Raw response (first 200 chars): {response_text[:200]}")
            
            # Remove markdown code blocks if present
            if response_text.startswith('```'):
                parts = response_text.split('```')
                if len(parts) >= 2:
                    response_text = parts[1]
                    if response_text.startswith('json'):
                        response_text = response_text[4:]
                response_text = response_text.strip()
            
            # Also try to extract JSON if it's embedded in text
            if not response_text.startswith('{'):
                # Try to find JSON in the response
                start = response_text.find('{')
                end = response_text.rfind('}') + 1
                if start != -1 and end > start:
                    response_text = response_text[start:end]
            
            logger.debug(f"Cleaned response (first 200 chars): {response_text[:200]}")
            
            data = json.loads(response_text)
            questions = data.get('questions', [])
            
            if not questions:
                logger.warning("No questions in response, using intelligent fallback")
                return self._get_fallback_questions(profile)
            
            logger.info(f"✓ Successfully generated {len(questions)} AI questions from Gemini")
            logger.info(f"Sample question: {questions[0].get('text', 'N/A')[:100]}...")
            
            # COST SAVING: Cache the result
            self.question_cache[cache_key] = questions
            
            return questions
        
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {str(e)}")
            logger.error(f"Failed to parse: {response_text[:500] if 'response_text' in locals() else 'No response'}")
            return self._get_fallback_questions(profile)
        except Exception as e:
            logger.error(f"Error generating questions: {str(e)}", exc_info=True)
            # Return intelligent fallback questions based on profile
            return self._get_fallback_questions(profile)
    
    def generate_adaptive_followup_questions(
        self,
        profile: Dict[str, Any],
        previous_qa: List[Dict[str, Any]],
        num_questions: int = 3
    ) -> Dict[str, Any]:
        """
        Generate adaptive follow-up questions based on previous answers
        
        Args:
            profile: User profile
            previous_qa: List of previous question-answer pairs
            num_questions: Number of follow-up questions to generate
        
        Returns:
            Dict with questions and cognitive analysis
        """
        try:
            # Format previous Q&A
            qa_text = "\n\n".join([
                f"Q{i+1}: {qa.get('question')}\n"
                f"Trait Tested: {qa.get('traitMeasured', 'Unknown')}\n"
                f"USER ANSWERED: {qa.get('answer')}"
                for i, qa in enumerate(previous_qa[-5:])  # Last 5 Q&A
            ])
            
            prompt = f"""
Act as Dr. Sarah Chen, Expert in Cognitive Psychology & Talent Discovery at MIT Media Lab.

CONTEXT:
You are conducting an adaptive AI interview to discover hidden talents and cognitive patterns.

STUDENT PROFILE:
- Name: {profile.get('name')}
- Subjects: {', '.join(profile.get('favoriteSubjects', []))}
- Interests: {', '.join(profile.get('hobbies', []))}
- Strengths: {', '.join(profile.get('superpowers', []))}

PREVIOUS INTERVIEW RESPONSES:
{qa_text}

🧠 COGNITIVE ANALYSIS TASK:

1. **PATTERN DETECTION**: Analyze their previous answers:
   - What cognitive style emerges? (Analytical, Creative, Practical, Social)
   - Are they risk-takers or cautious planners?
   - Do they think in systems or details?
   - Abstract vs Concrete thinking preference?

2. **HIDDEN TALENT HYPOTHESIS**: Based on their answers:
   - What abilities did they reveal unintentionally?
   - What contradictions or unique combinations appeared?
   - Which talents should we probe deeper?

3. **STRATEGIC FOLLOW-UP**: Now generate {num_questions} NEW questions that:
   - Test the OPPOSITE of what they've shown comfort in (if analytical → test creativity)
   - Dig deeper into emerging patterns (if leadership shown → test different leadership contexts)
   - Reveal meta-cognition (how they learn, adapt, self-reflect)
   - Uncover blind spots or hidden strengths

FOLLOW-UP QUESTION RULES:
- Reference or build upon their previous answers
- Go DEEPER into interesting patterns you detected
- Test their consistency across different scenarios
- Explore contradictions or edge cases
- Move from surface-level to deeper cognitive assessment

Example Adaptive Logic:
- If they chose "collaborate with team" → Ask about solo decision-making
- If they showed logical thinking → Ask about intuitive/creative scenarios
- If they avoided risk → Ask about calculated risk-taking with safety nets
- If they showed empathy → Test boundary-setting and tough decisions

Return ONLY a JSON object:
{{
  "cognitiveProfile": {{
    "dominantStyle": "Primary thinking style detected (Analytical/Creative/Practical/Social)",
    "secondaryTraits": ["Trait 1", "Trait 2"],
    "hiddenTalents": ["Potential hidden talent 1", "Potential hidden talent 2"],
    "thinkingPattern": "Description of how their brain processes information"
  }},
  "questions": [
    {{
      "id": "adaptive_1",
      "text": "Adaptive question that builds on previous answers",
      "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
      "traitMeasured": "Specific trait being explored",
      "type": "single_choice",
      "adaptiveReason": "Why this question follows from their previous answers",
      "talentProbing": "Which hidden talent this aims to uncover"
    }}
  ]
}}
"""
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=0.85,
                    top_p=0.92,
                    max_output_tokens=2048,
                )
            )
            
            response_text = response.text.strip()
            
            # Remove markdown code blocks
            if response_text.startswith('```'):
                response_text = response_text.split('```')[1]
                if response_text.startswith('json'):
                    response_text = response_text[4:]
                response_text = response_text.strip()
            
            data = json.loads(response_text)
            logger.info(f"Generated {len(data.get('questions', []))} adaptive follow-up questions")
            return data
            
        except Exception as e:
            logger.error(f"Error generating adaptive questions: {str(e)}", exc_info=True)
            return {
                "cognitiveProfile": {
                    "dominantStyle": "Mixed",
                    "secondaryTraits": [],
                    "hiddenTalents": [],
                    "thinkingPattern": "Analysis in progress"
                },
                "questions": []
            }
    
    def generate_career_recommendations(
        self, 
        profile: Dict[str, Any], 
        answers: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Generate career recommendations based on profile and assessment answers
        
        Args:
            profile: User profile dictionary
            answers: List of question-answer pairs
        
        Returns:
            List of career recommendation dictionaries
        """
        try:
            # Format answers for the prompt
            answers_text = "\n".join([
                f"{i+1}. Q: {qa.get('question')}\n   A: {qa.get('answer')}"
                for i, qa in enumerate(answers)
            ])
            
            prompt = f"""
Act as Dr. Rajesh Sharma, Career Counselor with 20+ years experience in Indian education system.

STUDENT PROFILE:
- Name: {profile.get('name')}
- Grade: {profile.get('grade')}
- **PRIMARY SUBJECTS**: {', '.join(profile.get('favoriteSubjects', []))}
- Interests: {', '.join(profile.get('hobbies', []))}
- Strengths: {', '.join(profile.get('superpowers', []))}
{f"- Stream: {profile.get('currentStream')}" if profile.get('currentStream') else ''}

ASSESSMENT RESPONSES:
{answers_text}

🚨 MANDATORY SUBJECT-CAREER ALIGNMENT:
RULE 1 - BIOLOGY/LIFE SCIENCES Students:
  ✅ Recommend: MBBS, BDS, BAMS, Nursing, Pharmacy, Biotechnology, Microbiology, Veterinary, Physiotherapy
  ❌ DO NOT recommend: Software Engineering, Data Science, Computer Science (unless profile explicitly mentions coding/tech interest)

RULE 2 - COMPUTER SCIENCE/IT Students:
  ✅ Recommend: B.Tech CSE, Software Engineering, Data Science, AI/ML, Cybersecurity, Web Development
  ❌ DO NOT recommend: Medical careers (unless explicit healthcare tech interest)

RULE 3 - MATHEMATICS/PHYSICS Students (without Biology):
  ✅ Recommend: Engineering (All branches), Architecture, Data Science, Statistics, Actuarial Science
  ❌ Avoid: Pure medical careers

RULE 4 - COMMERCE/ECONOMICS Students:
  ✅ Recommend: CA, CS, MBA, Banking, Finance, Business Analytics, Economics
  ❌ Avoid: Engineering/Medical unless mentioned

RULE 5 - ARTS/HUMANITIES Students:
  ✅ Recommend: Civil Services, Law, Journalism, Psychology, Teaching, Design, Social Work
  ❌ Avoid: Technical/Medical unless crossover interest shown

RULE 6 - MPC (Math, Physics, Chemistry):
  ✅ All Engineering branches, Architecture, Aerospace

RULE 7 - BiPC (Biology, Physics, Chemistry):
  ✅ Medical, Pharmacy, Biotechnology, Life Sciences

VALIDATION CHECKLIST (Before recommending):
✓ Does career require subjects the student HAS studied?
✓ Is matchScore realistic (60-95 range, not above 95)?
✓ Are entrance exams mentioned (NEET, JEE, CLAT, etc.)?
✓ Are govt college options included?
✓ Is career timeline realistic for Indian context?

ANALYSIS TASK:
1. Identify student's subject cluster (Medical/Engineering/Commerce/Arts)
2. Match personality traits from assessment to career soft skills
3. Recommend 3 careers that are:
   - Academically aligned (subject match)
   - Personality aligned (assessment match)
   - Practically achievable in India
4. Provide realistic match scores (60-95%, never 100%)

Return ONLY valid JSON:
{{
  "recommendations": [
    {{
      "id": "rec1",
      "title": "Specific Career Name",
      "matchScore": 78,
      "description": "What this career involves",
      "requiredStream": "Science/Commerce/Arts",
      "degreePaths": ["Entrance Exam + Degree path", "Alternative path"],
      "jobRoles": ["Role 1", "Role 2", "Role 3"],
      "outlook": "Job market reality in India",
      "rationale": "Why this matches based on subjects AND personality",
      "dayInTheLife": {{
        "morning": "Realistic daily activity",
        "afternoon": "Realistic daily activity",
        "evening": "Realistic daily activity",
        "workLifeBalance": "X/10 with context"
      }},
      "realityCheck": {{
        "pros": ["Realistic pro 1", "Realistic pro 2", "Realistic pro 3"],
        "cons": ["Realistic con 1", "Realistic con 2", "Realistic con 3"]
      }},
      "skillGap": ["Skill to develop", "Knowledge to gain", "Experience to get"]
    }}
  ]
}}
"""
            
            response = self.model.generate_content(
                prompt,
                generation_config=genai.GenerationConfig(
                    temperature=0.8,
                    top_p=0.95,
                    max_output_tokens=4096,
                )
            )
            
            # Parse the response
            response_text = response.text.strip()
            
            # Remove markdown code blocks if present
            if response_text.startswith('```'):
                response_text = response_text.split('```')[1]
                if response_text.startswith('json'):
                    response_text = response_text[4:]
                response_text = response_text.strip()
            
            data = json.loads(response_text)
            recommendations = data.get('recommendations', [])
            
            logger.info(f"Generated {len(recommendations)} recommendations")
            return recommendations
        
        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}", exc_info=True)
            # Return fallback recommendations
            return self._get_fallback_recommendations()
    
    def _get_fallback_questions(self, profile: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Return intelligent fallback questions based on user profile
        Even when Gemini API fails, we generate personalized questions
        """
        if not profile:
            profile = {}
        
        # Detect profile characteristics
        subjects = profile.get('favoriteSubjects', [])
        hobbies = profile.get('hobbies', [])
        stream = profile.get('currentStream', profile.get('stream', ''))
        
        # Determine if profile leans technical, creative, or social
        technical_subjects = ['Mathematics', 'Physics', 'Computer Science', 'IT Basics', 'Chemistry']
        creative_subjects = ['Art', 'English', 'Music', 'Design']
        social_subjects = ['History', 'Psychology', 'Sociology', 'Political Science']
        
        is_technical = any(s in subjects for s in technical_subjects)
        is_creative = any(s in subjects for s in creative_subjects)
        is_social = any(s in subjects for s in social_subjects)
        
        questions = []
        
        # Question 1: Leadership (Always good)
        questions.append({
            "id": "fb1",
            "text": "Your school is organizing a tech fest. You're asked to contribute. What role excites you most?",
            "options": [
                "Leading the organizing team and coordinating everyone",
                "Designing creative posters and promotional content",
                "Managing the technical setup and troubleshooting",
                "Handling registrations and welcoming participants"
            ],
            "traitMeasured": "Leadership & Role Preference",
            "type": "single_choice"
        })
        
        # Question 2: Problem Solving (Adapted to profile)
        if is_technical:
            questions.append({
                "id": "fb2",
                "text": "Your computer science project has a critical bug one day before submission. What's your approach?",
                "options": [
                    "Systematically debug line by line until I find the issue",
                    "Try different solutions quickly and see what works",
                    "Ask classmates or search online for similar problems",
                    "Rewrite the problematic section from scratch"
                ],
                "traitMeasured": "Technical Problem Solving",
                "type": "single_choice"
            })
        elif is_creative:
            questions.append({
                "id": "fb2",
                "text": "You're creating artwork for a competition but feeling stuck. How do you overcome creative block?",
                "options": [
                    "Look at other artists' work for inspiration",
                    "Take a break and return with fresh perspective",
                    "Experiment with completely different styles",
                    "Discuss ideas with friends and mentors"
                ],
                "traitMeasured": "Creative Problem Solving",
                "type": "single_choice"
            })
        else:
            questions.append({
                "id": "fb2",
                "text": "Your team disagrees on the best approach for a project. What do you do?",
                "options": [
                    "Analyze all options objectively and present pros/cons",
                    "Try to find a compromise that satisfies everyone",
                    "Let the majority decide democratically",
                    "Suggest we try the most innovative approach"
                ],
                "traitMeasured": "Conflict Resolution",
                "type": "single_choice"
            })
        
        # Question 3: Time Management
        questions.append({
            "id": "fb3",
            "text": "Board exams are in 3 months. You have 6 subjects to prepare. How do you plan?",
            "options": [
                "Create a detailed timetable and stick to it strictly",
                "Focus on weak subjects first, then move to strong ones",
                "Study in bursts of intense focus with breaks",
                "Form a study group and learn together"
            ],
            "traitMeasured": "Time Management & Planning",
            "type": "single_choice"
        })
        
        # Question 4: Career Values
        questions.append({
            "id": "fb4",
            "text": "What matters MOST to you in a future career? (Choose top 2)",
            "options": [
                "High salary and financial security",
                "Work-life balance and flexibility",
                "Making a positive social impact",
                "Creative freedom and innovation",
                "Job stability and respect",
                "Continuous learning and growth"
            ],
            "traitMeasured": "Career Values",
            "type": "multi_choice"
        })
        
        # Question 5: Learning Style
        questions.append({
            "id": "fb5",
            "text": "When learning something completely new, you prefer to:",
            "options": [
                "Read textbooks and take detailed notes",
                "Watch video tutorials and learn by seeing",
                "Jump in and learn by doing/experimenting",
                "Discuss and learn from others' experiences"
            ],
            "traitMeasured": "Learning Style",
            "type": "single_choice"
        })
        
        # Question 6: Risk & Innovation
        questions.append({
            "id": "fb6",
            "text": "You have an innovative idea that nobody has tried before. It might fail. What do you do?",
            "options": [
                "Test it on a small scale first to minimize risk",
                "Research thoroughly before attempting",
                "Go all-in if I believe in it strongly",
                "Get feedback from experts before deciding"
            ],
            "traitMeasured": "Risk Tolerance & Innovation",
            "type": "single_choice"
        })
        
        # Question 7: Social vs Solo
        questions.append({
            "id": "fb7",
            "text": "Given a choice, would you prefer:",
            "options": [
                "Working solo with full control over your work",
                "Leading a small team of 3-5 people",
                "Being part of a large collaborative team",
                "Alternating between solo and team work"
            ],
            "traitMeasured": "Work Style Preference",
            "type": "single_choice"
        })
        
        # Question 8: Stress Management
        questions.append({
            "id": "fb8",
            "text": "During exam stress or pressure situations, you typically:",
            "options": [
                "Stay calm and methodically work through tasks",
                "Feel energized and perform better under pressure",
                "Get anxious but push through it",
                "Take breaks and practice stress-relief techniques"
            ],
            "traitMeasured": "Stress Response",
            "type": "single_choice"
        })
        
        logger.info(f"Generated {len(questions)} profile-adapted fallback questions")
        return questions
    
    def _get_fallback_recommendations(self) -> List[Dict[str, Any]]:
        """Return fallback recommendations if AI generation fails"""
        return [
            {
                "id": "rec1",
                "title": "Data Scientist",
                "matchScore": 75,
                "description": "Analyze complex data to solve real-world problems",
                "requiredStream": "Science",
                "degreePaths": ["B.Sc. Statistics", "M.Sc. Data Science"],
                "jobRoles": ["Data Analyst", "ML Engineer", "Research Scientist"],
                "outlook": "High Growth - 28% increase expected by 2030",
                "rationale": "Your analytical skills and interest in technology make this a great fit",
                "dayInTheLife": {
                    "morning": "Review data pipelines and check model performance",
                    "afternoon": "Build machine learning models and analyze trends",
                    "evening": "Present findings to stakeholders and plan next steps",
                    "workLifeBalance": "8/10 - Good flexibility with remote work options"
                },
                "realityCheck": {
                    "pros": [
                        "High demand across industries",
                        "Competitive salaries",
                        "Continuous learning opportunities"
                    ],
                    "cons": [
                        "Requires strong math and programming skills",
                        "Can be repetitive at times",
                        "Deadline pressure during projects"
                    ]
                },
                "skillGap": ["Python Programming", "Statistics & Probability", "Machine Learning", "Data Visualization"]
            }
        ]

