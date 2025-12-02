import { useState } from 'react';
import { authService } from '../services/authService';
import { Sparkles, Mail, Lock, User, GraduationCap, BookOpen, MapPin, DollarSign } from 'lucide-react';

export default function SignUp() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');

  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    confirmPassword: '',
    grade: '12',
    stream: 'Science',
    district: '',
    marks_percentage: '',
    family_income: ''
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
    setError('');
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');
    setSuccess('');

    // Validation
    if (!formData.name || !formData.email || !formData.password) {
      setError('Name, email, and password are required. Basic stuff, really. 🙄');
      return;
    }

    if (formData.password !== formData.confirmPassword) {
      setError('Passwords don\'t match. Copy-paste is your friend! 📋');
      return;
    }

    if (formData.password.length < 6) {
      setError('Password too short. We need at least 6 characters. Security matters! 🔐');
      return;
    }

    setLoading(true);

    try {
      const result = await authService.register({
        name: formData.name,
        email: formData.email,
        password: formData.password,
        grade: formData.grade,
        stream: formData.stream,
        district: formData.district || undefined,
        marks_percentage: formData.marks_percentage ? parseFloat(formData.marks_percentage) : undefined,
        family_income: formData.family_income ? parseInt(formData.family_income) : undefined
      });

      if (result.success) {
        setSuccess(result.message || 'Account created! Redirecting...');
        setTimeout(() => {
          window.location.hash = 'dashboard';
        }, 1500);
      } else {
        setError(result.error || 'Registration failed. Try again!');
      }
    } catch (err) {
      setError('Something went wrong. Blame the internet! 🌐');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center p-4" style={{
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'
    }}>
      {/* Animated Background Blobs */}
      <div className="absolute inset-0 overflow-hidden pointer-events-none">
        <div className="blob blob-1"></div>
        <div className="blob blob-2"></div>
        <div className="blob blob-3"></div>
      </div>

      <div className="relative w-full max-w-2xl">
        {/* Card */}
        <div className="glass-card p-8 rounded-3xl shadow-2xl">
          {/* Header */}
          <div className="text-center mb-8">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-gradient-to-r from-cyan-400 to-purple-500 rounded-full mb-4 animate-bounce">
              <Sparkles className="w-8 h-8 text-white" />
            </div>
            <h1 className="heading-font text-4xl font-bold text-white mb-2">
              Join <span className="text-cyan-400">CareerAstra</span>
            </h1>
            <p className="text-cyan-100">
              Because guessing your future is so last decade. 🎯
            </p>
          </div>

          {/* Error/Success Messages */}
          {error && (
            <div className="mb-6 p-4 bg-red-500/20 border border-red-500 rounded-xl text-red-200">
              {error}
            </div>
          )}

          {success && (
            <div className="mb-6 p-4 bg-green-500/20 border border-green-500 rounded-xl text-green-200">
              {success}
            </div>
          )}

          {/* Form */}
          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Name */}
            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                <User className="inline w-4 h-4 mr-2" />
                Full Name
              </label>
              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleChange}
                placeholder="Your actual name, not your gamer tag"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                required
              />
            </div>

            {/* Email */}
            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                <Mail className="inline w-4 h-4 mr-2" />
                Email Address
              </label>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                placeholder="your.email@example.com (no spam, promise!)"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                required
              />
            </div>

            {/* Password */}
            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                <Lock className="inline w-4 h-4 mr-2" />
                Password
              </label>
              <input
                type="password"
                name="password"
                value={formData.password}
                onChange={handleChange}
                placeholder="Make it strong (like your future)"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                required
              />
            </div>

            {/* Confirm Password */}
            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                <Lock className="inline w-4 h-4 mr-2" />
                Confirm Password
              </label>
              <input
                type="password"
                name="confirmPassword"
                value={formData.confirmPassword}
                onChange={handleChange}
                placeholder="Same as above (double-checking is smart)"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                required
              />
            </div>

            {/* Grade & Stream */}
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-cyan-100 mb-2 font-medium">
                  <GraduationCap className="inline w-4 h-4 mr-2" />
                  Grade/Class
                </label>
                <select
                  name="grade"
                  value={formData.grade}
                  onChange={handleChange}
                  className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white focus:outline-none focus:border-cyan-400 transition-all"
                >
                  <option value="10" className="bg-gray-800">Class 10</option>
                  <option value="11" className="bg-gray-800">Class 11</option>
                  <option value="12" className="bg-gray-800">Class 12</option>
                  <option value="Graduated" className="bg-gray-800">Graduated</option>
                </select>
              </div>

              <div>
                <label className="block text-cyan-100 mb-2 font-medium">
                  <BookOpen className="inline w-4 h-4 mr-2" />
                  Stream
                </label>
                <select
                  name="stream"
                  value={formData.stream}
                  onChange={handleChange}
                  className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white focus:outline-none focus:border-cyan-400 transition-all"
                >
                  <option value="Science" className="bg-gray-800">Science (MPC/BiPC)</option>
                  <option value="Commerce" className="bg-gray-800">Commerce</option>
                  <option value="Arts" className="bg-gray-800">Arts/Humanities</option>
                  <option value="Vocational" className="bg-gray-800">Vocational</option>
                </select>
              </div>
            </div>

            {/* Optional Fields */}
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-cyan-100 mb-2 font-medium text-sm">
                  <MapPin className="inline w-4 h-4 mr-2" />
                  District (Optional)
                </label>
                <input
                  type="text"
                  name="district"
                  value={formData.district}
                  onChange={handleChange}
                  placeholder="Your city/district"
                  className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                />
              </div>

              <div>
                <label className="block text-cyan-100 mb-2 font-medium text-sm">
                  Marks % (Optional)
                </label>
                <input
                  type="number"
                  name="marks_percentage"
                  value={formData.marks_percentage}
                  onChange={handleChange}
                  placeholder="85"
                  min="0"
                  max="100"
                  className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                />
              </div>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={loading}
              className="w-full py-4 bg-gradient-to-r from-cyan-500 to-purple-600 hover:from-cyan-600 hover:to-purple-700 text-white font-bold rounded-xl shadow-lg hover:shadow-xl transition-all transform hover:scale-105 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? (
                <span className="flex items-center justify-center">
                  <svg className="animate-spin h-5 w-5 mr-3" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  Creating your account...
                </span>
              ) : (
                'Create Account & Start Your Journey 🚀'
              )}
            </button>
          </form>

          {/* Footer */}
          <div className="mt-6 text-center">
            <p className="text-cyan-100">
              Already have an account?{' '}
              <a href="#signin" className="text-cyan-400 hover:text-cyan-300 font-semibold underline">
                Sign in here
              </a>
            </p>
            <p className="text-cyan-200/60 text-sm mt-4">
              By signing up, you agree to let us guide your career (no refunds on life choices). 😉
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}

