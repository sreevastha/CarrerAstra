import React, { useState, useEffect } from 'react';
import { DollarSign, BookOpen, ExternalLink, Calendar, Users, Award, Youtube, FileText, Search } from 'lucide-react';

interface Scholarship {
  id: string;
  name: string;
  fullName: string;
  provider: string;
  category: string;
  level: string;
  officialWebsite: string;
  description: string;
  sarcasticNote: string;
  eligibility: any;
  benefits: any;
  deadline: string;
  realityCheck?: string;
}

interface Resource {
  channel?: string;
  name?: string;
  url: string;
  subjects?: string[];
  note?: string;
  recommended?: boolean;
}

export const Scholarships: React.FC = () => {
  const [scholarships, setScholarships] = useState<Scholarship[]>([]);
  const [resources, setResources] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [activeTab, setActiveTab] = useState<'scholarships' | 'resources'>('scholarships');
  const [selectedExam, setSelectedExam] = useState('jee-main');

  const examOptions = [
    { id: 'jee-main', name: 'JEE Main' },
    { id: 'neet-ug', name: 'NEET UG' },
    { id: 'clat', name: 'CLAT' },
    { id: 'cuet', name: 'CUET' },
    { id: 'upsc-cse', name: 'UPSC CSE' },
    { id: 'ssc-cgl', name: 'SSC CGL' },
    { id: 'gate', name: 'GATE' },
    { id: 'cat', name: 'CAT' }
  ];

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      
      // Fetch scholarships (GET all)
      const scholarshipRes = await fetch('http://localhost:5000/api/scholarships');
      const scholarshipData = await scholarshipRes.json();
      console.log('Scholarships response:', scholarshipData);
      if (scholarshipData.success) {
        setScholarships(scholarshipData.scholarships);
      } else {
        console.error('Failed to load scholarships:', scholarshipData);
      }
    } catch (error) {
      console.error('Error fetching data:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchResources = async (examId: string) => {
    try {
      const res = await fetch(`http://localhost:5000/api/exam/${examId}`);
      const data = await res.json();
      if (data.success && data.resources) {
        setResources(data.resources);
      }
    } catch (error) {
      console.error('Error fetching resources:', error);
    }
  };

  useEffect(() => {
    if (activeTab === 'resources') {
      fetchResources(selectedExam);
    }
  }, [activeTab, selectedExam]);

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="text-center">
          <div className="animate-spin w-16 h-16 border-4 border-green-500 border-t-transparent rounded-full mx-auto mb-4"></div>
          <p className="text-slate-600 text-lg">Loading free money... 💰</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-50 py-12">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="text-center mb-12">
          <h1 className="heading-font text-5xl font-bold text-slate-900 mb-4">
            <span className="text-green-600">FREE MONEY</span> &amp; RESOURCES
          </h1>
          <p className="text-xl text-slate-600 max-w-3xl mx-auto">
            Scholarships you actually qualify for + study resources that don't cost ₹2 lakhs
          </p>
          <p className="text-sm text-slate-500 mt-2 italic">
            (Because coaching mafia shouldn't be the only option)
          </p>
        </div>

        {/* Tabs */}
        <div className="flex justify-center gap-4 mb-8">
          <button
            onClick={() => setActiveTab('scholarships')}
            className={`px-8 py-4 rounded-xl font-bold text-lg transition-all flex items-center gap-2 ${
              activeTab === 'scholarships'
                ? 'bg-green-500 text-white shadow-lg'
                : 'bg-white text-slate-600 border-2 border-slate-200 hover:border-green-500'
            }`}
          >
            <DollarSign className="w-5 h-5" />
            Scholarships ({scholarships.length})
          </button>
          <button
            onClick={() => setActiveTab('resources')}
            className={`px-8 py-4 rounded-xl font-bold text-lg transition-all flex items-center gap-2 ${
              activeTab === 'resources'
                ? 'bg-purple-500 text-white shadow-lg'
                : 'bg-white text-slate-600 border-2 border-slate-200 hover:border-purple-500'
            }`}
          >
            <BookOpen className="w-5 h-5" />
            Study Resources
          </button>
        </div>

        {/* Scholarships Tab */}
        {activeTab === 'scholarships' && (
          <div className="space-y-6">
            {/* Info Banner */}
            <div className="bg-gradient-to-r from-green-500 to-emerald-600 rounded-2xl p-6 text-white">
              <h3 className="font-bold text-xl mb-2">💡 Pro Tip</h3>
              <p>Apply to ALL scholarships you qualify for. More applications = higher chances. Don't be lazy. This is free money!</p>
            </div>

            {/* Scholarship Cards */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {scholarships.map((scholarship) => (
                <div
                  key={scholarship.id}
                  className="bg-white rounded-2xl border border-slate-200 p-6 hover:shadow-xl transition-all hover:-translate-y-1"
                >
                  {/* Header */}
                  <div className="flex justify-between items-start mb-4">
                    <div>
                      <h3 className="heading-font text-xl font-bold text-slate-900 mb-1">{scholarship.name}</h3>
                      <p className="text-sm text-slate-500">{scholarship.provider}</p>
                    </div>
                    <span className="px-3 py-1 bg-green-100 text-green-700 rounded-full text-xs font-bold">
                      {scholarship.category}
                    </span>
                  </div>

                  {/* Description */}
                  <p className="text-slate-700 mb-3">{scholarship.description}</p>

                  {/* Sarcastic Note */}
                  {scholarship.sarcasticNote && (
                    <div className="bg-yellow-50 border-l-4 border-yellow-400 p-3 mb-4">
                      <p className="text-sm text-yellow-800 italic">💡 {scholarship.sarcasticNote}</p>
                    </div>
                  )}

                  {/* Benefits */}
                  {scholarship.benefits && (
                    <div className="bg-green-50 rounded-xl p-4 mb-4">
                      <h4 className="font-bold text-green-800 mb-2 flex items-center gap-2">
                        <Award className="w-4 h-4" />
                        Benefits
                      </h4>
                      <div className="space-y-1 text-sm text-green-700">
                        <p><span className="font-bold">Amount:</span> {scholarship.benefits.amount}</p>
                        <p><span className="font-bold">Duration:</span> {scholarship.benefits.duration}</p>
                        {scholarship.benefits.totalValue && (
                          <p><span className="font-bold">Total Value:</span> {scholarship.benefits.totalValue}</p>
                        )}
                      </div>
                    </div>
                  )}

                  {/* Eligibility */}
                  {scholarship.eligibility && (
                    <div className="bg-blue-50 rounded-xl p-4 mb-4">
                      <h4 className="font-bold text-blue-800 mb-2 flex items-center gap-2">
                        <Users className="w-4 h-4" />
                        Eligibility
                      </h4>
                      <div className="space-y-1 text-sm text-blue-700">
                        {scholarship.eligibility.criteria && <p>• {scholarship.eligibility.criteria}</p>}
                        {scholarship.eligibility.familyIncome && <p>• Income: {scholarship.eligibility.familyIncome}</p>}
                      </div>
                    </div>
                  )}

                  {/* Deadline & Apply */}
                  <div className="flex items-center justify-between mt-4">
                    {scholarship.deadline && (
                      <div className="flex items-center gap-2 text-sm text-red-600">
                        <Calendar className="w-4 h-4" />
                        Deadline: {scholarship.deadline}
                      </div>
                    )}
                    <a
                      href={scholarship.officialWebsite}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="px-4 py-2 bg-green-500 text-white rounded-lg font-bold hover:bg-green-600 transition-all flex items-center gap-2"
                    >
                      Apply Now <ExternalLink className="w-4 h-4" />
                    </a>
                  </div>
                </div>
              ))}
            </div>

            {scholarships.length === 0 && (
              <div className="text-center py-12 bg-white rounded-2xl border border-slate-200">
                <DollarSign className="w-16 h-16 text-slate-400 mx-auto mb-4" />
                <p className="text-xl text-slate-600">Loading scholarships...</p>
                <p className="text-sm text-slate-500 mt-2">Make sure backend is running on port 5000</p>
              </div>
            )}
          </div>
        )}

        {/* Resources Tab */}
        {activeTab === 'resources' && (
          <div className="space-y-6">
            {/* Exam Selector */}
            <div className="bg-white rounded-2xl border border-slate-200 p-6">
              <h3 className="font-bold text-lg text-slate-900 mb-4">Select Your Exam</h3>
              <div className="flex flex-wrap gap-3">
                {examOptions.map((exam) => (
                  <button
                    key={exam.id}
                    onClick={() => setSelectedExam(exam.id)}
                    className={`px-4 py-2 rounded-lg font-bold transition-all ${
                      selectedExam === exam.id
                        ? 'bg-purple-500 text-white'
                        : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                    }`}
                  >
                    {exam.name}
                  </button>
                ))}
              </div>
            </div>

            {/* Resources Grid */}
            {resources ? (
              <div className="space-y-8">
                {/* YouTube Channels */}
                {resources.youtube && resources.youtube.length > 0 && (
                  <div>
                    <h3 className="heading-font text-2xl font-bold text-slate-900 mb-4 flex items-center gap-2">
                      <Youtube className="w-6 h-6 text-red-500" />
                      YouTube Channels (FREE)
                    </h3>
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {resources.youtube.map((channel: Resource, index: number) => (
                        <a
                          key={index}
                          href={channel.url}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="bg-white rounded-xl border border-slate-200 p-4 hover:shadow-lg transition-all hover:-translate-y-1 group"
                        >
                          <div className="flex items-start justify-between mb-2">
                            <h4 className="font-bold text-slate-900 group-hover:text-red-600 transition-colors">
                              {channel.channel}
                            </h4>
                            {channel.recommended && (
                              <span className="px-2 py-1 bg-yellow-100 text-yellow-700 rounded text-xs font-bold">
                                ⭐ Top Pick
                              </span>
                            )}
                          </div>
                          {channel.subjects && (
                            <div className="flex flex-wrap gap-1 mb-2">
                              {channel.subjects.map((subj: string, i: number) => (
                                <span key={i} className="px-2 py-0.5 bg-purple-100 text-purple-700 rounded text-xs">
                                  {subj}
                                </span>
                              ))}
                            </div>
                          )}
                          {channel.note && (
                            <p className="text-sm text-slate-600 italic">{channel.note}</p>
                          )}
                        </a>
                      ))}
                    </div>
                  </div>
                )}

                {/* Books */}
                {resources.books && resources.books.length > 0 && (
                  <div>
                    <h3 className="heading-font text-2xl font-bold text-slate-900 mb-4 flex items-center gap-2">
                      <FileText className="w-6 h-6 text-blue-500" />
                      Recommended Books
                    </h3>
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {resources.books.map((subject: any, index: number) => (
                        <div key={index} className="bg-white rounded-xl border border-slate-200 p-4">
                          <h4 className="font-bold text-blue-800 mb-3">{subject.subject}</h4>
                          <div className="space-y-2">
                            {subject.books?.map((book: any, i: number) => (
                              <div key={i} className="flex items-start gap-2">
                                <span className={`text-xs px-2 py-0.5 rounded ${book.essential ? 'bg-green-100 text-green-700' : 'bg-slate-100 text-slate-600'}`}>
                                  {book.essential ? 'Essential' : 'Optional'}
                                </span>
                                <div>
                                  <p className="text-sm text-slate-900 font-medium">{book.name}</p>
                                  <p className="text-xs text-slate-500">{book.price}</p>
                                </div>
                              </div>
                            ))}
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {/* Mock Tests */}
                {resources.freeMockTests && resources.freeMockTests.length > 0 && (
                  <div>
                    <h3 className="heading-font text-2xl font-bold text-slate-900 mb-4 flex items-center gap-2">
                      <Search className="w-6 h-6 text-green-500" />
                      Free Mock Tests
                    </h3>
                    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                      {resources.freeMockTests.map((test: any, index: number) => (
                        <a
                          key={index}
                          href={test.url}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="bg-white rounded-xl border border-slate-200 p-4 hover:shadow-lg transition-all group"
                        >
                          <h4 className="font-bold text-slate-900 group-hover:text-green-600 mb-2">{test.platform}</h4>
                          <p className="text-sm text-slate-600 mb-2">{test.tests}</p>
                          <span className="px-2 py-1 bg-green-100 text-green-700 rounded text-xs font-bold">{test.cost}</span>
                          {test.note && <p className="text-xs text-slate-500 mt-2 italic">{test.note}</p>}
                        </a>
                      ))}
                    </div>
                  </div>
                )}

                {/* NCERT */}
                {resources.ncert && (
                  <div className="bg-gradient-to-r from-blue-500 to-indigo-600 rounded-2xl p-6 text-white">
                    <h3 className="font-bold text-xl mb-2">📚 NCERT - Your Bible</h3>
                    <p className="mb-3">{resources.ncert.note}</p>
                    <a 
                      href={resources.ncert.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-2 px-4 py-2 bg-white text-blue-600 rounded-lg font-bold hover:bg-blue-50 transition-all"
                    >
                      Download NCERT PDFs <ExternalLink className="w-4 h-4" />
                    </a>
                  </div>
                )}

                {/* Total Cost */}
                {resources.totalEstimatedCost && (
                  <div className="bg-green-50 border-2 border-green-200 rounded-2xl p-6 text-center">
                    <h3 className="font-bold text-2xl text-green-800 mb-2">💰 Total Estimated Cost</h3>
                    <p className="text-4xl font-bold text-green-600">{resources.totalEstimatedCost}</p>
                    <p className="text-sm text-green-700 mt-2">Yes, you can prepare without coaching. Don't let anyone tell you otherwise.</p>
                  </div>
                )}
              </div>
            ) : (
              <div className="text-center py-12 bg-white rounded-2xl border border-slate-200">
                <BookOpen className="w-16 h-16 text-slate-400 mx-auto mb-4" />
                <p className="text-xl text-slate-600">Select an exam to view resources</p>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
};

