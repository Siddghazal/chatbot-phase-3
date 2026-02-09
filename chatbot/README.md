# Todo Web Application

A full-stack web application for todo management with user authentication built using Python FastAPI backend and Next.js frontend.

## Features

- User registration and authentication
- Todo management (create, read, update, delete)
- User-specific data isolation
- Responsive UI design
- Secure API endpoints

## Tech Stack

### Backend
- Python 3.11+
- FastAPI
- SQLModel
- Neon PostgreSQL
- Better Auth
- Uvicorn (ASGI server)

### Frontend
- Next.js 14+
- React 18+
- TypeScript
- Tailwind CSS

## Prerequisites

- Python 3.11+
- Node.js 18+
- npm or yarn
- Neon PostgreSQL database

## Setup

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create environment file:
   ```bash
   cp .env.example .env
   ```

4. Edit `.env` with your database connection details:
   ```
   DATABASE_URL=postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname?sslmode=require
   SECRET_KEY=your-secret-key-here
   ```

5. Start the backend server:
   ```bash
   uvicorn src.api.main:app --reload --port 8000
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create environment file:
   ```bash
   cp .env.example .env.local
   ```

4. Edit `.env.local` with your backend API URL:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
   ```

5. Start the development server:
   ```bash
   npm run dev
   ```

## API Documentation

Once the backend is running, API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Available Pages

- Home: http://localhost:3000
- Sign Up: http://localhost:3000/signup
- Sign In: http://localhost:3000/signin
- Dashboard: http://localhost:3000/dashboard

## Architecture

- Backend API follows REST principles
- JWT-based authentication
- User-specific data isolation
- Input validation and error handling
- Clean separation of concerns (models, services, API layers)