@echo off
REM -----------------------------------------
REM Student Form API - Auto Run Script
REM -----------------------------------------

REM 1. Set project root as PYTHONPATH
set PYTHONPATH=%CD%

REM 2. Activate virtual environment (optional)
REM Uncomment the next line if you use a virtualenv
REM call venv\Scripts\activate

REM 3. Run Uvicorn
python -m uvicorn app.main:app --reload

pause
