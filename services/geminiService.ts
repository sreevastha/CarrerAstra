import { UserProfile, CareerRecommendation, DynamicQuestion } from "../types";

// Get API URL from environment variables with fallback
const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:5000/api';

/**
 * Fetch with error handling
 */
async function fetchWithErrorHandling(url: string, options: RequestInit = {}) {
  try {
    const response = await fetch(url, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ error: 'Unknown error' }));
      throw new Error(errorData.error || `HTTP error! status: ${response.status}`);
    }

    return await response.json();
  } catch (error) {
    console.error('API Error:', error);
    throw error;
  }
}

/**
 * Generate dynamic assessment questions based on user profile
 */
export const getDynamicAssessmentQuestions = async (profile: UserProfile): Promise<DynamicQuestion[]> => {
  try {
    console.log('🚀🚀🚀 CALLING BACKEND API FOR AI QUESTIONS...');
    console.log('Profile:', profile);
    console.log('API URL:', `${API_URL}/generate-questions`);
    
    // Add timestamp to prevent caching
    const timestamp = new Date().getTime();
    const data = await fetchWithErrorHandling(`${API_URL}/generate-questions?t=${timestamp}`, {
      method: 'POST',
      body: JSON.stringify(profile),
    });

    console.log('✅✅✅ GOT RESPONSE FROM BACKEND:', data);
    console.log('Number of questions:', data.questions?.length);
    console.log('First question ID:', data.questions?.[0]?.id);
    console.log('First question text:', data.questions?.[0]?.text?.substring(0, 50));
    
    if (data.questions && data.questions.length > 0) {
      const firstQuestionId = data.questions[0].id;
      
      // Check if it's fallback (IDs start with "fb")
      if (firstQuestionId && firstQuestionId.startsWith('fb')) {
        console.warn('⚠️⚠️⚠️ BACKEND SENT FALLBACK QUESTIONS!');
        console.warn('This means Gemini API failed or is disabled');
      } else {
        console.log(`✅✅✅ USING ${data.questions.length} AI-GENERATED QUESTIONS FROM GEMINI!`);
      }
      
      return data.questions;
    } else {
      console.error('❌❌❌ Backend returned EMPTY questions array!');
      console.log("📦 Using frontend fallback questions");
      return getFallbackQuestions();
    }
  } catch (error) {
    console.error("❌❌❌ ERROR calling backend API:", error);
    console.log("📦 Using frontend fallback questions");
    return getFallbackQuestions();
  }
};

/**
 * Get career recommendations based on profile and answers
 */
export const getCareerRecommendations = async (
  profile: UserProfile, 
  qaPairs: { question: string, answer: string | string[] }[]
): Promise<CareerRecommendation[]> => {
  try {
    const data = await fetchWithErrorHandling(`${API_URL}/get-recommendations`, {
      method: 'POST',
      body: JSON.stringify({
        profile,
        answers: qaPairs,
      }),
    });

    return data.recommendations || [];
  } catch (error) {
    console.error("Error generating recommendations:", error);
    // Return fallback recommendations if backend is unavailable
    return getFallbackRecommendations();
  }
};

/**
 * Fallback questions if backend is unavailable
 * These match the backend's improved profile-adapted questions
 */
function getFallbackQuestions(): DynamicQuestion[] {
  return [
    {
      id: "fb1",
      text: "Your school is organizing a tech fest. You're asked to contribute. What role excites you most?",
      options: [
        "Leading the organizing team and coordinating everyone",
        "Designing creative posters and promotional content",
        "Managing the technical setup and troubleshooting",
        "Handling registrations and welcoming participants"
      ],
      traitMeasured: "Leadership & Role Preference",
      type: "single_choice"
    },
    {
      id: "fb2",
      text: "Your computer science project has a critical bug one day before submission. What's your approach?",
      options: [
        "Systematically debug line by line until I find the issue",
        "Try different solutions quickly and see what works",
        "Ask classmates or search online for similar problems",
        "Rewrite the problematic section from scratch"
      ],
      traitMeasured: "Technical Problem Solving",
      type: "single_choice"
    },
    {
      id: "fb3",
      text: "Board exams are in 3 months. You have 6 subjects to prepare. How do you plan?",
      options: [
        "Create a detailed timetable and stick to it strictly",
        "Focus on weak subjects first, then move to strong ones",
        "Study in bursts of intense focus with breaks",
        "Form a study group and learn together"
      ],
      traitMeasured: "Time Management & Planning",
      type: "single_choice"
    },
    {
      id: "fb4",
      text: "What matters MOST to you in a future career? (Choose up to 2)",
      options: [
        "High salary and financial security",
        "Work-life balance and flexibility",
        "Making a positive social impact",
        "Creative freedom and innovation",
        "Job stability and respect",
        "Continuous learning and growth"
      ],
      traitMeasured: "Career Values",
      type: "multi_choice"
    },
    {
      id: "fb5",
      text: "When learning something completely new, you prefer to:",
      options: [
        "Read textbooks and take detailed notes",
        "Watch video tutorials and learn by seeing",
        "Jump in and learn by doing/experimenting",
        "Discuss and learn from others' experiences"
      ],
      traitMeasured: "Learning Style",
      type: "single_choice"
    },
    {
      id: "fb6",
      text: "You have an innovative idea that nobody has tried before. It might fail. What do you do?",
      options: [
        "Test it on a small scale first to minimize risk",
        "Research thoroughly before attempting",
        "Go all-in if I believe in it strongly",
        "Get feedback from experts before deciding"
      ],
      traitMeasured: "Risk Tolerance & Innovation",
      type: "single_choice"
    },
    {
      id: "fb7",
      text: "Given a choice, would you prefer:",
      options: [
        "Working solo with full control over your work",
        "Leading a small team of 3-5 people",
        "Being part of a large collaborative team",
        "Alternating between solo and team work"
      ],
      traitMeasured: "Work Style Preference",
      type: "single_choice"
    },
    {
      id: "fb8",
      text: "During exam stress or pressure situations, you typically:",
      options: [
        "Stay calm and methodically work through tasks",
        "Feel energized and perform better under pressure",
        "Get anxious but push through it",
        "Take breaks and practice stress-relief techniques"
      ],
      traitMeasured: "Stress Response",
      type: "single_choice"
    }
  ];
}

