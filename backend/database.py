from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# PostgreSQL database URL
# Update these credentials according to your PostgreSQL setup
DATABASE_URL = "postgresql://postgres:admin@localhost:5432/fastapi_auth"

engine = create_engine(
    DATABASE_URL,
    pool_timeout=20,
    pool_recycle=-1,
    pool_pre_ping=True,
    connect_args={"connect_timeout": 10}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
