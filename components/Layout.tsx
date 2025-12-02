import React, { useState, useEffect } from 'react';
import { Menu, X, Rocket, GraduationCap, Map, User, BookOpen, Trophy, Star, LogIn } from 'lucide-react';
import { UserStats } from '../types';
import { authService } from '../services/authService';

interface LayoutProps {
  children: React.ReactNode;
  activePage: string;
  onNavigate: (page: string) => void;
  userStats?: UserStats;
}

export const Layout: React.FC<LayoutProps> = ({ children, activePage, onNavigate, userStats }) => {
  const [isMenuOpen, setIsMenuOpen] = useState(false);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [currentUser, setCurrentUser] = useState<any>(null);

  useEffect(() => {
    const checkAuth = () => {
      setIsAuthenticated(authService.isAuthenticated());
      setCurrentUser(authService.getUser());
    };
    checkAuth();
    // Re-check on every page change
    window.addEventListener('hashchange', checkAuth);
    return () => window.removeEventListener('hashchange', checkAuth);
  }, []);

  const navItems = [
    { id: 'home', label: 'Home', icon: <Rocket size={20} /> },
    { id: 'assessment', label: 'AI Guidance', icon: <User size={20} /> },
    { id: 'exams', label: 'Exams', icon: <BookOpen size={20} /> },
    { id: 'roadmap', label: 'Roadmap', icon: <Map size={20} /> },
    { id: 'scholarships', label: 'Scholarships', icon: <GraduationCap size={20} /> },
    { id: 'colleges', label: 'Colleges', icon: <GraduationCap size={20} /> },
  ];

  return (
    <div className="min-h-screen flex flex-col bg-slate-50">
      {/* Navbar */}
      <nav className="bg-brand-900 text-white shadow-lg sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center cursor-pointer" onClick={() => onNavigate('home')}>
              <div className="bg-white p-1.5 rounded-full mr-2">
                <Rocket className="text-brand-600" size={24} />
              </div>
              <span className="font-bold text-xl tracking-tight">CareerAstra</span>
            </div>
            
            {/* Desktop Menu */}
            <div className="hidden md:flex items-center space-x-4">
              {navItems.map((item) => (
                <button
                  key={item.id}
                  onClick={() => onNavigate(item.id)}
                  className={`px-3 py-2 rounded-md text-sm font-medium transition-colors duration-200 flex items-center gap-2 ${
                    activePage === item.id
                      ? 'bg-brand-700 text-white'
                      : 'text-brand-100 hover:bg-brand-700 hover:text-white'
                  }`}
                >
                  {item.icon}
                  {item.label}
                </button>
              ))}

              {/* Auth Status */}
              {isAuthenticated && currentUser ? (
                <div className="ml-4 pl-4 border-l border-brand-700 flex items-center gap-3">
                  <button
                    onClick={() => onNavigate('dashboard')}
                    className="flex items-center gap-2 px-3 py-2 rounded-md bg-brand-700 hover:bg-brand-600 transition-all"
                  >
                    <User size={18} />
                    <span className="text-sm font-medium">{currentUser.name}</span>
                  </button>
                </div>
              ) : (
                <div className="ml-4 pl-4 border-l border-brand-700 flex items-center gap-2">
                  <button
                    onClick={() => onNavigate('signin')}
                    className="px-4 py-2 rounded-md text-sm font-medium text-brand-100 hover:bg-brand-700 transition-all"
                  >
                    Sign In
                  </button>
                  <button
                    onClick={() => onNavigate('signup')}
                    className="px-4 py-2 rounded-md text-sm font-medium bg-accent-500 text-white hover:bg-accent-600 transition-all"
                  >
                    Sign Up
                  </button>
                </div>
              )}
              
              {/* Gamification HUD */}
              {userStats && userStats.xp > 0 && (
                <div className="ml-4 pl-4 border-l border-brand-700 flex items-center gap-3">
                  <div className="flex flex-col items-end">
                    <span className="text-xs text-brand-200 font-bold uppercase tracking-wider">Level {userStats.level}</span>
                    <div className="w-24 h-2 bg-brand-800 rounded-full overflow-hidden">
                       <div className="h-full bg-accent-500" style={{ width: `${(userStats.xp % 1000) / 10}%` }}></div>
                    </div>
                  </div>
                  <div className="relative group cursor-help">
                    <Trophy className="text-yellow-400 h-6 w-6" />
                    {userStats.badges.length > 0 && (
                      <span className="absolute -top-1 -right-1 bg-red-500 text-white text-[10px] w-4 h-4 flex items-center justify-center rounded-full">
                        {userStats.badges.length}
                      </span>
                    )}
                    {/* Tooltip for badges */}
                    <div className="absolute right-0 top-full mt-2 w-48 bg-white text-slate-900 p-3 rounded-lg shadow-xl opacity-0 group-hover:opacity-100 transition-opacity pointer-events-none z-50">
                       <p className="text-xs font-bold border-b pb-1 mb-1">Earned Badges</p>
                       <div className="flex flex-wrap gap-1">
                          {userStats.badges.map(b => (
                            <span key={b} className="text-[10px] bg-yellow-100 text-yellow-800 px-1 py-0.5 rounded border border-yellow-200">{b}</span>
                          ))}
                          {userStats.badges.length === 0 && <span className="text-xs text-slate-500">No badges yet. Keep exploring!</span>}
                       </div>
                    </div>
                  </div>
                </div>
              )}
            </div>

            {/* Mobile menu button */}
            <div className="-mr-2 flex md:hidden">
              <button
                onClick={() => setIsMenuOpen(!isMenuOpen)}
                className="bg-brand-800 inline-flex items-center justify-center p-2 rounded-md text-brand-100 hover:text-white hover:bg-brand-700 focus:outline-none"
              >
                {isMenuOpen ? <X size={24} /> : <Menu size={24} />}
              </button>
            </div>
          </div>
        </div>

        {/* Mobile Menu */}
        {isMenuOpen && (
          <div className="md:hidden bg-brand-800">
            <div className="px-2 pt-2 pb-3 space-y-1 sm:px-3">
              {navItems.map((item) => (
                <button
                  key={item.id}
                  onClick={() => {
                    onNavigate(item.id);
                    setIsMenuOpen(false);
                  }}
                  className={`block w-full text-left px-3 py-2 rounded-md text-base font-medium flex items-center gap-2 ${
                    activePage === item.id
                      ? 'bg-brand-900 text-white'
                      : 'text-brand-100 hover:bg-brand-700 hover:text-white'
                  }`}
                >
                  {item.icon}
                  {item.label}
                </button>
              ))}
              {userStats && (
                <div className="px-3 py-2 bg-brand-900 mt-2 rounded-md">
                   <div className="flex items-center justify-between">
                      <span className="text-yellow-400 font-bold flex items-center gap-2"><Trophy size={16}/> Level {userStats.level}</span>
                      <span className="text-brand-200 text-sm">{userStats.xp} XP</span>
                   </div>
                </div>
              )}
            </div>
          </div>
        )}
      </nav>

      {/* Main Content */}
      <main className="flex-grow">
        {children}
      </main>

      {/* Footer */}
      <footer className="bg-slate-900 text-slate-300 py-8">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div>
              <h3 className="text-white text-lg font-bold mb-4">CareerAstra</h3>
              <p className="text-sm">
                Democratizing access to quality career counseling and bridging the information gap for students across India.
              </p>
            </div>
            <div>
              <h3 className="text-white text-lg font-bold mb-4">Quick Links</h3>
              <ul className="space-y-2 text-sm">
                <li><button onClick={() => onNavigate('colleges')} className="hover:text-white">Find Colleges</button></li>
                <li><button onClick={() => onNavigate('assessment')} className="hover:text-white">Take Assessment</button></li>
                <li><button onClick={() => onNavigate('timeline')} className="hover:text-white">Exam Timeline</button></li>
              </ul>
            </div>
            <div>
              <h3 className="text-white text-lg font-bold mb-4">Contact</h3>
              <p className="text-sm">Department of Higher Education</p>
              <p className="text-sm">Jammu & Kashmir</p>
              <p className="text-sm mt-2">support@careerastra.gov.in</p>
            </div>
          </div>
          <div className="mt-8 pt-8 border-t border-slate-700 text-center text-xs">
            &copy; {new Date().getFullYear()} CareerAstra. All rights reserved.
          </div>
        </div>
      </footer>
    </div>
  );
};
