import { useEffect, useState } from 'react';
import { authService, User, UserProfile } from '../services/authService';
import { LogOut, User as UserIcon, BookOpen, Target, Award, TrendingUp, Sparkles, GraduationCap } from 'lucide-react';

export default function Dashboard() {
  const [user, setUser] = useState<User | null>(null);
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    if (!authService.isAuthenticated()) {
      setLoading(false);
      window.location.hash = 'signin';
      return;
    }

    try {
      const result = await authService.getProfile();
      if (result.success && result.user) {
        setUser(result.user);
        setProfile(result.profile || null);
      } else {
        // Token invalid or error - authService already logged out
        window.location.hash = 'signin';
      }
    } catch (error) {
      console.error('Failed to load profile:', error);
      window.location.hash = 'signin';
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    if (confirm('Sure you want to leave? Your future will miss you! 🥺')) {
      authService.logout();
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center" style={{
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
      }}>
        <div className="text-center">
          <div className="animate-spin w-16 h-16 border-4 border-cyan-400 border-t-transparent rounded-full mx-auto mb-4"></div>
          <p className="text-white text-xl">Loading your awesomeness... ✨</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen p-4 md:p-8" style={{
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
    }}>
      {/* Animated Background */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="blob blob-1"></div>
        <div className="blob blob-2"></div>
        <div className="blob blob-3"></div>
      </div>

      <div className="relative max-w-7xl mx-auto">
        {/* Header Card */}
        <div className="glass-card p-6 md:p-8 rounded-3xl mb-8 shadow-2xl">
          <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
            <div className="flex-1">
              <div className="flex items-center gap-3 mb-3">
                <div className="w-16 h-16 bg-gradient-to-r from-cyan-400 to-purple-500 rounded-full flex items-center justify-center animate-bounce">
                  <Sparkles className="w-8 h-8 text-white" />
                </div>
                <div>
                  <h1 className="heading-font text-3xl md:text-4xl font-bold text-white">
                    Hey there, <span className="text-cyan-400">{user?.name}</span>! 👋
                  </h1>
                  <p className="text-cyan-100 text-sm md:text-base">
                    Ready to discover careers you didn't know existed? Let's go! 🚀
                  </p>
                </div>
              </div>
            </div>
            <button
              onClick={handleLogout}
              className="px-6 py-3 bg-red-500/20 hover:bg-red-500/30 border border-red-400 text-red-200 rounded-xl transition-all hover:scale-105 flex items-center gap-2"
            >
              <LogOut className="w-5 h-5" />
              <span className="hidden md:inline">Logout</span>
            </button>
          </div>

          {/* Profile Quick Info */}
          {profile && (
            <div className="mt-6 grid grid-cols-2 md:grid-cols-4 gap-4">
              <QuickStat icon={<GraduationCap />} label="Grade" value={profile.grade} color="cyan" />
              <QuickStat icon={<BookOpen />} label="Stream" value={profile.stream} color="purple" />
              <QuickStat icon={<Target />} label="Marks" value={profile.marks_percentage ? `${profile.marks_percentage}%` : 'Not set'} color="pink" />
              <QuickStat icon={<TrendingUp />} label="Status" value="Active" color="green" />
            </div>
          )}
        </div>

        {/* Action Cards Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <ActionCard
            icon={<Target className="w-10 h-10" />}
            title="Career Assessment"
            description="Find your calling (or at least narrow it down)"
            color="from-cyan-500 to-blue-600"
            onClick={() => window.location.hash = 'assessment'}
            badge="🔥 Start Here"
          />
          <ActionCard
            icon={<BookOpen className="w-10 h-10" />}
            title="Entrance Exams"
            description="Because life is full of tests (literally)"
            color="from-purple-500 to-pink-600"
            onClick={() => window.location.hash = 'exams'}
          />
          <ActionCard
            icon={<Award className="w-10 h-10" />}
            title="Scholarships"
            description="Free money for being smart. Apply now!"
            color="from-green-500 to-emerald-600"
            onClick={() => window.location.hash = 'scholarships'}
          />
          <ActionCard
            icon={<UserIcon className="w-10 h-10" />}
            title="My Profile"
            description="Update your info (if you've changed since yesterday)"
            color="from-orange-500 to-red-600"
            onClick={() => window.location.hash = 'profile'}
          />
        </div>

        {/* Motivational Quote */}
        <div className="glass-card p-8 rounded-3xl text-center">
          <div className="inline-block p-3 bg-cyan-400/20 rounded-full mb-4">
            <Sparkles className="w-8 h-8 text-cyan-400" />
          </div>
          <h3 className="text-2xl font-bold text-white mb-3">
            "The future belongs to those who believe in the beauty of their dreams."
          </h3>
          <p className="text-cyan-100 text-lg mb-4">
            - Eleanor Roosevelt (probably didn't expect AI to help with this)
          </p>
          <p className="text-cyan-200 text-sm italic">
            Pro tip: Your career isn't a straight line. It's more like... a zigzag with coffee breaks. ☕
          </p>
        </div>

        {/* Quick Links */}
        <div className="mt-8 grid grid-cols-2 md:grid-cols-4 gap-4">
          <QuickLink text="🎯 Take Assessment" onClick={() => window.location.hash = 'assessment'} />
          <QuickLink text="📚 Browse Exams" onClick={() => window.location.hash = 'exams'} />
          <QuickLink text="🗺️ Study Roadmap" onClick={() => window.location.hash = 'roadmap'} />
          <QuickLink text="🏛️ Find Colleges" onClick={() => window.location.hash = 'colleges'} />
        </div>
      </div>
    </div>
  );
}

