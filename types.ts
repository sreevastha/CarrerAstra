export enum Stream {
  SCIENCE = 'Science',
  COMMERCE = 'Commerce',
  ARTS = 'Arts',
  VOCATIONAL = 'Vocational',
}

export interface UserProfile {
  name: string;
  grade: '10' | '12' | 'Graduate';
  // Structured inputs
  favoriteSubjects: string[];
  hobbies: string[];
  superpowers: string[]; // Soft skills
  openText?: string; // Optional user explanation
  
  // Legacy support or derived
  interests?: string[]; 
  strengths?: string[];
  preferredLocation?: string;
  currentStream?: Stream; // If grade is 12 or Graduate
}

export interface DayInTheLife {
  morning: string;
  afternoon: string;
  evening: string;
  workLifeBalance: string; // e.g., "9/10 - Flexible"
}

export interface CareerRecommendation {
  id: string;
  title: string;
  matchScore: number;
  description: string;
  requiredStream: string;
  degreePaths: string[];
  jobRoles: string[];
  outlook: string; // "High Growth", "Stable", etc.
  rationale: string;
  dayInTheLife: DayInTheLife;
  realityCheck: {
    pros: string[];
    cons: string[];
  };
  skillGap: string[]; // What the user needs to learn
}

export interface College {
  id: string;
  name: string;
  district: string;
  type: 'Government' | 'Private';
  courses: string[];
  rating: number;
  facilities: string[];
  website?: string;
}

export interface TimelineEvent {
  id: string;
  title: string;
  date: string;
  type: 'Exam' | 'Admission' | 'Scholarship';
  description: string;
}

export interface DynamicQuestion {
  id: string;
  text: string;
  options: string[];
  traitMeasured: string;
  type: 'single_choice' | 'multi_choice';
}

export interface UserStats {
  xp: number;
  level: number;
  badges: string[];
}