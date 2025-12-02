import React, { useState, useEffect } from 'react';
import { UserProfile, CareerRecommendation, Stream, DynamicQuestion } from '../types';
import { getCareerRecommendations, getDynamicAssessmentQuestions } from '../services/geminiService';
import { MatchScoreChart, CareerNetworkGraph } from '../components/Visualizations';
import { Sparkles, ArrowRight, CheckCircle, Loader2, BrainCircuit, Sun, Coffee, Moon, Star, Clock, AlertTriangle, TrendingUp, BookOpen, ChevronLeft, ChevronRight, Play } from 'lucide-react';

interface AssessmentProps {
  onAction: (action: string) => void;
}

// --- Constants for Dropdowns ---
const SUBJECTS = ["Mathematics", "Physics", "Chemistry", "Biology", "History", "Geography", "Political Science", "Economics", "Computer Science", "Literature", "Psychology", "Art/Design", "Physical Education"];
const HOBBIES = ["Gaming", "Coding", "Reading/Writing", "Sports/Athletics", "Music/Arts", "Photography", "Cooking", "Social Volunteering", "Debating", "Mechanics/DIY", "Content Creation"];
const SUPERPOWERS = ["Leadership", "Empathy", "Logical Thinking", "Creativity", "Patience", "Public Speaking", "Problem Solving", "Attention to Detail", "Teamwork", "Adaptability"];

