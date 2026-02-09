# Quickstart Guide: Phase II Todo Web Application

## Prerequisites

- Python 3.11+
- Node.js 18+
- npm or yarn package manager
- PostgreSQL-compatible database (Neon Serverless PostgreSQL)
- Git

## Environment Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd todoapp
```

2. Set up the backend:
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database connection details
```

3. Set up the frontend:
```bash
cd ../frontend
npm install
cp .env.example .env.local
# Edit .env.local with your backend API URL
```

## Database Configuration

1. Install the Neon CLI or connect using PostgreSQL client
2. Create a new project in Neon Console
3. Set the following environment variables in backend/.env:
```bash
DATABASE_URL="postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname?sslmode=require"
```

## Running the Application

### Backend (Python/FastAPI)

1. Navigate to the backend directory:
```bash
cd backend
```

2. Run database migrations:
```bash
# If using alembic for migrations
alembic upgrade head
```

3. Start the backend server:
```bash
uvicorn src.api.main:app --reload --port 8000
```

The API will be available at http://localhost:8000

### Frontend (Next.js)

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Start the development server:
```bash
npm run dev
```

The frontend will be available at http://localhost:3000

## API Documentation

Once the backend is running, API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Authentication Setup

1. The application uses Better Auth for authentication
2. Registration and login endpoints are available at `/api/auth/*`
3. Sessions are managed automatically by Better Auth
4. Protected routes require authentication tokens

## Testing

### Backend Tests
```bash
cd backend
pytest
```

### Frontend Tests
```bash
cd frontend
npm test
```

## Building for Production

### Backend
```bash
cd backend
pip install -r requirements.txt
# Deploy using your preferred Python hosting solution
```

### Frontend
```bash
cd frontend
npm run build
# Serve the built application using your preferred hosting solution
```

## Configuration

### Backend Configuration
Key configuration options in `backend/src/config/settings.py`:
- `DATABASE_URL`: Database connection string
- `SECRET_KEY`: Secret key for signing JWT tokens
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time

### Frontend Configuration
Environment variables in `frontend/.env.local`:
- `NEXT_PUBLIC_API_URL`: Backend API URL
- `NEXT_PUBLIC_AUTH_COOKIE_NAME`: Authentication cookie name