/**
 * Authentication Service
 * Handles user registration, login, and profile management
 */

const API_URL = 'http://localhost:5000/api';

export interface User {
  id: number;
  email: string;
  name: string;
  is_active: boolean;
  created_at: string;
  last_login?: string;
}

export interface UserProfile {
  id: number;
  user_id: number;
  grade: string;
  stream: string;
  district?: string;
  marks_percentage?: number;
  favorite_subjects?: string[];
  hobbies?: string[];
  passion_text?: string;
  personality_traits?: string[];
  skills?: string[];
  family_income?: number;
}

export interface AuthResponse {
  success: boolean;
  message?: string;
  token?: string;
  user?: User;
  error?: string;
}

export interface ProfileResponse {
  success: boolean;
  user?: User;
  profile?: UserProfile;
  error?: string;
}

class AuthService {
  private TOKEN_KEY = 'careerastra_token';
  private USER_KEY = 'careerastra_user';

  /**
   * Register new user
   */
  async register(data: {
    email: string;
    password: string;
    name: string;
    grade?: string;
    stream?: string;
    district?: string;
    marks_percentage?: number;
    family_income?: number;
  }): Promise<AuthResponse> {
    try {
      const response = await fetch(`${API_URL}/auth/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      });

      const result = await response.json();

      if (result.success && result.token) {
        this.setToken(result.token);
        this.setUser(result.user);
      }

      return result;
    } catch (error) {
      console.error('Registration error:', error);
      return {
        success: false,
        error: 'Network error. Check your internet connection! 🌐',
      };
    }
  }

  /**
   * Login user
   */
  async login(email: string, password: string): Promise<AuthResponse> {
    try {
      const response = await fetch(`${API_URL}/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      const result = await response.json();

      if (result.success && result.token) {
        this.setToken(result.token);
        this.setUser(result.user);
      }

      return result;
    } catch (error) {
      console.error('Login error:', error);
      return {
        success: false,
        error: 'Network error. Server playing hide and seek! 🙈',
      };
    }
  }

  /**
   * Logout user
   */
  logout() {
    localStorage.removeItem(this.TOKEN_KEY);
    localStorage.removeItem(this.USER_KEY);
    window.location.hash = 'signin';
  }

  /**
   * Get current token
   */
  getToken(): string | null {
    return localStorage.getItem(this.TOKEN_KEY);
  }

  /**
   * Set token
   */
  setToken(token: string) {
    localStorage.setItem(this.TOKEN_KEY, token);
  }

  /**
   * Get current user
   */
  getUser(): User | null {
    const userStr = localStorage.getItem(this.USER_KEY);
    return userStr ? JSON.parse(userStr) : null;
  }

  /**
   * Set user
   */
  setUser(user: User) {
    localStorage.setItem(this.USER_KEY, JSON.stringify(user));
  }

  /**
   * Check if user is authenticated
   */
  isAuthenticated(): boolean {
    return !!this.getToken();
  }

  /**
   * Get user profile
   */
  async getProfile(): Promise<ProfileResponse> {
    try {
      const token = this.getToken();
      if (!token) {
        return { success: false, error: 'Not authenticated' };
      }

      const response = await fetch(`${API_URL}/auth/profile`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      // If token is invalid/expired, backend (Flask-JWT-Extended) often returns 401/422
      if (!response.ok) {
        // If auth failed, clear broken token so UI falls back to signed-out state
        if (response.status === 401 || response.status === 422) {
          this.logout();
        }
        const errorBody = await response.json().catch(() => ({}));
        return {
          success: false,
          error:
            (errorBody && (errorBody.msg || errorBody.error)) ||
            'Failed to fetch profile (authentication issue)',
        };
      }

      return await response.json();
    } catch (error) {
      console.error('Get profile error:', error);
      return {
        success: false,
        error: 'Failed to fetch profile',
      };
    }
  }

  /**
   * Update user profile
   */
  async updateProfile(profileData: Partial<UserProfile>): Promise<ProfileResponse> {
    try {
      const token = this.getToken();
      if (!token) {
        return { success: false, error: 'Not authenticated' };
      }

      const response = await fetch(`${API_URL}/auth/profile`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify(profileData),
      });

      return await response.json();
    } catch (error) {
      console.error('Update profile error:', error);
      return {
        success: false,
        error: 'Failed to update profile',
      };
    }
  }

  /**
   * Validate token
   */
  async validateToken(): Promise<boolean> {
    try {
      const token = this.getToken();
      if (!token) return false;

      const response = await fetch(`${API_URL}/auth/validate`, {
        headers: {
          'Authorization': `Bearer ${token}`,
        },
      });

      const result = await response.json();
      return result.success && result.valid;
    } catch (error) {
      return false;
    }
  }
}

export const authService = new AuthService();