export const Assessment: React.FC<AssessmentProps> = ({ onAction }) => {
  const [step, setStep] = useState(1); // 1: Profile, 2: Questions, 3: Loading, 4: Results
  const [loading, setLoading] = useState(false);
  const [loadingText, setLoadingText] = useState('');
  
  // Data State
  const [formData, setFormData] = useState<UserProfile>({
    name: '',
    grade: '12',
    favoriteSubjects: [],
    hobbies: [],
    superpowers: [],
    openText: '',
    interests: [],
    strengths: []
  });

  // Progressive Question Sets State
  const [currentSet, setCurrentSet] = useState(1); // Which set (1-5)
  const [totalSets] = useState(5); // Total sets to complete
  const [dynamicQuestions, setDynamicQuestions] = useState<DynamicQuestion[]>([]);
  const [currentQuestionIndex, setCurrentQuestionIndex] = useState(0);
  const [questionAnswers, setQuestionAnswers] = useState<Record<string, string | string[]>>({});
  const [previousSetAnswers, setPreviousSetAnswers] = useState<any[]>([]); // Track answers from previous sets

  // Results State
  const [recommendations, setRecommendations] = useState<CareerRecommendation[]>([]);
  const [expandedDayInLife, setExpandedDayInLife] = useState<string | null>(null);
  const [cognitiveSummary, setCognitiveSummary] = useState<any>(null);

  // --- Handlers ---

  const toggleSelection = (field: keyof UserProfile, value: string) => {
    setFormData(prev => {
      const current = prev[field] as string[];
      if (current.includes(value)) {
        return { ...prev, [field]: current.filter(item => item !== value) };
      } else {
        if (current.length >= 5) return prev; // Limit to 5 selections
        return { ...prev, [field]: [...current, value] };
      }
    });
  };

  const loadQuestionSet = async (setNumber: number) => {
    setLoading(true);
    setLoadingText(`Generating questions for Set ${setNumber}/${totalSets}...`);
    
    const profileToSend = {
        ...formData,
        interests: [...formData.hobbies, ...formData.favoriteSubjects],
        strengths: formData.superpowers
    };

    try {
      // Call backend to get this specific set (2 questions)
      const response = await fetch('http://localhost:5000/api/generate-question-set', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          profile: profileToSend,
          setNumber: setNumber,
          previousAnswers: previousSetAnswers
        })
      });
      
      const data = await response.json();
      
      if (data.success && data.questions) {
        setDynamicQuestions(data.questions);
        setCurrentQuestionIndex(0);
        setCurrentSet(setNumber);
      } else {
        console.error('Failed to load question set:', data);
      }
    } catch (e) {
      console.error('Error loading question set:', e);
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateQuestions = async () => {
    if (!formData.name || formData.favoriteSubjects.length === 0) return;
    
    await loadQuestionSet(1); // Load first set
    setStep(2);
    onAction('generate_questions');
  };

  const handleNextQuestion = async () => {
    if (currentQuestionIndex < dynamicQuestions.length - 1) {
      // Move to next question in current set
      setCurrentQuestionIndex(prev => prev + 1);
    } else {
      // Completed current set
      const currentSetAnswers = dynamicQuestions.map(q => ({
        question: q.text,
        answer: questionAnswers[q.id] || "Skipped",
        trait: q.traitMeasured
      }));
      
      setPreviousSetAnswers(prev => [...prev, ...currentSetAnswers]);
      
      if (currentSet < totalSets) {
        // Load next set
        await loadQuestionSet(currentSet + 1);
      } else {
        // All sets complete, show final results
        handleSubmitFinal();
      }
    }
  };

  const handleSubmitFinal = async () => {
    setStep(3); // Loading State
    setLoading(true);
    setLoadingText("Analyzing your complete cognitive profile...");
    
    // Combine all answers from all sets
    const finalSetAnswers = dynamicQuestions.map(q => ({
      question: q.text,
      answer: questionAnswers[q.id] || "Skipped",
      trait: q.traitMeasured
    }));
    
    const allAnswers = [...previousSetAnswers, ...finalSetAnswers];

     // Fallback/Legacy data population
    const profileToSend = {
        ...formData,
        interests: [...formData.hobbies, ...formData.favoriteSubjects],
        strengths: formData.superpowers
    };

    try {
      // Step 1: Generate cognitive summary
      setLoadingText("Generating your cognitive profile summary...");
      const summaryResponse = await fetch('http://localhost:5000/api/generate-cognitive-summary', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          profile: profileToSend,
          allAnswers: allAnswers
        })
      });
      
      const summaryData = await summaryResponse.json();
      if (summaryData.success) {
        setCognitiveSummary(summaryData.summary);
      }
      
      // Step 2: Get career recommendations
      setLoadingText("Matching careers to your unique profile...");
      const results = await getCareerRecommendations(profileToSend, allAnswers);
      setRecommendations(results);
      setStep(4); // Results
      onAction('complete_assessment');
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  // --- Render Sections ---

  const renderSelectionPills = (list: string[], field: keyof UserProfile, label: string) => (
    <div className="mb-6">
      <label className="block text-sm font-bold text-slate-700 mb-2">{label} <span className="text-slate-400 font-normal">(Pick up to 5)</span></label>
      <div className="flex flex-wrap gap-2">
        {list.map(item => {
          const isSelected = (formData[field] as string[]).includes(item);
          return (
            <button
              key={item}
              onClick={() => toggleSelection(field, item)}
              className={`px-3 py-1.5 rounded-full text-sm font-medium transition-all duration-200 border ${
                isSelected 
                  ? 'bg-brand-600 text-white border-brand-600 shadow-md scale-105' 
                  : 'bg-white text-slate-600 border-slate-200 hover:border-brand-300 hover:bg-brand-50'
              }`}
            >
              {item} {isSelected && '✓'}
            </button>
          )
        })}
      </div>
    </div>
  );

  const renderStep1Profile = () => (
    <div className="max-w-3xl mx-auto animate-fade-in-up">
      <div className="glass p-8 rounded-2xl shadow-xl relative overflow-hidden">
        {/* Decorative bg blobs */}
        <div className="absolute -top-10 -right-10 w-40 h-40 bg-purple-200 rounded-full mix-blend-multiply filter blur-xl opacity-70 animate-blob"></div>
        <div className="absolute -bottom-10 -left-10 w-40 h-40 bg-blue-200 rounded-full mix-blend-multiply filter blur-xl opacity-70 animate-blob animation-delay-2000"></div>

        <div className="relative z-10">
          <div className="mb-8 text-center">
             <h2 className="text-3xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-brand-600 to-accent-600 mb-2">Build Your DNA</h2>
             <p className="text-slate-600">Let's create a digital twin of your interests and capabilities.</p>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
            <div>
               <label className="block text-sm font-bold text-slate-700 mb-1">Your Name</label>
               <input 
                  type="text" 
                  value={formData.name}
                  onChange={(e) => setFormData({...formData, name: e.target.value})}
                  className="w-full px-4 py-2 rounded-lg border border-slate-300 focus:ring-2 focus:ring-brand-500 focus:border-transparent outline-none transition-all"
                  placeholder="e.g. Rahul Sharma"
               />
            </div>
            <div>
               <label className="block text-sm font-bold text-slate-700 mb-1">Grade / Status</label>
               <select 
                  value={formData.grade}
                  onChange={(e) => setFormData({...formData, grade: e.target.value as any})}
                  className="w-full px-4 py-2 rounded-lg border border-slate-300 focus:ring-2 focus:ring-brand-500 outline-none bg-white"
               >
                  <option value="10">Class 10 (Stream Selection)</option>
                  <option value="12">Class 12 (College Prep)</option>
                  <option value="Graduate">Graduate (Career/Masters)</option>
               </select>
            </div>
          </div>

          {/* Conditional Stream Selector */}
          {formData.grade !== '10' && (
             <div className="mb-6">
                <label className="block text-sm font-bold text-slate-700 mb-1">Current Stream</label>
                 <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
                    {[Stream.SCIENCE, Stream.COMMERCE, Stream.ARTS, Stream.VOCATIONAL].map(s => (
                        <button
                           key={s}
                           onClick={() => setFormData({...formData, currentStream: s})}
                           className={`py-2 px-3 rounded-lg text-sm font-medium border ${
                               formData.currentStream === s 
                               ? 'bg-brand-100 border-brand-500 text-brand-800' 
                               : 'bg-slate-50 border-slate-200 text-slate-600 hover:bg-white'
                           }`}
                        >
                            {s}
                        </button>
                    ))}
                 </div>
             </div>
          )}

          <div className="border-t border-slate-200 my-6 pt-6">
            {renderSelectionPills(SUBJECTS, 'favoriteSubjects', 'Favorite Subjects')}
            {renderSelectionPills(HOBBIES, 'hobbies', 'Hobbies & Interests')}
            {renderSelectionPills(SUPERPOWERS, 'superpowers', 'Your Superpowers')}
          </div>

          <div className="mb-8">
            <label className="block text-sm font-bold text-slate-700 mb-2">Passion Pitch <span className="text-slate-400 font-normal">(Optional)</span></label>
            <textarea
               value={formData.openText}
               onChange={(e) => setFormData({...formData, openText: e.target.value})}
               className="w-full px-4 py-3 rounded-lg border border-slate-300 focus:ring-2 focus:ring-brand-500 outline-none text-sm min-h-[80px]"
               placeholder="Tell us about a project you loved, a problem you solved, or what you dream of doing..."
            />
          </div>

          <button 
             onClick={handleGenerateQuestions}
             disabled={!formData.name || formData.favoriteSubjects.length === 0}
             className="w-full py-4 rounded-xl bg-gradient-to-r from-brand-600 to-accent-600 text-white font-bold text-lg shadow-lg hover:shadow-xl transform hover:-translate-y-1 transition-all disabled:opacity-50 disabled:cursor-not-allowed flex items-center justify-center gap-2"
          >
             <BrainCircuit size={24} />
             Start AI Interview
          </button>
        </div>
      </div>
    </div>
  );

  const renderStep2Questions = () => {
    const question = dynamicQuestions[currentQuestionIndex];
    const overallProgress = ((currentSet - 1) * 2 + currentQuestionIndex + 1) / (totalSets * 2) * 100;
    
    return (
      <div className="max-w-2xl mx-auto min-h-[600px] flex flex-col justify-center animate-fade-in-up">
        {/* Set Progress Indicator */}
        <div className="mb-4 text-center">
          <div className="inline-flex items-center gap-2 bg-brand-50 px-4 py-2 rounded-full">
            <span className="text-sm font-bold text-brand-600">Set {currentSet}/{totalSets}</span>
            <span className="text-xs text-slate-500">|</span>
            <span className="text-xs text-slate-600">Question {currentQuestionIndex + 1}/2</span>
          </div>
        </div>
        
        {/* Progress Bar */}
        <div className="w-full bg-slate-200 rounded-full h-2 mb-8 overflow-hidden">
          <div className="bg-brand-500 h-2 rounded-full transition-all duration-500 ease-out" style={{ width: `${overallProgress}%` }}></div>
        </div>

        <div className="glass p-8 rounded-2xl shadow-xl relative border-t-4 border-brand-500">
           <div className="absolute top-4 right-4 text-xs font-bold text-slate-400 uppercase tracking-widest">
              Overall {(currentSet - 1) * 2 + currentQuestionIndex + 1}/{totalSets * 2}
           </div>

           <h3 className="text-2xl font-bold text-slate-800 mb-2 leading-snug">
             {question.text}
           </h3>
           <p className="text-sm text-brand-600 font-medium mb-8 bg-brand-50 inline-block px-3 py-1 rounded-full">
             Analysing: {question.traitMeasured}
           </p>

           <div className="space-y-3">
             {question.options.map((option, idx) => {
               const isMulti = question.type === 'multi_choice';
               const currentVal = questionAnswers[question.id];
               const isSelected = isMulti 
                 ? (currentVal as string[] || []).includes(option)
                 : currentVal === option;

               return (
                 <button
                   key={idx}
                   onClick={() => {
                     if (isMulti) {
                        const prev = (currentVal as string[]) || [];
                        const newVal = prev.includes(option) ? prev.filter(p => p !== option) : [...prev, option];
                        setQuestionAnswers({...questionAnswers, [question.id]: newVal});
                     } else {
                        setQuestionAnswers({...questionAnswers, [question.id]: option});
                        // Auto advance for single choice after small delay
                        // setTimeout(handleNextQuestion, 400); // Optional: disabled to let user confirm
                     }
                   }}
                   className={`w-full text-left p-4 rounded-xl border-2 transition-all duration-200 flex items-center justify-between group ${
                     isSelected
                       ? 'border-brand-500 bg-brand-50 text-brand-900 shadow-md'
                       : 'border-slate-100 bg-white text-slate-600 hover:border-brand-200 hover:bg-slate-50'
                   }`}
                 >
                   <span className="font-medium">{option}</span>
                   <div className={`w-5 h-5 rounded-full border-2 flex items-center justify-center ${
                      isSelected ? 'border-brand-500 bg-brand-500 text-white' : 'border-slate-300 group-hover:border-brand-400'
                   }`}>
                      {isSelected && <CheckCircle size={14} />}
                   </div>
                 </button>
               );
             })}
           </div>

           <div className="mt-8 flex justify-between items-center">
              <button 
                 onClick={() => setCurrentQuestionIndex(prev => Math.max(0, prev - 1))}
                 disabled={currentQuestionIndex === 0}
                 className="text-slate-400 hover:text-slate-600 disabled:opacity-30"
              >
                 <ChevronLeft size={24} />
              </button>
              
              <button
                 onClick={handleNextQuestion}
                 disabled={!questionAnswers[question.id] || (Array.isArray(questionAnswers[question.id]) && (questionAnswers[question.id] as string[]).length === 0)}
                 className="bg-slate-900 text-white px-8 py-3 rounded-full font-bold hover:bg-brand-600 transition-colors disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
              >
                 {currentQuestionIndex === dynamicQuestions.length - 1 ? 'Finish' : 'Next'} <ChevronRight size={18} />
              </button>
           </div>
        </div>
      </div>
    );
  };

  const renderStep3Loading = () => (
    <div className="flex flex-col items-center justify-center py-20 animate-fade-in-up text-center">
      <div className="relative">
         <div className="w-24 h-24 border-4 border-slate-200 rounded-full"></div>
         <div className="w-24 h-24 border-4 border-transparent border-t-brand-500 rounded-full animate-spin absolute top-0 left-0"></div>
         <BrainCircuit className="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 text-brand-600" size={32} />
      </div>
      <h3 className="text-2xl font-bold text-slate-800 mt-8 mb-2">{loadingText}</h3>
      <div className="max-w-md mx-auto space-y-2 text-slate-500">
         <p>Synthesizing your interests with market trends...</p>
         <p className="text-sm">Connecting to Govt. College Database...</p>
      </div>
    </div>
  );

  const renderStep4Results = () => (
    <div className="animate-fade-in-up pb-12">
      <div className="text-center mb-12">
         <div className="inline-block p-2 bg-green-100 text-green-700 rounded-full mb-4">
            <CheckCircle className="inline-block mr-2" size={20}/> Analysis Complete
         </div>
         <h2 className="text-4xl font-extrabold text-slate-900 mb-4">Your Future Roadmap</h2>
         <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            Based on your DNA, we found 3 paths that balance your passion, skills, and market demand.
         </p>
      </div>

      {/* Cognitive Summary Section */}
      {cognitiveSummary && (
        <div className="max-w-4xl mx-auto mb-12 glass p-8 rounded-2xl shadow-lg border-t-4 border-purple-500">
          <div className="flex items-center gap-3 mb-6">
            <BrainCircuit className="text-purple-600" size={32} />
            <h3 className="text-2xl font-bold text-slate-900">Your Cognitive Profile</h3>
          </div>
          
          <div className="grid md:grid-cols-2 gap-6">
            <div className="bg-white p-5 rounded-xl shadow-sm">
              <h4 className="font-bold text-sm uppercase text-purple-600 mb-2">Thinking Style</h4>
              <p className="text-slate-700">{cognitiveSummary.thinkingStyle}</p>
            </div>
            
            <div className="bg-white p-5 rounded-xl shadow-sm">
              <h4 className="font-bold text-sm uppercase text-purple-600 mb-2">Hidden Talents</h4>
              <ul className="list-disc list-inside text-slate-700 text-sm space-y-1">
                {cognitiveSummary.hiddenTalents?.map((talent: string, i: number) => (
                  <li key={i}>{talent}</li>
                ))}
              </ul>
            </div>
            
            <div className="bg-white p-5 rounded-xl shadow-sm">
              <h4 className="font-bold text-sm uppercase text-purple-600 mb-2">Key Motivations</h4>
              <ul className="list-disc list-inside text-slate-700 text-sm space-y-1">
                {cognitiveSummary.motivationDrivers?.map((driver: string, i: number) => (
                  <li key={i}>{driver}</li>
                ))}
              </ul>
            </div>
            
            <div className="bg-white p-5 rounded-xl shadow-sm">
              <h4 className="font-bold text-sm uppercase text-purple-600 mb-2">Cognitive Strengths</h4>
              <ul className="list-disc list-inside text-slate-700 text-sm space-y-1">
                {cognitiveSummary.cognitiveStrengths?.map((strength: string, i: number) => (
                  <li key={i}>{strength}</li>
                ))}
              </ul>
            </div>
          </div>
          
          <div className="mt-6 bg-purple-50 p-5 rounded-xl">
            <h4 className="font-bold text-sm uppercase text-purple-600 mb-2">Career Fit Summary</h4>
            <p className="text-slate-700">{cognitiveSummary.careerFitSummary}</p>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
         {/* Left Col: Main Cards */}
         <div className="lg:col-span-2 space-y-8">
            {recommendations.map((rec, index) => (
               <div key={rec.id} className="glass rounded-2xl p-0 shadow-lg card-hover-3d overflow-hidden border-t-4 border-brand-500 group">
                  {/* Header */}
                  <div className="p-6 bg-gradient-to-r from-white to-slate-50 border-b border-slate-100">
                     <div className="flex justify-between items-start">
                        <div>
                           <div className="flex items-center gap-3 mb-2">
                              <span className="bg-slate-900 text-white text-xs font-bold px-3 py-1 rounded-full uppercase tracking-wide">
                                 Rank #{index + 1}
                              </span>
                              <span className="text-sm text-slate-500 font-medium">{rec.requiredStream} Stream</span>
                           </div>
                           <h3 className="text-2xl font-bold text-slate-900 group-hover:text-brand-600 transition-colors">
                              {rec.title}
                           </h3>
                        </div>
                        <div className="text-center">
                           <div className="relative inline-flex items-center justify-center">
                              <svg className="w-16 h-16">
                                 <circle className="text-slate-200" strokeWidth="4" stroke="currentColor" fill="transparent" r="28" cx="32" cy="32"/>
                                 <circle className="text-brand-500" strokeWidth="4" strokeDasharray={175} strokeDashoffset={175 - (175 * rec.matchScore) / 100} strokeLinecap="round" stroke="currentColor" fill="transparent" r="28" cx="32" cy="32" transform="rotate(-90 32 32)"/>
                              </svg>
                              <span className="absolute text-sm font-bold text-brand-700">{rec.matchScore}%</span>
                           </div>
                           <p className="text-xs text-slate-400 mt-1">Match</p>
                        </div>
                     </div>
                     <p className="mt-4 text-slate-600 leading-relaxed">{rec.rationale}</p>
                  </div>

                  {/* Body Content */}
                  <div className="p-6">
                     <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
                        <div className="bg-green-50 p-4 rounded-xl border border-green-100">
                           <h4 className="flex items-center text-green-800 font-bold mb-3">
                              <TrendingUp size={18} className="mr-2"/> Future Outlook
                           </h4>
                           <p className="text-sm text-green-700 mb-2 font-medium">{rec.outlook}</p>
                           <div className="space-y-2">
                              {rec.realityCheck.pros.slice(0, 2).map((pro, i) => (
                                 <div key={i} className="flex items-start text-xs text-slate-600">
                                    <div className="min-w-[4px] h-[4px] bg-green-500 rounded-full mt-1.5 mr-2"></div>
                                    {pro}
                                 </div>
                              ))}
                           </div>
                        </div>

                        <div className="bg-red-50 p-4 rounded-xl border border-red-100">
                           <h4 className="flex items-center text-red-800 font-bold mb-3">
                              <AlertTriangle size={18} className="mr-2"/> Reality Check
                           </h4>
                           <div className="space-y-2">
                              {rec.realityCheck.cons.slice(0, 2).map((con, i) => (
                                 <div key={i} className="flex items-start text-xs text-slate-600">
                                    <div className="min-w-[4px] h-[4px] bg-red-500 rounded-full mt-1.5 mr-2"></div>
                                    {con}
                                 </div>
                              ))}
                           </div>
                        </div>
                     </div>

                     {/* Next Steps Section */}
                     <div className="bg-gradient-to-r from-cyan-50 to-blue-50 p-5 rounded-xl border border-cyan-200 mb-6">
                        <h4 className="font-bold text-cyan-900 mb-3">🚀 Your Next Steps</h4>
                        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
                           <button
                              onClick={() => window.location.href = '/exams'}
                              className="px-4 py-3 bg-white border-2 border-cyan-500 text-cyan-700 rounded-lg font-bold hover:bg-cyan-500 hover:text-white transition-all text-sm"
                           >
                              📚 View Required Exams
                           </button>
                           <button
                              onClick={() => window.location.href = '/roadmap'}
                              className="px-4 py-3 bg-cyan-500 text-white rounded-lg font-bold hover:bg-cyan-600 transition-all text-sm shadow-lg"
                           >
                              🗺️ Generate Study Roadmap
                           </button>
                        </div>
                        <p className="text-xs text-cyan-700 mt-3 italic">
                           Stop wondering "what next?" - we'll show you the exact path.
                        </p>
                     </div>

                     {/* Skill Gap */}
                     <div className="mb-6">
                        <h4 className="text-sm font-bold text-slate-700 mb-2 uppercase tracking-wide">Skill Gap to Bridge</h4>
                        <div className="flex flex-wrap gap-2">
                           {rec.skillGap.map((skill, i) => (
                              <span key={i} className="px-3 py-1 bg-slate-100 border border-slate-200 text-slate-600 text-xs rounded-full font-medium">
                                 {skill}
                              </span>
                           ))}
                        </div>
                     </div>

                     {/* Day in Life Toggle */}
                     <button 
                        onClick={() => {
                           setExpandedDayInLife(expandedDayInLife === rec.id ? null : rec.id);
                           if(expandedDayInLife !== rec.id) onAction('view_day_in_life');
                        }}
                        className="w-full py-3 bg-brand-50 hover:bg-brand-100 text-brand-700 rounded-xl font-bold text-sm transition-colors flex items-center justify-center gap-2"
                     >
                        {expandedDayInLife === rec.id ? 'Close Simulation' : 'Simulate "Day in the Life"'}
                        {expandedDayInLife !== rec.id && <Play size={16} fill="currentColor"/>}
                     </button>

                     {/* Expanded Content */}
                     {expandedDayInLife === rec.id && (
                        <div className="mt-4 animate-fade-in-up bg-slate-800 text-white p-6 rounded-xl relative overflow-hidden">
                           <div className="absolute top-0 right-0 w-32 h-32 bg-brand-500 opacity-20 rounded-full filter blur-2xl"></div>
                           
                           <h4 className="font-bold text-lg mb-6 flex items-center gap-2 relative z-10">
                              <Clock className="text-brand-400"/> 24 Hours as a {rec.title}
                           </h4>
                           
                           <div className="relative z-10 space-y-6 border-l-2 border-slate-600 pl-6 ml-2">
                              <div className="relative">
                                 <div className="absolute -left-[31px] top-1 w-4 h-4 rounded-full bg-yellow-400 border-4 border-slate-800"></div>
                                 <p className="text-xs text-yellow-400 font-bold uppercase mb-1">Morning</p>
                                 <p className="text-sm text-slate-300">{rec.dayInTheLife.morning}</p>
                              </div>
                              <div className="relative">
                                 <div className="absolute -left-[31px] top-1 w-4 h-4 rounded-full bg-orange-400 border-4 border-slate-800"></div>
                                 <p className="text-xs text-orange-400 font-bold uppercase mb-1">Afternoon</p>
                                 <p className="text-sm text-slate-300">{rec.dayInTheLife.afternoon}</p>
                              </div>
                              <div className="relative">
                                 <div className="absolute -left-[31px] top-1 w-4 h-4 rounded-full bg-indigo-400 border-4 border-slate-800"></div>
                                 <p className="text-xs text-indigo-400 font-bold uppercase mb-1">Evening</p>
                                 <p className="text-sm text-slate-300">{rec.dayInTheLife.evening}</p>
                              </div>
                           </div>
                           
                           <div className="mt-6 pt-4 border-t border-slate-700 flex justify-between items-center text-sm">
                              <span className="text-slate-400">Work-Life Score:</span>
                              <span className="font-bold text-brand-300">{rec.dayInTheLife.workLifeBalance}</span>
                           </div>
                        </div>
                     )}
                  </div>
               </div>
            ))}
         </div>

         {/* Right Col: Stats & Graphs */}
         <div className="space-y-6">
            <div className="glass p-6 rounded-2xl shadow-sm">
               <h3 className="font-bold text-slate-800 mb-4 flex items-center gap-2">
                  <Star className="text-yellow-500" size={20} fill="currentColor"/> 
                  Ikigai Analysis
               </h3>
               <div className="h-64">
                  <MatchScoreChart recommendations={recommendations} />
               </div>
               <p className="text-xs text-slate-500 text-center mt-2">
                  How these careers align with your inherent traits.
               </p>
            </div>

            <div className="glass p-6 rounded-2xl shadow-sm">
               <h3 className="font-bold text-slate-800 mb-4 flex items-center gap-2">
                  <BookOpen className="text-brand-500" size={20}/> 
                  Education Path
               </h3>
               <div className="space-y-4">
                  {recommendations[0] && (
                     <>
                        <p className="text-sm text-slate-600 mb-2">
                           Top recommended path for <span className="font-bold text-slate-800">{recommendations[0].title}</span>:
                        </p>
                        <div className="space-y-2">
                           {recommendations[0].degreePaths.map((degree, i) => (
                              <div key={i} className="flex items-center p-3 bg-white rounded-lg border border-slate-200">
                                 <div className="w-8 h-8 rounded-full bg-brand-100 text-brand-600 flex items-center justify-center font-bold text-xs mr-3">
                                    {i + 1}
                                 </div>
                                 <span className="text-sm font-medium text-slate-700">{degree}</span>
                              </div>
                           ))}
                        </div>
                     </>
                  )}
               </div>
            </div>
         </div>
      </div>
      
      <div className="mt-12 text-center">
         <button 
            onClick={() => { setStep(1); setQuestionAnswers({}); setRecommendations([]); }}
            className="text-slate-500 hover:text-brand-600 font-medium underline underline-offset-4"
         >
            Start New Profile
         </button>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-50 via-blue-50 to-purple-50 py-12 px-4 relative">
       {/* Background Elements */}
       <div className="fixed top-0 left-0 w-full h-full overflow-hidden pointer-events-none z-0">
          <div className="absolute top-[10%] left-[10%] w-96 h-96 bg-brand-200 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob"></div>
          <div className="absolute top-[20%] right-[10%] w-96 h-96 bg-purple-200 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-2000"></div>
          <div className="absolute -bottom-[10%] left-[30%] w-96 h-96 bg-pink-200 rounded-full mix-blend-multiply filter blur-3xl opacity-20 animate-blob animation-delay-4000"></div>
       </div>

       <div className="relative z-10">
         {step === 1 && renderStep1Profile()}
         {step === 2 && renderStep2Questions()}
         {step === 3 && renderStep3Loading()}
         {step === 4 && renderStep4Results()}
       </div>
    </div>
  );
};