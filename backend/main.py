from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional
import jwt
from passlib.context import CryptContext

from database import get_db, engine
from models import Base, User
from schemas import UserCreate, UserLogin, UserResponse, Token

# Simple database setup - no auto-creation
try:
    # Just create tables, assume database exists
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")
    
    # Test connection
    from database import SessionLocal
    from sqlalchemy import text
    test_db = SessionLocal()
    test_db.execute(text("SELECT 1"))
    test_db.close()
    print("✅ Database connection working!")
    
except Exception as e:
    print(f"❌ Database connection failed: {e}")
    print("Please manually create database 'fastapi_auth' in PostgreSQL")

app = FastAPI(title="Authentication API", version="1.0.0")

# CORS middleware - Allow all origins for testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__rounds=4)

# JWT settings
SECRET_KEY = "your-secret-key-here-change-in-production"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        payload = jwt.decode(credentials.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate credentials",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return username
    except jwt.PyJWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

def get_current_user(username: str = Depends(verify_token), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == username).first()
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    return user

@app.post("/register")
def register_user(user: UserCreate):
    print("=" * 50)
    print(f"🚀 REGISTRATION REQUEST RECEIVED!")
    print(f"Username: {user.username}")
    print(f"Email: {user.email}")
    print(f"Full Name: {user.full_name}")
    print("=" * 50)
    
    try:
        # Simple database connection
        from database import SessionLocal
        db = SessionLocal()
        
        print(f"📝 Checking if user exists: {user.username}")
        
        # Quick check
        existing = db.query(User).filter(User.username == user.username).first()
        if existing:
            db.close()
            return {"detail": "Username already exists"}, 400
            
        print(f"🔐 Creating password hash...")
        # Simple hash without bcrypt complexity
        import hashlib
        simple_hash = hashlib.sha256(user.password.encode()).hexdigest()
        
        print(f"💾 Creating user record...")
        new_user = User(
            username=user.username,
            email=user.email,
            full_name=user.full_name,
            hashed_password=simple_hash
        )
        
        print(f"💾 Saving to database...")
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        db.close()
        
        print(f"✅ SUCCESS! User {user.username} saved with ID: {new_user.id}")
        
        return {
            "id": new_user.id,
            "username": new_user.username,
            "email": new_user.email,
            "full_name": new_user.full_name,
            "message": "Registration successful"
        }
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return {"detail": f"Error: {str(e)}"}

@app.post("/login", response_model=Token)
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    print(f"🔐 LOGIN ATTEMPT for: {user.username}")
    
    # Find user by username
    db_user = db.query(User).filter(User.username == user.username).first()
    
    if not db_user:
        print(f"❌ User {user.username} not found")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    print(f"✅ User {user.username} found, checking password...")
    
    # Check password using simple hash (same as registration)
    import hashlib
    input_hash = hashlib.sha256(user.password.encode()).hexdigest()
    
    if input_hash != db_user.hashed_password:
        print(f"❌ Password mismatch for {user.username}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    print(f"✅ Password correct for {user.username}")
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": db_user.username}, expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "username": db_user.username,
            "email": db_user.email,
            "full_name": db_user.full_name
        }
    }

@app.get("/me", response_model=UserResponse)
def read_users_me(current_user: User = Depends(get_current_user)):
    return UserResponse(
        id=current_user.id,
        username=current_user.username,
        email=current_user.email,
        full_name=current_user.full_name,
        created_at=current_user.created_at
    )

@app.get("/")
def read_root():
    print("🏠 ROOT ENDPOINT CALLED")
    return {"message": "Authentication API is running!"}

@app.post("/test")
def test_endpoint():
    print("🧪 TEST ENDPOINT CALLED")
    return {"message": "Test successful!"}

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting server on http://localhost:8001")
    print("📖 API Docs will be available at: http://localhost:8001/docs")
    uvicorn.run(app, host="127.0.0.1", port=8001)
