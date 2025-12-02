import React from 'react';
import { ArrowRight, BookOpen, Target, Users, TrendingUp, Sparkles, BrainCircuit } from 'lucide-react';
import { SalaryTrendChart } from '../components/Visualizations';

export const Home: React.FC<{ onNavigate: (page: string) => void }> = ({ onNavigate }) => {
  return (
    <div className="overflow-hidden">
      {/* Hero Section */}
      <section className="relative min-h-[90vh] flex items-center bg-slate-900 text-white overflow-hidden">
        {/* Animated Background Mesh */}
        <div className="absolute inset-0 bg-slate-900">
           <div className="absolute top-[-20%] right-[-10%] w-[800px] h-[800px] bg-brand-600 rounded-full mix-blend-screen filter blur-[120px] opacity-30 animate-blob"></div>
           <div className="absolute bottom-[-20%] left-[-10%] w-[600px] h-[600px] bg-accent-600 rounded-full mix-blend-screen filter blur-[100px] opacity-30 animate-blob animation-delay-2000"></div>
        </div>
        
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 relative z-10 pt-20">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div>
               <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-white/10 backdrop-blur-md border border-white/20 text-brand-300 subtitle-font text-sm font-bold mb-6">
                  <Sparkles size={16} /> AI-Powered Career Architect
               </div>
               <h1 className="heading-font text-5xl md:text-7xl font-extrabold tracking-tight mb-6 leading-tight">
                 <span className="text-white">DESIGN YOUR</span> <br/>
                 <span className="text-cyan-400 drop-shadow-[0_0_15px_rgba(34,211,238,0.8)]">FUTURE SELF</span>
               </h1>
               <p className="text-xl text-slate-300 mb-4 max-w-lg leading-relaxed">
                 Tired of generic "follow your passion" advice? 
               </p>
               <p className="text-lg text-cyan-300 mb-8 max-w-lg leading-relaxed italic">
                 Our AI actually <span className="font-bold text-cyan-400">simulates your future</span>, tells you which skills you're missing, and shows you how to afford it with Government colleges. <span className="text-slate-400">(Yeah, we're that good.)</span>
               </p>
               <div className="flex flex-col sm:flex-row gap-4">
                 <button 
                   onClick={() => onNavigate('assessment')}
                   className="group relative inline-flex items-center justify-center px-8 py-4 bg-white text-slate-900 text-lg font-bold rounded-full overflow-hidden transition-all hover:scale-105 hover:shadow-[0_0_40px_-10px_rgba(255,255,255,0.5)]"
                 >
                   <span className="relative z-10 flex items-center">
                     Stop Guessing, Start Knowing <ArrowRight className="ml-2 h-5 w-5 group-hover:translate-x-1 transition-transform" />
                   </span>
                 </button>
                 <button 
                    onClick={() => onNavigate('exams')}
                   className="inline-flex items-center justify-center px-8 py-4 border border-cyan-500 hover:bg-cyan-500/10 backdrop-blur-sm text-lg font-bold rounded-full text-cyan-400 transition-all hover:text-cyan-300"
                 >
                   View Entrance Exams
                 </button>
               </div>
               <div className="flex flex-col sm:flex-row gap-4 mt-4">
                 <button 
                    onClick={() => onNavigate('roadmap')}
                   className="inline-flex items-center justify-center px-6 py-3 bg-gradient-to-r from-purple-500 to-pink-500 text-white text-base font-bold rounded-full transition-all hover:scale-105 shadow-lg"
                 >
                   🗺️ AI Study Roadmap
                 </button>
                 <button 
                    onClick={() => onNavigate('scholarships')}
                   className="inline-flex items-center justify-center px-6 py-3 border-2 border-white/30 hover:bg-white/10 backdrop-blur-sm text-base font-bold rounded-full text-white transition-all"
                 >
                   💰 Find Scholarships
                 </button>
               </div>
               {/* Auth CTAs */}
               <div className="mt-6 flex flex-wrap gap-3 text-sm text-slate-300">
                 <span className="text-slate-400">Already overthinking your future?</span>
                 <button
                   onClick={() => onNavigate('signin')}
                   className="underline text-cyan-300 hover:text-cyan-200 font-semibold"
                 >
                   Sign in
                 </button>
                 <span className="text-slate-500">/</span>
                 <button
                   onClick={() => onNavigate('signup')}
                   className="underline text-cyan-300 hover:text-cyan-200 font-semibold"
                 >
                   Create account
                 </button>
               </div>
            </div>
            
            {/* 3D Illustration / Graphic */}
            <div className="relative hidden lg:block">
               <div className="relative z-10 bg-white/5 backdrop-blur-xl border border-white/10 rounded-2xl p-6 shadow-2xl transform rotate-3 hover:rotate-0 transition-all duration-500">
                  <div className="flex items-center justify-between mb-4 border-b border-white/10 pb-4">
                     <div className="flex gap-2">
                        <div className="w-3 h-3 rounded-full bg-red-400"></div>
                        <div className="w-3 h-3 rounded-full bg-yellow-400"></div>
                        <div className="w-3 h-3 rounded-full bg-green-400"></div>
                     </div>
                     <span className="text-xs text-slate-400 font-mono">analysis_result.json</span>
                  </div>
                  <div className="space-y-4 font-mono text-sm">
                     <div className="flex items-center gap-3">
                        <span className="text-cyan-400">&gt;&gt;</span>
                        <span className="text-slate-300">Analyzing brain patterns...</span>
                     </div>
                     <div className="w-full bg-slate-700 h-2 rounded-full overflow-hidden">
                        <div className="bg-cyan-500 h-full w-3/4 animate-pulse"></div>
                     </div>
                     <div className="flex items-center gap-3">
                        <span className="text-green-400">&gt;&gt;</span>
                        <span className="text-slate-300">Matching with reality...</span>
                     </div>
                     <div className="p-4 bg-slate-800/50 rounded-lg border border-cyan-500/30">
                        <p className="text-cyan-400 mb-1 text-xs">✓ Match Found (92% confidence)</p>
                        <p className="text-white font-bold text-lg">Data Scientist</p>
                        <p className="text-slate-400 text-xs mt-2">
                          via B.Sc Statistics (Govt. College)<br/>
                          <span className="text-green-400">₹8-15 LPA starting</span> • Growth: +28% YoY
                        </p>
                     </div>
                  </div>
               </div>
               
               {/* Floating elements */}
               <div className="absolute -top-10 -right-10 bg-gradient-to-br from-brand-500 to-brand-600 p-4 rounded-xl shadow-lg animate-bounce duration-[3000ms]">
                  <BrainCircuit className="text-white h-8 w-8" />
               </div>
            </div>
          </div>
        </div>
      </section>

      {/* Feature Grid with Glassmorphism */}
      <section className="py-20 bg-slate-50 relative">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center mb-16">
            <h2 className="heading-font text-4xl font-extrabold text-slate-900 mb-4">Why We're <span className="text-cyan-600">Actually Different</span></h2>
            <p className="text-slate-600 max-w-2xl mx-auto text-lg">
              Most career apps: <span className="italic">"Do what you love!"</span> <br/>
              <span className="font-bold text-slate-900">CareerAstra:</span> <span className="text-cyan-700">"Here's what you'll earn, here's what you need to learn, and here's how to afford it."</span>
            </p>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            {[
               { icon: <Target className="h-6 w-6"/>, title: "AI Psychoanalysis", desc: "We don't ask 'what makes you happy?' We analyze how your brain actually works. Think Myers-Briggs, but useful.", color: "text-blue-600", bg: "bg-blue-100" },
               { icon: <BookOpen className="h-6 w-6"/>, title: "20+ Entrance Exams Database", desc: "JEE, NEET, CLAT, CAT, UPSC - all in one place with actual dates, prep tips, and sarcastic reality checks.", color: "text-green-600", bg: "bg-green-100" },
               { icon: <TrendingUp className="h-6 w-6"/>, title: "AI Study Roadmap Generator", desc: "Tell us your exam and timeline. AI creates month-by-month study plan. With mental health tips because burnout is real.", color: "text-orange-600", bg: "bg-orange-100" }
            ].map((feature, i) => (
               <div key={i} className="group p-8 bg-white rounded-3xl border border-slate-100 shadow-sm hover:shadow-2xl transition-all duration-300 hover:-translate-y-2">
                  <div className={`w-14 h-14 ${feature.bg} rounded-2xl flex items-center justify-center mb-6 group-hover:scale-110 transition-transform`}>
                     <div className={feature.color}>{feature.icon}</div>
                  </div>
                  <h3 className="heading-font text-xl font-bold mb-3 text-slate-900">{feature.title}</h3>
                  <p className="text-slate-600 leading-relaxed">{feature.desc}</p>
               </div>
            ))}
          </div>
        </div>
      </section>

      {/* Analytics Section */}
      <section className="py-20 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="glass p-8 rounded-3xl border border-slate-200 shadow-xl bg-gradient-to-br from-slate-50 to-white">
               <div className="grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
                  <div>
                      <h2 className="heading-font text-3xl font-bold text-slate-900 mb-6">The Cold, Hard Truth</h2>
                      <p className="text-lg text-slate-600 mb-6">
                          <span className="font-bold text-slate-900">Education = Money.</span> Here's the data your relatives won't tell you.
                      </p>
                      <ul className="space-y-4">
                          <li className="flex items-center p-3 bg-white rounded-lg border border-slate-100 shadow-sm">
                              <div className="flex-shrink-0 h-8 w-8 rounded-full bg-green-100 flex items-center justify-center text-green-600 font-bold">₹</div>
                              <span className="ml-3 text-slate-700 font-medium">Degree holders earn <span className="font-bold text-green-600">3.5x more</span> over lifetime</span>
                          </li>
                          <li className="flex items-center p-3 bg-white rounded-lg border border-slate-100 shadow-sm">
                              <div className="flex-shrink-0 h-8 w-8 rounded-full bg-blue-100 flex items-center justify-center text-blue-600 font-bold">🎯</div>
                              <span className="ml-3 text-slate-700 font-medium">UPSC, SSC, State Jobs? <span className="font-bold text-blue-600">Need a degree.</span> Period.</span>
                          </li>
                          <li className="flex items-center p-3 bg-white rounded-lg border border-slate-100 shadow-sm">
                              <div className="flex-shrink-0 h-8 w-8 rounded-full bg-purple-100 flex items-center justify-center text-purple-600 font-bold">⚡</div>
                              <span className="ml-3 text-slate-700 font-medium"><span className="font-bold text-purple-600">Dropout success stories?</span> Exceptions, not rules.</span>
                          </li>
                      </ul>
                  </div>
                  <div className="bg-white p-6 rounded-2xl shadow-inner border border-slate-100">
                      <SalaryTrendChart />
                  </div>
               </div>
            </div>
        </div>
      </section>

      {/* Quick Links Grid */}
      <section className="py-16 bg-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="heading-font text-3xl font-bold text-center text-slate-900 mb-12">Everything You Need in One Place</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
            <button 
              onClick={() => onNavigate('exams')}
              className="p-6 bg-gradient-to-br from-blue-50 to-cyan-50 rounded-2xl border-2 border-blue-200 hover:border-blue-400 transition-all hover:-translate-y-1 text-left group"
            >
              <div className="text-4xl mb-3">📚</div>
              <h3 className="font-bold text-lg text-slate-900 mb-2">Entrance Exams</h3>
              <p className="text-sm text-slate-600">20+ exams with dates, prep time, difficulty ratings</p>
              <p className="text-xs text-cyan-600 mt-2 font-bold group-hover:translate-x-1 transition-transform inline-block">Browse exams →</p>
            </button>

            <button 
              onClick={() => onNavigate('roadmap')}
              className="p-6 bg-gradient-to-br from-purple-50 to-pink-50 rounded-2xl border-2 border-purple-200 hover:border-purple-400 transition-all hover:-translate-y-1 text-left group"
            >
              <div className="text-4xl mb-3">🗺️</div>
              <h3 className="font-bold text-lg text-slate-900 mb-2">AI Study Roadmap</h3>
              <p className="text-sm text-slate-600">Month-by-month study plan generated by AI</p>
              <p className="text-xs text-purple-600 mt-2 font-bold group-hover:translate-x-1 transition-transform inline-block">Generate plan →</p>
            </button>

            <button 
              onClick={() => onNavigate('scholarships')}
              className="p-6 bg-gradient-to-br from-green-50 to-emerald-50 rounded-2xl border-2 border-green-200 hover:border-green-400 transition-all hover:-translate-y-1 text-left group"
            >
              <div className="text-4xl mb-3">💰</div>
              <h3 className="font-bold text-lg text-slate-900 mb-2">Scholarships</h3>
              <p className="text-sm text-slate-600">15+ scholarships worth ₹1L-4L each</p>
              <p className="text-xs text-green-600 mt-2 font-bold group-hover:translate-x-1 transition-transform inline-block">Find money →</p>
            </button>

            <button 
              onClick={() => onNavigate('scholarships')}
              className="p-6 bg-gradient-to-br from-yellow-50 to-orange-50 rounded-2xl border-2 border-yellow-200 hover:border-yellow-400 transition-all hover:-translate-y-1 text-left group"
            >
              <div className="text-4xl mb-3">📖</div>
              <h3 className="font-bold text-lg text-slate-900 mb-2">Study Resources</h3>
              <p className="text-sm text-slate-600">100+ free YouTube channels, books, mock tests</p>
              <p className="text-xs text-orange-600 mt-2 font-bold group-hover:translate-x-1 transition-transform inline-block">Get resources →</p>
            </button>
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-24 bg-slate-900 text-white text-center relative overflow-hidden">
         <div className="absolute inset-0 opacity-20 bg-[url('https://www.transparenttextures.com/patterns/cubes.png')]"></div>
         <div className="max-w-4xl mx-auto px-4 relative z-10">
          <h2 className="heading-font text-4xl font-bold mb-4 text-white">Stop Scrolling Instagram Reels.</h2>
          <p className="text-2xl text-cyan-400 mb-8 font-bold">Start Building Your Actual Future.</p>
          <p className="text-lg text-slate-400 mb-8 max-w-2xl mx-auto">
            Takes 10 minutes. AI analyzes your brain. You get 3 career paths that actually match your subjects. <span className="text-slate-300 font-bold">No BS.</span>
          </p>
          <button 
             onClick={() => onNavigate('assessment')}
            className="px-10 py-4 bg-cyan-500 text-slate-900 font-extrabold rounded-full hover:bg-cyan-400 transition-all hover:scale-105 shadow-[0_0_30px_rgba(34,211,238,0.5)] text-lg"
          >
            Take The Assessment (It's Free, Obviously)
          </button>
          <p className="mt-6 text-slate-500 text-sm">No signup. No credit card. No uncle's career advice. Just AI.</p>
        </div>
      </section>
    </div>
  );
};