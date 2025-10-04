# React + FastAPI Authentication App

A full-stack authentication application with React frontend and FastAPI backend, using PostgreSQL database.

## Features

- ✅ User Registration with validation
- ✅ User Login with JWT authentication
- ✅ Protected routes
- ✅ Beautiful responsive UI
- ✅ PostgreSQL database with SQLAlchemy
- ✅ Full form validation (frontend + backend)
- ✅ Secure password hashing
- ✅ Token-based authentication

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Database ORM
- **PostgreSQL** - Database
- **JWT** - Authentication tokens
- **Bcrypt** - Password hashing
- **Pydantic** - Data validation

### Frontend
- **React 18** - Frontend framework
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **Context API** - State management

## Prerequisites

1. **Python 3.8+** installed
2. **Node.js 16+** and npm installed
3. **PostgreSQL** installed and running

## Setup Instructions

### 1. Database Setup

1. Open PostgreSQL and create a new database:
```sql
CREATE DATABASE fastapi_auth;
```

2. Update database credentials in `backend/database.py`:
```python
DATABASE_URL = "postgresql://your_username:your_password@localhost:5432/fastapi_auth"
```

### 2. Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the FastAPI server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### 3. Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the React development server:
```bash
npm start
```

The app will be available at `http://localhost:3000`

## API Endpoints

- `POST /register` - Register new user
- `POST /login` - User login
- `GET /me` - Get current user info (protected)
- `GET /` - Health check

## Usage

1. **Register**: Create a new account with username, email, full name, and password
2. **Login**: Sign in with your username and password
3. **Dashboard**: View your profile information after successful login
4. **Logout**: Sign out and return to login page

## Validation Rules

### Username
- Minimum 3 characters
- Maximum 50 characters
- Alphanumeric characters only

### Password
- Minimum 6 characters
- Maximum 100 characters

### Email
- Valid email format required

### Full Name
- Minimum 2 characters
- Maximum 100 characters

## Security Features

- Password hashing with bcrypt
- JWT token authentication
- CORS protection
- Input validation and sanitization
- SQL injection protection via SQLAlchemy ORM

## Project Structure

```
├── backend/
│   ├── main.py          # FastAPI application
│   ├── database.py      # Database configuration
│   ├── models.py        # SQLAlchemy models
│   ├── schemas.py       # Pydantic schemas
│   └── requirements.txt # Python dependencies
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── context/     # Auth context
│   │   ├── App.js       # Main app component
│   │   └── index.js     # Entry point
│   └── package.json     # Node.js dependencies
└── README.md
```

## Troubleshooting

1. **Database Connection Error**: Ensure PostgreSQL is running and credentials are correct
2. **CORS Error**: Make sure backend is running on port 8000 and frontend on port 3000
3. **Token Issues**: Clear browser localStorage and try logging in again

## Development

To modify the secret key for production:
1. Change `SECRET_KEY` in `backend/main.py`
2. Use environment variables for sensitive data

For production deployment:
1. Set up proper environment variables
2. Use a production WSGI server like Gunicorn
3. Set up proper CORS origins
4. Use HTTPS for secure token transmission
