import { useEffect, useState } from 'react';
import { authService, User, UserProfile } from '../services/authService';
import { User as UserIcon, Mail, GraduationCap, BookOpen, MapPin, TrendingUp, Save, ArrowLeft } from 'lucide-react';

export default function Profile() {
  const [user, setUser] = useState<User | null>(null);
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState({ type: '', text: '' });
  
  const [formData, setFormData] = useState({
    grade: '',
    stream: '',
    district: '',
    marks_percentage: '',
    favorite_subjects: [] as string[],
    hobbies: [] as string[],
    passion_text: '',
    family_income: ''
  });

  useEffect(() => {
    loadProfile();
  }, []);

  const loadProfile = async () => {
    if (!authService.isAuthenticated()) {
      window.location.hash = 'signin';
      return;
    }

    const result = await authService.getProfile();
    if (result.success) {
      setUser(result.user || null);
      setProfile(result.profile || null);
      
      if (result.profile) {
        setFormData({
          grade: result.profile.grade || '',
          stream: result.profile.stream || '',
          district: result.profile.district || '',
          marks_percentage: result.profile.marks_percentage?.toString() || '',
          favorite_subjects: result.profile.favorite_subjects || [],
          hobbies: result.profile.hobbies || [],
          passion_text: result.profile.passion_text || '',
          family_income: result.profile.family_income?.toString() || ''
        });
      }
    } else {
      window.location.hash = 'signin';
    }
    setLoading(false);
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSave = async () => {
    setSaving(true);
    setMessage({ type: '', text: '' });

    try {
      const updateData: any = {
        grade: formData.grade,
        stream: formData.stream,
        district: formData.district || undefined,
        marks_percentage: formData.marks_percentage ? parseFloat(formData.marks_percentage) : undefined,
        passion_text: formData.passion_text || undefined,
        family_income: formData.family_income ? parseInt(formData.family_income) : undefined
      };

      const result = await authService.updateProfile(updateData);

      if (result.success) {
        setMessage({ 
          type: 'success', 
          text: 'Profile updated! You\'re one step closer to clarity. ✨' 
        });
        setTimeout(() => setMessage({ type: '', text: '' }), 3000);
      } else {
        setMessage({ 
          type: 'error', 
          text: result.error || 'Update failed. The server is having trust issues. 🤔' 
        });
      }
    } catch (error) {
      setMessage({ 
        type: 'error', 
        text: 'Network error. Check your Wi-Fi! 📡' 
      });
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center" style={{
        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
      }}>
        <div className="text-center">
          <div className="animate-spin w-16 h-16 border-4 border-cyan-400 border-t-transparent rounded-full mx-auto mb-4"></div>
          <p className="text-white text-xl">Loading your profile... 📋</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen p-4 md:p-8" style={{
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
    }}>
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="mb-8">
          <button
            onClick={() => window.location.hash = 'dashboard'}
            className="text-cyan-200 hover:text-white mb-4 flex items-center gap-2 transition-all"
          >
            <ArrowLeft className="w-5 h-5" />
            Back to Dashboard
          </button>
          
          <div className="glass-card p-6 md:p-8 rounded-3xl shadow-2xl">
            <div className="flex items-center gap-4">
              <div className="w-16 h-16 bg-gradient-to-r from-cyan-400 to-purple-500 rounded-full flex items-center justify-center">
                <UserIcon className="w-8 h-8 text-white" />
              </div>
              <div className="flex-1">
                <h1 className="heading-font text-3xl md:text-4xl font-bold text-white mb-1">
                  My Profile
                </h1>
                <p className="text-cyan-100">
                  Keep your info updated. Future you will thank present you! 🙏
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Message */}
        {message.text && (
          <div className={`mb-6 p-4 rounded-xl ${
            message.type === 'success' 
              ? 'bg-green-500/20 border border-green-500 text-green-200' 
              : 'bg-red-500/20 border border-red-500 text-red-200'
          }`}>
            {message.text}
          </div>
        )}

        {/* User Info (Read-only) */}
        <div className="glass-card p-6 md:p-8 rounded-3xl mb-6 shadow-xl">
          <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
            <Mail className="w-6 h-6 text-cyan-400" />
            Account Info
          </h2>
          <div className="space-y-4">
            <div>
              <label className="block text-cyan-200 text-sm mb-1">Name</label>
              <div className="px-4 py-3 bg-white/10 rounded-xl text-white border border-cyan-400/30">
                {user?.name}
              </div>
            </div>
            <div>
              <label className="block text-cyan-200 text-sm mb-1">Email</label>
              <div className="px-4 py-3 bg-white/10 rounded-xl text-white border border-cyan-400/30">
                {user?.email}
              </div>
            </div>
            <p className="text-cyan-200 text-sm italic">
              Can't change these? Good. Less things to worry about! 😌
            </p>
          </div>
        </div>

        {/* Academic Info (Editable) */}
        <div className="glass-card p-6 md:p-8 rounded-3xl mb-6 shadow-xl">
          <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
            <GraduationCap className="w-6 h-6 text-purple-400" />
            Academic Details
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                Grade/Class
              </label>
              <select
                name="grade"
                value={formData.grade}
                onChange={handleChange}
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white focus:outline-none focus:border-cyan-400 transition-all"
              >
                <option value="" className="bg-gray-800">Select Grade</option>
                <option value="10" className="bg-gray-800">Class 10</option>
                <option value="11" className="bg-gray-800">Class 11</option>
                <option value="12" className="bg-gray-800">Class 12</option>
                <option value="Graduated" className="bg-gray-800">Graduated</option>
              </select>
            </div>

            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                Stream
              </label>
              <select
                name="stream"
                value={formData.stream}
                onChange={handleChange}
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white focus:outline-none focus:border-cyan-400 transition-all"
              >
                <option value="" className="bg-gray-800">Select Stream</option>
                <option value="Science" className="bg-gray-800">Science (MPC/BiPC)</option>
                <option value="Commerce" className="bg-gray-800">Commerce</option>
                <option value="Arts" className="bg-gray-800">Arts/Humanities</option>
                <option value="Vocational" className="bg-gray-800">Vocational</option>
              </select>
            </div>

            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                <MapPin className="inline w-4 h-4 mr-1" />
                District/City
              </label>
              <input
                type="text"
                name="district"
                value={formData.district}
                onChange={handleChange}
                placeholder="Where you're from (geographically)"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
              />
            </div>

            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                <TrendingUp className="inline w-4 h-4 mr-1" />
                Marks Percentage
              </label>
              <input
                type="number"
                name="marks_percentage"
                value={formData.marks_percentage}
                onChange={handleChange}
                placeholder="Your academic score (be honest!)"
                min="0"
                max="100"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
              />
            </div>
          </div>
        </div>

        {/* Passion & Goals */}
        <div className="glass-card p-6 md:p-8 rounded-3xl mb-6 shadow-xl">
          <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">
            <BookOpen className="w-6 h-6 text-pink-400" />
            Your Passion & Dreams
          </h2>
          <div>
            <label className="block text-cyan-100 mb-2 font-medium">
              What drives you? What gets you excited?
            </label>
            <textarea
              name="passion_text"
              value={formData.passion_text}
              onChange={handleChange}
              placeholder="Tell us what makes you tick. Be yourself! (This helps our AI understand you better)"
              rows={4}
              className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all resize-none"
            ></textarea>
            <p className="text-cyan-200 text-sm mt-2 italic">
              Pro tip: The more honest you are, the better recommendations you'll get. We don't judge! 😊
            </p>
          </div>
        </div>

        {/* Save Button */}
        <div className="text-center">
          <button
            onClick={handleSave}
            disabled={saving}
            className="px-8 py-4 bg-gradient-to-r from-cyan-500 to-purple-600 hover:from-cyan-600 hover:to-purple-700 text-white font-bold rounded-xl shadow-lg hover:shadow-xl transition-all transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed inline-flex items-center gap-2"
          >
            {saving ? (
              <>
                <div className="animate-spin w-5 h-5 border-2 border-white border-t-transparent rounded-full"></div>
                Saving...
              </>
            ) : (
              <>
                <Save className="w-5 h-5" />
                Save Profile
              </>
            )}
          </button>
          <p className="text-cyan-200 text-sm mt-4">
            Changes saved automatically sync to our AI. Magic! ✨
          </p>
        </div>
      </div>
    </div>
  );
}


