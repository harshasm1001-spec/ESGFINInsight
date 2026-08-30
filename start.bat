@echo off
echo Starting ESGFIN Backend...
start cmd /k "cd backend && .\.venv\Scripts\activate.bat && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

echo Starting ESGFIN Frontend...
start cmd /k "cd frontend && npm run dev"

echo Both servers are starting! You can close this window.
