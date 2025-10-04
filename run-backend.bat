@echo off
cd backend

echo.
echo --- STARTING FASTAPI BACKEND SERVER ---
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate
    pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic PyJWT passlib bcrypt python-multipart email-validator
) else (
    call venv\Scripts\activate
)

python main.py

echo.
echo The script has finished. If there was an error, it will be displayed above.
pause