/**
 * Fallback recommendations if backend is unavailable
 */
function getFallbackRecommendations(): CareerRecommendation[] {
  return [
    {
      id: "rec1",
      title: "Data Scientist",
      matchScore: 75,
      description: "Analyze complex data to solve real-world problems and drive business decisions",
      requiredStream: "Science",
      degreePaths: ["B.Sc. Statistics", "B.Sc. Computer Science", "M.Sc. Data Science"],
      jobRoles: ["Data Analyst", "ML Engineer", "Research Scientist", "Business Analyst"],
      outlook: "High Growth - 28% increase expected by 2030",
      rationale: "Your analytical skills and interest in technology make this a great fit. The field offers excellent career prospects with opportunities in various sectors.",
      dayInTheLife: {
        morning: "Review data pipelines, check model performance metrics, and plan the day's analysis tasks",
        afternoon: "Build and train machine learning models, analyze trends, and clean datasets for insights",
        evening: "Present findings to stakeholders, document results, and collaborate with team on next steps",
        workLifeBalance: "8/10 - Good flexibility with remote work options and project-based deadlines"
      },
      realityCheck: {
        pros: [
          "High demand across industries (tech, finance, healthcare)",
          "Competitive salaries (₹6-15 LPA starting)",
          "Continuous learning opportunities and skill growth",
          "Remote work flexibility"
        ],
        cons: [
          "Requires strong math and programming skills",
          "Can involve repetitive data cleaning tasks",
          "Deadline pressure during critical projects",
          "Constant need to stay updated with new technologies"
        ]
      },
      skillGap: ["Python Programming", "Statistics & Probability", "Machine Learning Algorithms", "Data Visualization", "SQL"]
    },
    {
      id: "rec2",
      title: "Civil Services Officer (IAS/IPS)",
      matchScore: 68,
      description: "Serve the nation by implementing policies and managing administrative affairs",
      requiredStream: "Any",
      degreePaths: ["Any Bachelor's Degree", "UPSC Preparation", "Optional: Master's in Public Administration"],
      jobRoles: ["District Magistrate", "Policy Maker", "Administrative Officer", "Police Superintendent"],
      outlook: "Stable with High Prestige - Consistent opportunities through UPSC",
      rationale: "Your leadership qualities and interest in social impact align well with public service. This path offers stability and the ability to drive meaningful change.",
      dayInTheLife: {
        morning: "Review district reports, attend meetings with department heads, plan welfare programs",
        afternoon: "Visit project sites, interact with citizens, resolve administrative issues",
        evening: "Review files, approve proposals, coordinate with state government on policy implementation",
        workLifeBalance: "6/10 - Demanding schedule but highly rewarding work"
      },
      realityCheck: {
        pros: [
          "High social status and respect",
          "Opportunity to create real impact",
          "Job security and government benefits",
          "Diverse work across various domains"
        ],
        cons: [
          "Extremely competitive exam (0.1% selection rate)",
          "Requires 1-2 years of dedicated preparation",
          "Frequent transfers and postings",
          "High work pressure and long hours"
        ]
      },
      skillGap: ["General Studies (History, Geography, Polity)", "Current Affairs", "Essay Writing", "Ethics & Integrity", "Time Management"]
    },
    {
      id: "rec3",
      title: "Software Developer",
      matchScore: 82,
      description: "Build innovative applications and solutions that power the digital world",
      requiredStream: "Science/Commerce/Any",
      degreePaths: ["BCA", "B.Sc. Computer Science", "B.Tech CSE", "Online Certifications"],
      jobRoles: ["Full Stack Developer", "Frontend Developer", "Backend Engineer", "Mobile App Developer"],
      outlook: "Very High Growth - 22% increase expected by 2030, especially in India's tech sector",
      rationale: "Your problem-solving skills and interest in technology perfectly align with software development. This field offers excellent growth and diverse opportunities.",
      dayInTheLife: {
        morning: "Daily standup meeting, review code from teammates, plan sprint tasks",
        afternoon: "Write code, debug issues, implement new features, test applications",
        evening: "Code review sessions, documentation, learning new frameworks or tools",
        workLifeBalance: "7/10 - Flexible with remote options, occasional deadline crunches"
      },
      realityCheck: {
        pros: [
          "High starting salaries (₹4-12 LPA)",
          "Remote work opportunities",
          "Excellent career growth potential",
          "Creative and challenging work",
          "Global job opportunities"
        ],
        cons: [
          "Need to constantly learn new technologies",
          "Can be stressful during product launches",
          "Extended screen time",
          "Competitive field requiring continuous upskilling"
        ]
      },
      skillGap: ["Programming Languages (Python/JavaScript/Java)", "Web Development", "Database Management", "Git & Version Control", "Problem Solving & DSA"]
    }
  ];
}