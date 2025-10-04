@echo off
echo Setting up React + FastAPI Authentication App...
echo.

echo Step 1: Setting up Backend...
cd backend
echo Creating virtual environment...
python -m venv venv
call venv\Scripts\activate
echo Installing Python dependencies...
pip install -r requirements.txt
echo Backend setup complete!
echo.

echo Step 2: Setting up Frontend...
cd ..\frontend
echo Installing Node.js dependencies...
npm install
echo Frontend setup complete!
echo.

echo Setup complete! 
echo.
echo To run the application:
echo 1. Start PostgreSQL and create database 'fastapi_auth'
echo 2. Update database credentials in backend/database.py
echo 3. Run backend: cd backend && python main.py
echo 4. Run frontend: cd frontend && npm start
echo.
pause
