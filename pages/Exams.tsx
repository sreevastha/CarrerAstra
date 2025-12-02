import React, { useState, useEffect } from 'react';
import { Calendar, BookOpen, TrendingUp, AlertCircle, Search, Filter, Clock, DollarSign, Target } from 'lucide-react';

interface Exam {
  id: string;
  name: string;
  fullName: string;
  category: string;
  level: string;
  officialWebsite: string;
  description: string;
  sarcasticNote: string;
  difficultyLevel: string;
  prepTime: string;
  realityCheck: string;
  importantDates: any;
  daysUntilExam?: number;
  examDateFormatted?: string;
}

export const Exams: React.FC = () => {
  const [exams, setExams] = useState<Exam[]>([]);
  const [filteredExams, setFilteredExams] = useState<Exam[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [searchQuery, setSearchQuery] = useState('');
  const [viewMode, setViewMode] = useState<'all' | 'upcoming'>('all');

  const categories = ['All', 'Engineering', 'Medical', 'Law', 'Management', 'Government Jobs', 'Design'];

  useEffect(() => {
    fetchExams();
  }, [viewMode]);

  const fetchExams = async () => {
    try {
      setLoading(true);
      const url = viewMode === 'upcoming' 
        ? 'http://localhost:5000/api/exams/upcoming'
        : 'http://localhost:5000/api/exams';
      
      const response = await fetch(url);
      const data = await response.json();
      
      if (data.success) {
        const examList = viewMode === 'upcoming' ? data.upcomingExams : data.exams;
        setExams(examList);
        setFilteredExams(examList);
      }
    } catch (error) {
      console.error('Error fetching exams:', error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    let filtered = exams;

    if (selectedCategory !== 'All') {
      filtered = filtered.filter(exam => exam.category === selectedCategory);
    }

    if (searchQuery) {
      filtered = filtered.filter(exam =>
        exam.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
        exam.fullName.toLowerCase().includes(searchQuery.toLowerCase())
      );
    }

    setFilteredExams(filtered);
  }, [selectedCategory, searchQuery, exams]);

  const getDifficultyColor = (difficulty: string) => {
    const level = difficulty.toLowerCase();
    if (level.includes('high') || level.includes('extreme')) return 'text-red-500 bg-red-100';
    if (level.includes('medium')) return 'text-yellow-600 bg-yellow-100';
    return 'text-green-600 bg-green-100';
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="animate-spin w-16 h-16 border-4 border-cyan-500 border-t-transparent rounded-full mx-auto mb-4"></div>
          <p className="text-slate-600 text-lg">Loading exams... (Yes, there are a LOT of them)</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-50 py-12">
      {/* Header */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 mb-12">
        <div className="text-center mb-8">
          <h1 className="heading-font text-5xl font-bold text-slate-900 mb-4">
            ENTRANCE EXAMS <span className="text-cyan-600">DATABASE</span>
          </h1>
          <p className="text-xl text-slate-600 max-w-3xl mx-auto">
            Every major exam you need to know about. <span className="font-bold text-slate-900">With actual dates</span>, 
            not vague "coming soon" BS.
          </p>
          <p className="text-sm text-slate-500 mt-2 italic">
            (And yes, we added sarcastic notes because exam prep is stressful enough)
          </p>
        </div>

        {/* View Mode Toggle */}
        <div className="flex justify-center gap-4 mb-8">
          <button
            onClick={() => setViewMode('all')}
            className={`px-6 py-3 rounded-full font-bold transition-all ${
              viewMode === 'all'
                ? 'bg-cyan-500 text-white shadow-lg'
                : 'bg-white text-slate-600 border border-slate-300 hover:border-cyan-500'
            }`}
          >
            All Exams ({exams.length})
          </button>
          <button
            onClick={() => setViewMode('upcoming')}
            className={`px-6 py-3 rounded-full font-bold transition-all ${
              viewMode === 'upcoming'
                ? 'bg-cyan-500 text-white shadow-lg'
                : 'bg-white text-slate-600 border border-slate-300 hover:border-cyan-500'
            }`}
          >
            <Clock className="inline-block w-5 h-5 mr-2" />
            Upcoming (Next 6 Months)
          </button>
        </div>

        {/* Search and Filter */}
        <div className="flex flex-col md:flex-row gap-4 mb-8">
          <div className="flex-1 relative">
            <Search className="absolute left-4 top-1/2 transform -translate-y-1/2 text-slate-400 w-5 h-5" />
            <input
              type="text"
              placeholder="Search exams... (JEE, NEET, CLAT, etc.)"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full pl-12 pr-4 py-3 border border-slate-300 rounded-xl focus:ring-2 focus:ring-cyan-500 focus:border-transparent"
            />
          </div>
          <select
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="px-6 py-3 border border-slate-300 rounded-xl focus:ring-2 focus:ring-cyan-500 focus:border-transparent bg-white font-medium"
          >
            {categories.map(cat => (
              <option key={cat} value={cat}>{cat}</option>
            ))}
          </select>
        </div>

        {filteredExams.length === 0 && (
          <div className="text-center py-12 bg-white rounded-2xl border border-slate-200">
            <AlertCircle className="w-16 h-16 text-slate-400 mx-auto mb-4" />
            <p className="text-xl text-slate-600">No exams found. Try different filters.</p>
            <p className="text-sm text-slate-500 mt-2">(Or maybe you spelled it wrong. Just saying.)</p>
          </div>
        )}

        {/* Exams Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {filteredExams.map((exam, index) => (
            <div
              key={exam.id}
              className="bg-white rounded-2xl border border-slate-200 p-6 hover:shadow-xl transition-all duration-300 hover:-translate-y-1"
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              {/* Header */}
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="heading-font text-2xl font-bold text-slate-900 mb-1">{exam.name}</h3>
                  <p className="text-sm text-slate-500">{exam.fullName}</p>
                </div>
                <div className="flex flex-col gap-2 items-end">
                  <span className="px-3 py-1 bg-cyan-100 text-cyan-700 rounded-full text-xs font-bold">
                    {exam.category}
                  </span>
                  <span className={`px-3 py-1 rounded-full text-xs font-bold ${getDifficultyColor(exam.difficultyLevel)}`}>
                    {exam.difficultyLevel}
                  </span>
                </div>
              </div>

              {/* Countdown (if upcoming) */}
              {exam.daysUntilExam !== undefined && (
                <div className="mb-4 p-3 bg-gradient-to-r from-cyan-50 to-blue-50 rounded-lg border border-cyan-200">
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-2">
                      <Clock className="w-5 h-5 text-cyan-600" />
                      <span className="font-bold text-slate-900">{exam.daysUntilExam} days left</span>
                    </div>
                    <span className="text-sm text-slate-600">{exam.examDateFormatted}</span>
                  </div>
                </div>
              )}

              {/* Description */}
              <p className="text-slate-700 mb-3">{exam.description}</p>

              {/* Sarcastic Note */}
              <div className="bg-yellow-50 border-l-4 border-yellow-400 p-3 mb-4">
                <p className="text-sm text-yellow-800 italic">💡 {exam.sarcasticNote}</p>
              </div>

              {/* Reality Check */}
              <div className="bg-red-50 border-l-4 border-red-400 p-3 mb-4">
                <p className="text-sm text-red-800 font-medium">⚠️ Reality Check: {exam.realityCheck}</p>
              </div>

              {/* Quick Stats */}
              <div className="grid grid-cols-2 gap-4 mb-4">
                <div className="flex items-center gap-2">
                  <Clock className="w-4 h-4 text-slate-500" />
                  <span className="text-sm text-slate-600">Prep: {exam.prepTime}</span>
                </div>
                <div className="flex items-center gap-2">
                  <Target className="w-4 h-4 text-slate-500" />
                  <span className="text-sm text-slate-600">{exam.level}</span>
                </div>
              </div>

              {/* Actions */}
              <div className="flex gap-3">
                <a
                  href={exam.officialWebsite}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex-1 px-4 py-2 bg-cyan-500 text-white rounded-lg font-bold text-center hover:bg-cyan-600 transition-all"
                >
                  Official Website →
                </a>
                <button
                  className="px-4 py-2 border border-cyan-500 text-cyan-600 rounded-lg font-bold hover:bg-cyan-50 transition-all"
                >
                  View Details
                </button>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