function QuickStat({ icon, label, value, color }: any) {
  const colorClasses: any = {
    cyan: 'from-cyan-500 to-blue-500',
    purple: 'from-purple-500 to-pink-500',
    pink: 'from-pink-500 to-rose-500',
    green: 'from-green-500 to-emerald-500'
  };

  return (
    <div className="bg-white/10 backdrop-blur-sm p-4 rounded-xl border border-white/20">
      <div className={`inline-flex p-2 bg-gradient-to-r ${colorClasses[color]} rounded-lg mb-2`}>
        <div className="text-white">{icon}</div>
      </div>
      <div className="text-cyan-200 text-xs mb-1">{label}</div>
      <div className="text-white font-bold text-lg">{value}</div>
    </div>
  );
}

function ActionCard({ icon, title, description, color, onClick, badge }: any) {
  return (
    <div
      onClick={onClick}
      className="relative group glass-card p-6 rounded-2xl cursor-pointer transition-all duration-300 hover:scale-105 hover:shadow-2xl overflow-hidden"
    >
      {/* Gradient Background */}
      <div className={`absolute inset-0 bg-gradient-to-br ${color} opacity-10 group-hover:opacity-20 transition-opacity`}></div>
      
      {/* Badge */}
      {badge && (
        <div className="absolute top-3 right-3 text-xs bg-yellow-400 text-black px-2 py-1 rounded-full font-bold">
          {badge}
        </div>
      )}

      {/* Icon */}
      <div className={`relative mb-4 text-cyan-400 group-hover:scale-110 transition-transform`}>
        {icon}
      </div>

      {/* Content */}
      <h3 className="relative text-white font-bold text-xl mb-2">{title}</h3>
      <p className="relative text-cyan-100 text-sm">{description}</p>

      {/* Arrow */}
      <div className="relative mt-4 text-cyan-400 group-hover:translate-x-2 transition-transform">
        →
      </div>
    </div>
  );
}

function QuickLink({ text, onClick }: any) {
  return (
    <button
      onClick={onClick}
      className="bg-white/10 hover:bg-white/20 backdrop-blur-sm border border-white/20 text-white py-3 px-4 rounded-xl transition-all hover:scale-105 text-sm font-medium"
    >
      {text}
    </button>
  );
}


