@echo off
echo ========================================
echo FarmSetu Weather App - Complete Setup
echo ========================================
echo.

REM Check if venv exists
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error creating virtual environment!
        pause
        exit /b 1
    )
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing/updating dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error installing dependencies!
    pause
    exit /b 1
)

echo.
echo Creating .env file if it doesn't exist...
if not exist .env (
    echo SECRET_KEY=django-insecure-change-this-in-production > .env
    echo DEBUG=True >> .env
    echo ALLOWED_HOSTS=localhost,127.0.0.1 >> .env
    echo .env file created!
) else (
    echo .env file already exists.
)

echo.
echo Creating migrations directory if needed...
if not exist "weather_app\migrations" (
    mkdir weather_app\migrations
    echo Created migrations directory.
)

if not exist "weather_app\migrations\__init__.py" (
    echo. > weather_app\migrations\__init__.py
    echo Created migrations __init__.py.
)

echo.
echo Creating migrations...
python manage.py makemigrations weather_app
if errorlevel 1 (
    echo Error creating migrations!
    pause
    exit /b 1
)

echo.
echo Running migrations...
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
echo Testing data fetch...
python manage.py fetch_weather_data --parameter Tmax --region UK
if errorlevel 1 (
    echo.
    echo Warning: Data fetch had an error, but setup is complete.
    echo You can try fetching data manually later.
) else (
    echo.
    echo Successfully fetched sample data!
)

echo.
echo ========================================
echo Next Steps:
echo ========================================
echo 1. Create superuser (optional):
echo    python manage.py createsuperuser
echo.
echo 2. Run development server:
echo    python manage.py runserver
echo.
echo 3. Open browser:
echo    http://localhost:8000
echo.
echo 4. Fetch more data:
echo    python manage.py fetch_weather_data --parameter Tmax --region UK
echo    python manage.py fetch_weather_data --parameter Tmin --region UK
echo    python manage.py fetch_weather_data --parameter Rainfall --region UK
echo.
pause

