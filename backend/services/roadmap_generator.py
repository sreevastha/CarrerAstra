"""
AI Roadmap Generator - Creates personalized study roadmaps using Gemini AI
"""

import logging
import google.generativeai as genai
from typing import Dict, List, Any
from datetime import datetime, timedelta
import json

logger = logging.getLogger(__name__)

class RoadmapGenerator:
    def __init__(self, gemini_api_key: str):
        """Initialize with Gemini API"""
        self.api_key = gemini_api_key
        genai.configure(api_key=gemini_api_key)
        self.model = genai.GenerativeModel('gemini-2.5-flash-lite')
        logger.info("[OK] Roadmap Generator initialized")
    
    def generate_exam_roadmap(
        self,
        exam_name: str,
        exam_date: str,
        profile: Dict[str, Any],
        current_prep_level: str = "Beginner"
    ) -> Dict[str, Any]:
        """
        Generate personalized study roadmap for an exam
        
        Args:
            exam_name: Name of the exam (e.g., "NEET UG", "JEE Main")
            exam_date: Exam date (YYYY-MM-DD)
            profile: Student profile (grade, subjects, study hours, etc.)
            current_prep_level: Beginner/Intermediate/Advanced
        
        Returns:
            Roadmap dictionary with timeline, daily schedule, resources
        """
        try:
            # Calculate time available
            today = datetime.now()
            try:
                target_date = datetime.strptime(exam_date.strip(), '%Y-%m-%d')
                months_available = (target_date - today).days // 30
                days_available = (target_date - today).days
            except:
                # Fallback if date parsing fails
                months_available = 6
                days_available = 180
            
            # Extract profile info
            grade = profile.get('grade', '12')
            subjects = ', '.join(profile.get('favoriteSubjects', []))
            study_hours = profile.get('studyHours', 4)
            
            prompt = f"""
You are an expert exam preparation coach. Create a detailed, realistic study roadmap for a student.

EXAM: {exam_name}
TIME AVAILABLE: {months_available} months ({days_available} days)
CURRENT LEVEL: {current_prep_level}
STUDENT GRADE: {grade}
SUBJECTS: {subjects}
DAILY STUDY TIME: {study_hours} hours

Generate a REALISTIC, month-by-month study plan in JSON format with this EXACT structure:

{{
  "examName": "{exam_name}",
  "totalMonths": {months_available},
  "totalDays": {days_available},
  "difficulty": "High/Medium/Low",
  "realityCheck": "Honest assessment of whether this timeline is achievable",
  "phases": [
    {{
      "month": 1,
      "name": "Foundation Phase",
      "goal": "Complete NCERT and build basics",
      "dailySchedule": {{
        "subject1Time": "2 hours",
        "subject2Time": "2 hours",
        "revisionTime": "30 mins",
        "mockTestFrequency": "1 per week"
      }},
      "topicsCovered": ["Topic 1", "Topic 2", "Topic 3"],
      "milestones": ["Finish NCERT Physics", "Complete 50 questions daily"],
      "resources": ["NCERT PDFs", "YouTube: Physics Wallah"],
      "mindsetTip": "Don't compare with others. Focus on YOUR progress."
    }}
  ],
  "weeklySchedule": {{
    "monday": "Focus subject 1 + Mock test review",
    "tuesday": "Focus subject 2",
    "wednesday": "Focus subject 3",
    "thursday": "Revision + Practice",
    "friday": "Weak topics",
    "saturday": "Full mock test",
    "sunday": "Rest + light revision (mental health matters!)"
  }},
  "mockTestStrategy": {{
    "phase1": "1 test per week",
    "phase2": "2 tests per week",
    "finalMonth": "4 tests per week",
    "analysis": "Spend 2 hours analyzing each test. This is MORE important than taking tests."
  }},
  "commonMistakes": [
    "Starting with hard books before NCERT",
    "Taking too many mock tests without analysis",
    "Ignoring mental health and sleep"
  ],
  "mentalHealthTips": [
    "Sleep 7-8 hours. Seriously.",
    "Exercise 30 mins daily. Non-negotiable.",
    "One rest day per week. Don't feel guilty."
  ],
  "emergencyPlan": {{
    "if2MonthsLeft": "Focus only on high-weightage topics + previous papers",
    "if1MonthLeft": "Revision + mock tests + sleep. Stop learning new topics.",
    "lastWeek": "Calm down. Revise formula sheets. Trust your preparation."
  }}
}}

IMPORTANT RULES:
1. Be HONEST. If timeline is too short, say so in realityCheck.
2. Include actual resource names (YouTube channels, books).
3. Add mental health tips. Burnout is real.
4. Don't sugarcoat. If student needs to study 8+ hours, say it.
5. Include emergency plans for different scenarios.

Generate ONLY the JSON. No extra text.
"""
            
            response = self.model.generate_content(prompt)
            roadmap_text = response.text.strip()
            
            # Clean up markdown code blocks if present
            if roadmap_text.startswith('```'):
                roadmap_text = roadmap_text.split('```')[1]
                if roadmap_text.startswith('json'):
                    roadmap_text = roadmap_text[4:]
                roadmap_text = roadmap_text.strip()
            
            roadmap = json.loads(roadmap_text)
            roadmap['generatedAt'] = datetime.now().isoformat()
            roadmap['examDate'] = exam_date
            
            logger.info(f"[OK] Generated roadmap for {exam_name}")
            return roadmap
            
        except Exception as e:
            logger.error(f"[FAIL] Roadmap generation error: {str(e)}")
            # Return fallback roadmap
            return self._get_fallback_roadmap(exam_name, months_available)
    
    def _get_fallback_roadmap(self, exam_name: str, months: int) -> Dict[str, Any]:
        """Fallback roadmap if AI generation fails"""
        return {
            "examName": exam_name,
            "totalMonths": months,
            "difficulty": "High",
            "realityCheck": f"You have {months} months. This is doable if you're consistent.",
            "phases": [
                {
                    "month": 1,
                    "name": "Foundation",
                    "goal": "Complete syllabus basics",
                    "dailySchedule": {
                        "studyTime": "4-6 hours",
                        "mockTests": "1 per week"
                    },
                    "topicsCovered": ["Complete NCERT/textbooks", "Basic concepts"],
                    "milestones": ["Finish 50% syllabus"],
                    "mindsetTip": "Consistency > intensity. Show up daily."
                },
                {
                    "month": 2,
                    "name": "Intermediate",
                    "goal": "Practice and strengthen weak areas",
                    "dailySchedule": {
                        "studyTime": "5-7 hours",
                        "mockTests": "2 per week"
                    },
                    "topicsCovered": ["Complete remaining syllabus", "Previous years papers"],
                    "milestones": ["100% syllabus done"],
                    "mindsetTip": "Don't panic if you're slow. Everyone's pace is different."
                },
                {
                    "month": 3,
                    "name": "Advanced",
                    "goal": "Full-length tests and revision",
                    "dailySchedule": {
                        "studyTime": "6-8 hours",
                        "mockTests": "3-4 per week"
                    },
                    "topicsCovered": ["Revision", "Mock tests", "Time management"],
                    "milestones": ["90+ percentile in mocks"],
                    "mindsetTip": "Trust your preparation. You've got this."
                }
            ],
            "weeklySchedule": {
                "weekdays": "Study",
                "saturday": "Mock test",
                "sunday": "Rest + light revision"
            },
            "commonMistakes": [
                "Not analyzing mock tests",
                "Ignoring weak topics",
                "Sacrificing sleep for study"
            ],
            "mentalHealthTips": [
                "Sleep minimum 7 hours",
                "Exercise daily",
                "One rest day per week mandatory"
            ],
            "error": "AI generation failed. This is a basic fallback plan."
        }
    
    def generate_skill_gap_roadmap(
        self,
        career: str,
        current_skills: List[str],
        target_skills: List[str],
        timeline_months: int = 6
    ) -> Dict[str, Any]:
        """
        Generate roadmap to bridge skill gap for a career
        
        Args:
            career: Target career (e.g., "Software Developer")
            current_skills: Skills student already has
            target_skills: Skills needed for career
            timeline_months: Time available
        
        Returns:
            Learning roadmap with resources
        """
        try:
            prompt = f"""
Create a learning roadmap to become a {career}.

CURRENT SKILLS: {', '.join(current_skills) if current_skills else 'Beginner'}
REQUIRED SKILLS: {', '.join(target_skills)}
TIMELINE: {timeline_months} months

Generate a month-by-month learning plan in JSON format:

{{
  "career": "{career}",
  "timeline": {timeline_months},
  "skillsToLearn": ["skill1", "skill2"],
  "learningPath": [
    {{
      "month": 1,
      "focus": "Skill Name",
      "learningHours": "X hours/week",
      "resources": [
        {{"type": "Free Course", "name": "Course Name", "url": "URL"}},
        {{"type": "YouTube", "name": "Channel Name", "url": "URL"}},
        {{"type": "Practice", "name": "Project idea", "description": "Build X"}}
      ],
      "milestone": "What you should achieve",
      "projectIdea": "Practical project to build"
    }}
  ],
  "freeResources": [
    {{"name": "Resource", "url": "URL", "why": "Why it's good"}}
  ],
  "realityCheck": "How hard is this path? Be honest.",
  "firstJobExpectation": {{"salary": "₹X-Y LPA", "experience": "What employers expect"}}
}}

IMPORTANT:
1. Focus on FREE resources (YouTube, freeCodeCamp, etc.)
2. Include practical projects for each month
3. Be realistic about difficulty
4. Mention certifications if helpful (but free ones)

Generate ONLY JSON, no extra text.
"""
            
            response = self.model.generate_content(prompt)
            roadmap_text = response.text.strip()
            
            # Clean up markdown
            if roadmap_text.startswith('```'):
                roadmap_text = roadmap_text.split('```')[1]
                if roadmap_text.startswith('json'):
                    roadmap_text = roadmap_text[4:]
                roadmap_text = roadmap_text.strip()
            
            roadmap = json.loads(roadmap_text)
            roadmap['generatedAt'] = datetime.now().isoformat()
            
            logger.info(f"[OK] Generated skill gap roadmap for {career}")
            return roadmap
            
        except Exception as e:
            logger.error(f"[FAIL] Skill roadmap generation error: {str(e)}")
            return {
                "career": career,
                "timeline": timeline_months,
                "error": "AI generation failed. Please try again.",
                "basicAdvice": f"Learn: {', '.join(target_skills)}. Use YouTube, freeCodeCamp, and build projects."
            }

