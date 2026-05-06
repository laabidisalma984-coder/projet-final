@echo off
REM FHIR Medical API - Startup Script for Windows

echo.
echo ========================================
echo FHIR Medical API - Startup
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing Python dependencies...
pip install -r requirements.txt -q

REM Run migrations
echo Running database migrations...
python manage.py makemigrations fhir_api
python manage.py migrate

REM Create superuser if needed
echo.
echo Database setup complete!
echo.

REM Give user choice to create superuser
set /p create_su="Create superuser? (y/n): "
if /i "%create_su%"=="y" (
    python manage.py createsuperuser
)

REM Run server
echo.
echo Starting Django development server on http://localhost:8000
echo Press Ctrl+C to stop
echo.
python manage.py runserver

pause
