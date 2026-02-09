// Frontend authentication service
export interface User {
  id: string;
  email: string;
  created_at: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}

export interface AuthResponse extends TokenResponse {
  user: User;
}

export interface UserCredentials {
  email: string;
  password: string;
}

class AuthService {
  private baseUrl: string;

  constructor() {
    // Get the backend URL from environment variable
    const envUrl = process.env.NEXT_PUBLIC_API_URL;

    if (envUrl) {
      // If NEXT_PUBLIC_API_URL is set, use it
      this.baseUrl = `${envUrl}/api/v1`;
    } else {
      // Fallback to localhost for development only
      // In production, NEXT_PUBLIC_API_URL should always be set
      this.baseUrl = 'http://localhost:8000/api/v1';
    }
  }

  // Sign up a new user
  async signUp(credentials: UserCredentials): Promise<AuthResponse> {
    try {
      const response = await fetch(`${this.baseUrl}/auth/signup`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(credentials),
      });

      if (!response.ok) {
        // Handle case where response is not JSON
        let errorMessage = 'Sign up failed';
        try {
          const errorData = await response.json();
          errorMessage = errorData.detail || errorMessage;
        } catch (e) {
          // If response is not JSON, try to get text
          try {
            const errorText = await response.text();
            errorMessage = errorText || errorMessage;
          } catch (textError) {
            errorMessage = `HTTP ${response.status}: ${response.statusText}`;
          }
        }
        throw new Error(errorMessage);
      }

      const result = await response.json();

      // Store user data and the actual token from the backend
      this.storeUserData(result, result.access_token);

      // Return a proper AuthResponse format
      return {
        access_token: result.access_token,
        token_type: result.token_type,
        user: result.user
      };
    } catch (error) {
      // Handle network errors and other fetch-related issues
      if (error instanceof TypeError && error.message.includes('fetch')) {
        throw new Error(`Network error: Unable to connect to the server at ${this.baseUrl}. Please check if the backend server is running.`);
      }
      throw error;
    }
  }

  // Sign in an existing user
  async signIn(credentials: UserCredentials): Promise<AuthResponse> {
    try {
      const response = await fetch(`${this.baseUrl}/auth/signin`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(credentials),
      });

      if (!response.ok) {
        // Handle case where response is not JSON
        let errorMessage = 'Sign in failed';
        try {
          const errorData = await response.json();
          errorMessage = errorData.detail || errorMessage;
        } catch (e) {
          // If response is not JSON, try to get text
          try {
            const errorText = await response.text();
            errorMessage = errorText || errorMessage;
          } catch (textError) {
            errorMessage = `HTTP ${response.status}: ${response.statusText}`;
          }
        }
        throw new Error(errorMessage);
      }

      const result = await response.json();

      // Store user data and the actual token from the backend
      this.storeUserData(result, result.access_token);

      // Return a proper AuthResponse format
      return {
        access_token: result.access_token,
        token_type: result.token_type,
        user: result.user
      };
    } catch (error) {
      // Handle network errors and other fetch-related issues
      if (error instanceof TypeError && error.message.includes('fetch')) {
        throw new Error(`Network error: Unable to connect to the server at ${this.baseUrl}. Please check if the backend server is running.`);
      }
      throw error;
    }
  }

  // Sign out the current user
  async signOut(): Promise<{ success: boolean }> {
    try {
      const response = await fetch(`${this.baseUrl}/auth/signout`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
      });

      if (!response.ok) {
        // Handle case where response is not JSON
        let errorMessage = 'Sign out failed';
        try {
          const errorData = await response.json();
          errorMessage = errorData.error?.message || errorData.detail || errorMessage;
        } catch (e) {
          // If response is not JSON, try to get text
          try {
            const errorText = await response.text();
            errorMessage = errorText || errorMessage;
          } catch (textError) {
            errorMessage = `HTTP ${response.status}: ${response.statusText}`;
          }
        }
        throw new Error(errorMessage);
      }

      return response.json();
    } catch (error) {
      // Handle network errors and other fetch-related issues
      if (error instanceof TypeError && error.message.includes('fetch')) {
        throw new Error(`Network error: Unable to connect to the server at ${this.baseUrl}. Please check if the backend server is running.`);
      }
      throw error;
    }
  }

  // Check if user is authenticated
  isAuthenticated(): boolean {
    // Check if there's a stored token or session
    return typeof window !== 'undefined' && !!localStorage.getItem('authToken');
  }

  // Get current user data
  getCurrentUser(): User | null {
    if (typeof window !== 'undefined') {
      const userData = localStorage.getItem('currentUser');
      if (userData) {
        const parsed = JSON.parse(userData);
        // Ensure the property names match the User interface
        return {
          id: parsed.id,
          email: parsed.email,
          created_at: parsed.created_at || parsed.createdAt
        };
      }
      return null;
    }
    return null;
  }

  // Store user data and token
  storeUserData(response: AuthResponse, token?: string): void {
    if (typeof window !== 'undefined') {
      localStorage.setItem('currentUser', JSON.stringify(response.user));
      if (token) {
        localStorage.setItem('authToken', token);
      }
    }
  }

  // Clear stored user data
  clearUserData(): void {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('currentUser');
      localStorage.removeItem('authToken');
    }
  }
}

export const authService = new AuthService();