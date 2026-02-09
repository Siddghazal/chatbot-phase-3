// Frontend API service for todo operations
import { authService } from './auth';

export interface Todo {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  userId: string;
  created_at: string;
  updated_at: string;
}

export interface TodoCreate {
  title: string;
  description?: string;
  completed: boolean;
}

export interface TodoUpdate {
  title: string;
  description?: string;
  completed: boolean;
}

export interface TodoListResponse {
  todos: Todo[];
  pagination: {
    total: number;
    limit: number;
    offset: number;
  };
}

export interface TodoSingleResponse {
  todo: Todo;
}

class ApiService {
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
  // Helper method to get auth headers
  private getAuthHeaders(): HeadersInit {
    const token = typeof window !== 'undefined' ? localStorage.getItem('authToken') : null;
    return {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
    };
  }

  // Get all todos for the authenticated user
  async getTodos(completed?: boolean, limit: number = 50, offset: number = 0): Promise<TodoListResponse> {
    const params = new URLSearchParams({
      limit: limit.toString(),
      offset: offset.toString(),
    });

    if (completed !== undefined) {
      params.append('completed', completed.toString());
    }

    const response = await fetch(`${this.baseUrl}/todos?${params}`, {
      method: 'GET',
      headers: this.getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error?.message || 'Failed to fetch todos');
    }

    return response.json();
  }

  // Create a new todo
  async createTodo(todoData: TodoCreate): Promise<TodoSingleResponse> {
    const response = await fetch(`${this.baseUrl}/todos`, {
      method: 'POST',
      headers: this.getAuthHeaders(),
      body: JSON.stringify(todoData),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error?.message || 'Failed to create todo');
    }

    return response.json();
  }

  // Get a specific todo by ID
  async getTodoById(id: string): Promise<TodoSingleResponse> {
    const response = await fetch(`${this.baseUrl}/todos/${id}`, {
      method: 'GET',
      headers: this.getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error?.message || 'Failed to fetch todo');
    }

    return response.json();
  }

  // Update a todo
  async updateTodo(id: string, todoData: TodoUpdate): Promise<TodoSingleResponse> {
    const response = await fetch(`${this.baseUrl}/todos/${id}`, {
      method: 'PUT',
      headers: this.getAuthHeaders(),
      body: JSON.stringify(todoData),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error?.message || 'Failed to update todo');
    }

    return response.json();
  }

  // Toggle the completion status of a todo
  async toggleTodoCompletion(id: string): Promise<TodoSingleResponse> {
    const response = await fetch(`${this.baseUrl}/todos/${id}/toggle-complete`, {
      method: 'PATCH',
      headers: this.getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error?.message || 'Failed to toggle todo completion');
    }

    return response.json();
  }

  // Delete a todo
  async deleteTodo(id: string): Promise<void> {
    const response = await fetch(`${this.baseUrl}/todos/${id}`, {
      method: 'DELETE',
      headers: this.getAuthHeaders(),
    });

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error?.message || 'Failed to delete todo');
    }
  }
}

export const apiService = new ApiService();