@echo off
echo ========================================
echo FarmSetu Weather App - Setup Script
echo ========================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Error creating virtual environment!
    pause
    exit /b 1
)

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat

echo Step 3: Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing dependencies!
    pause
    exit /b 1
)

echo Step 4: Creating .env file...
if not exist .env (
    echo SECRET_KEY=django-insecure-change-this-in-production > .env
    echo DEBUG=True >> .env
    echo ALLOWED_HOSTS=localhost,127.0.0.1 >> .env
    echo .env file created!
) else (
    echo .env file already exists, skipping...
)

echo Step 5: Running migrations...
python manage.py migrate
if errorlevel 1 (
    echo Error running migrations!
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Fetch some data: python manage.py fetch_weather_data --parameter Tmax --region UK
echo 2. Run server: python manage.py runserver
echo 3. Open browser: http://localhost:8000
echo.
pause

