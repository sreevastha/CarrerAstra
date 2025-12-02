import React, { useState, useEffect } from 'react';
import { Layout } from './components/Layout';
import { Home } from './pages/Home';
import { Assessment } from './pages/Assessment';
import { Colleges } from './pages/Colleges';
import { Timeline } from './pages/Timeline';
import { Exams } from './pages/Exams';
import { Roadmap } from './pages/Roadmap';
import { Scholarships } from './pages/Scholarships';
import SignUp from './pages/SignUp';
import SignIn from './pages/SignIn';
import Dashboard from './pages/Dashboard';
import Profile from './pages/Profile';
import { CareerNetworkGraph } from './components/Visualizations';
import { UserStats } from './types';
import { authService } from './services/authService';

const CareerPaths = () => {
  return (
    <div className="max-w-6xl mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-slate-900 mb-6">Interactive Career Maps</h1>
      <p className="text-slate-600 mb-8">Explore how different streams connect to various industries.</p>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
           <h3 className="font-bold text-lg mb-4 text-slate-800">Science Stream (Medical) Ecosystem</h3>
           <CareerNetworkGraph 
             careerName="Medical Science" 
             degrees={['MBBS', 'BDS', 'B.Sc Nursing', 'B.Pharma', 'Biotech']}
             jobs={['Doctor', 'Researcher', 'Pharmacist', 'Nurse', 'Lab Tech']}
           />
        </div>
        <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
           <h3 className="font-bold text-lg mb-4 text-slate-800">Computer Applications Ecosystem</h3>
           <CareerNetworkGraph 
             careerName="IT & CS" 
             degrees={['BCA', 'B.Sc CS', 'B.Tech CSE', 'Diploma CS']}
             jobs={['Developer', 'Data Analyst', 'Sys Admin', 'Designer']}
           />
        </div>
      </div>
    </div>
  )
}

const App: React.FC = () => {
  const [currentPage, setCurrentPage] = useState('home');
  
  // Gamification State
  const [userStats, setUserStats] = useState<UserStats>({
    xp: 0,
    level: 1,
    badges: []
  });

  // Basic hash routing for SPA feel without reloading
  useEffect(() => {
    const handleHashChange = () => {
      const hash = window.location.hash.replace('#', '');
      if (hash) setCurrentPage(hash);
    };

    window.addEventListener('hashchange', handleHashChange);
    // Set initial page based on hash if present
    if (window.location.hash) {
       handleHashChange();
    }
    
    return () => window.removeEventListener('hashchange', handleHashChange);
  }, []);

  const navigate = (page: string) => {
    window.location.hash = page;
    setCurrentPage(page);
    window.scrollTo(0, 0);
  };

  // Gamification Logic
  const handleGamificationAction = (action: string) => {
    setUserStats(prev => {
      let newXp = prev.xp;
      let newBadges = [...prev.badges];
      
      switch(action) {
        case 'start_assessment':
          newXp += 20;
          break;
        case 'add_tag':
          newXp += 5;
          break;
        case 'step_complete':
          newXp += 50;
          break;
        case 'generate_questions':
          newXp += 50;
          if (!newBadges.includes('Self-Aware')) newBadges.push('Self-Aware');
          break;
        case 'complete_assessment':
          newXp += 200;
          if (!newBadges.includes('Career Pathfinder')) newBadges.push('Career Pathfinder');
          break;
        case 'view_day_in_life':
          newXp += 30;
          if (!newBadges.includes('Visionary')) newBadges.push('Visionary');
          break;
      }

      // Level calculation (Simple: every 500xp is a level)
      const newLevel = Math.floor(newXp / 500) + 1;

      return {
        xp: newXp,
        level: newLevel,
        badges: newBadges
      };
    });
  };

  const renderPage = () => {
    switch (currentPage) {
      case 'home':
        return <Home onNavigate={(p) => { navigate(p); if(p === 'assessment') handleGamificationAction('start_assessment'); }} />;
      case 'assessment':
        return <Assessment onAction={handleGamificationAction} />;
      case 'colleges':
        return <Colleges />;
      case 'timeline':
        return <Timeline />;
      case 'paths':
        return <CareerPaths />;
      case 'exams':
        return <Exams />;
      case 'roadmap':
        return <Roadmap />;
      case 'scholarships':
        return <Scholarships />;
      case 'signup':
        return <SignUp />;
      case 'signin':
        return <SignIn />;
      case 'dashboard':
        return <Dashboard />;
      case 'profile':
        return <Profile />;
      default:
        return <Home onNavigate={navigate} />;
    }
  };

  return (
    <Layout activePage={currentPage} onNavigate={navigate} userStats={userStats}>
      {renderPage()}
    </Layout>
  );
};

export default App;
