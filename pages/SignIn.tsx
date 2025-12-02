import { useState } from 'react';
import { authService } from '../services/authService';
import { LogIn, Mail, Lock, Sparkles } from 'lucide-react';

export default function SignIn() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError('');

    if (!email || !password) {
      setError('Email and password required. Not optional, buddy! 📧');
      return;
    }

    setLoading(true);

    try {
      const result = await authService.login(email, password);

      if (result.success) {
        // Redirect to dashboard
        window.location.hash = 'dashboard';
      } else {
        setError(result.error || 'Login failed. Check your credentials! 🔐');
      }
    } catch (err) {
      setError('Network error. Is your Wi-Fi on vacation? 🏝️');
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

      <div className="relative w-full max-w-md">
        {/* Card */}
        <div className="glass-card p-8 rounded-3xl shadow-2xl">
          {/* Header */}
          <div className="text-center mb-8">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-gradient-to-r from-cyan-400 to-purple-500 rounded-full mb-4 animate-bounce">
              <LogIn className="w-8 h-8 text-white" />
            </div>
            <h1 className="heading-font text-4xl font-bold text-white mb-2">
              Welcome <span className="text-cyan-400">Back</span>!
            </h1>
            <p className="text-cyan-100">
              Your future is still waiting. Let's find it! 🎯
            </p>
          </div>

          {/* Error Message */}
          {error && (
            <div className="mb-6 p-4 bg-red-500/20 border border-red-500 rounded-xl text-red-200 flex items-start">
              <svg className="w-5 h-5 mr-2 flex-shrink-0 mt-0.5" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
              {error}
            </div>
          )}

          {/* Form */}
          <form onSubmit={handleSubmit} className="space-y-6">
            {/* Email */}
            <div>
              <label className="block text-cyan-100 mb-2 font-medium">
                <Mail className="inline w-4 h-4 mr-2" />
                Email Address
              </label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="your.email@example.com"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                required
                autoComplete="email"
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
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Your super-secret password"
                className="w-full px-4 py-3 rounded-xl bg-white/10 border border-cyan-400/30 text-white placeholder-cyan-200/50 focus:outline-none focus:border-cyan-400 transition-all"
                required
                autoComplete="current-password"
              />
            </div>

            {/* Forgot Password (TODO) */}
            <div className="text-right">
              <a href="#" className="text-cyan-400 hover:text-cyan-300 text-sm">
                Forgot password? (Feature coming soon! 🔜)
              </a>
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
                  Logging you in...
                </span>
              ) : (
                <span className="flex items-center justify-center">
                  <LogIn className="w-5 h-5 mr-2" />
                  Sign In & Continue
                </span>
              )}
            </button>
          </form>

          {/* Divider */}
          <div className="relative my-8">
            <div className="absolute inset-0 flex items-center">
              <div className="w-full border-t border-cyan-400/30"></div>
            </div>
            <div className="relative flex justify-center text-sm">
              <span className="px-4 bg-transparent text-cyan-200">New here?</span>
            </div>
          </div>

          {/* Sign Up Link */}
          <a
            href="#signup"
            className="block w-full py-3 bg-white/10 hover:bg-white/20 border border-cyan-400/30 text-white font-semibold rounded-xl text-center transition-all"
          >
            <Sparkles className="inline w-4 h-4 mr-2" />
            Create New Account
          </a>

          {/* Footer */}
          <div className="mt-6 text-center">
            <p className="text-cyan-200/60 text-sm">
              Lost your credentials? Just like you lost your career direction? 😉
            </p>
            <p className="text-cyan-200/60 text-xs mt-2">
              (We're here to help with the career part at least!)
            </p>
          </div>
        </div>

        {/* Extra Info */}
        <div className="mt-6 text-center">
          <a href="#home" className="text-cyan-200 hover:text-white transition-all">
            ← Back to Home
          </a>
        </div>
      </div>
    </div>
  );
}

