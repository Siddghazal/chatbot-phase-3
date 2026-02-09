// Type definitions for the todo app

export interface User {
  id: string;
  email: string;
  created_at: string;
}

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

export interface AuthResponse {
  user: User;
}

export interface UserCredentials {
  email: string;
  password: string;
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

// Form types
export interface TodoFormValues {
  title: string;
  description?: string;
  completed: boolean;
}

export interface LoginFormValues {
  email: string;
  password: string;
}

export interface RegisterFormValues {
  email: string;
  password: string;
}