# Quick Setup Guide for FarmSetu Weather App

## Step-by-Step Setup Instructions

### Step 1: Navigate to Project Directory
```bash
cd farmsetu_weather_app
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Create .env File
Create a file named `.env` in the project root with:
```
SECRET_KEY=django-insecure-your-secret-key-here-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Step 5: Run Migrations
```bash
python manage.py migrate
```

### Step 6: Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### Step 7: Fetch Initial Data
```bash
# Fetch Maximum Temperature data for UK
python manage.py fetch_weather_data --parameter Tmax --region UK

# Fetch Minimum Temperature data for UK
python manage.py fetch_weather_data --parameter Tmin --region UK

# Fetch Rainfall data for UK
python manage.py fetch_weather_data --parameter Rainfall --region UK
```

### Step 8: Run Development Server
```bash
python manage.py runserver
```

### Step 9: Access the Application
- **Frontend Dashboard**: http://localhost:8000
- **API Root**: http://localhost:8000/api/
- **Admin Panel**: http://localhost:8000/admin/

## Understanding the Assignment

### What You Need to Do:

1. **Project Setup** ✅
   - Django project is created
   - DRF is configured
   - All dependencies are listed

2. **Data Parsing** ✅
   - `parsers.py` contains `MetOfficeParser` class
   - Fetches data from MetOffice URLs
   - Parses text format into structured data

3. **Data Modelling** ✅
   - `WeatherParameter` model - stores parameter types
   - `Region` model - stores regions
   - `WeatherData` model - stores actual weather data
   - `DataFetchLog` model - logs fetch operations

4. **API** ✅
   - RESTful endpoints using DRF ViewSets
   - Filtering and pagination
   - Statistics endpoints
   - Data fetching endpoint

5. **Frontend** ✅
   - Interactive dashboard at `/`
   - Chart.js visualizations
   - Data filtering interface
   - One-click data fetching

6. **Docker** ✅
   - `Dockerfile` for containerization
   - `docker-compose.yml` with PostgreSQL

7. **Deployment** ✅
   - Ready for Heroku, AWS, Azure, GCP
   - Environment variable configuration
   - Static files handling

## Testing the Application

### Test Data Fetching via API:
```bash
curl -X POST http://localhost:8000/api/fetch/fetch_data/ \
  -H "Content-Type: application/json" \
  -d '{"parameter_code": "Tmax", "region_code": "UK"}'
```

### Test Data Retrieval:
```bash
# Get all Tmax data for UK
curl http://localhost:8000/api/weather/?parameter=Tmax&region=UK

# Get statistics
curl http://localhost:8000/api/weather/statistics/?parameter=Tmax&region=UK
```

## Git Workflow

1. **Initialize Git Repository**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: FarmSetu Weather Data Application"
   ```

2. **Create GitHub/GitLab Repository**
   - Go to GitHub/GitLab
   - Create new repository
   - Copy repository URL

3. **Connect and Push**
   ```bash
   git remote add origin <your-repo-url>
   git branch -M main
   git push -u origin main
   ```

4. **Continue Development**
   ```bash
   git add .
   git commit -m "Description of changes"
   git push
   ```

## Deployment Options

### Option 1: Heroku (Easiest)
1. Install Heroku CLI
2. `heroku create your-app-name`
3. `heroku addons:create heroku-postgresql:hobby-dev`
4. `git push heroku main`
5. `heroku run python manage.py migrate`

### Option 2: Docker on Cloud
1. Build Docker image
2. Push to Docker Hub / AWS ECR
3. Deploy to cloud container service
4. Set up PostgreSQL database
5. Configure environment variables

### Option 3: Traditional VPS
1. Set up server (Ubuntu/Debian)
2. Install Python, PostgreSQL, Nginx
3. Clone repository
4. Set up virtual environment
5. Configure Nginx + Gunicorn
6. Set up SSL certificate

## What to Submit

1. **GitHub/GitLab Repository** with:
   - Complete source code
   - README.md
   - requirements.txt
   - Docker files
   - .gitignore

2. **Deployed Application** (if possible):
   - Live URL
   - Working API endpoints
   - Accessible frontend

3. **Documentation**:
   - Setup instructions
   - API documentation
   - Deployment guide

## Common Issues & Solutions

### Issue: Module not found
**Solution**: Make sure virtual environment is activated and all dependencies are installed

### Issue: Database errors
**Solution**: Run `python manage.py migrate`

### Issue: Cannot fetch data from MetOffice
**Solution**: Check internet connection and MetOffice URL format

### Issue: Static files not loading
**Solution**: Run `python manage.py collectstatic`

## Next Steps After Setup

1. Fetch data for multiple parameters and regions
2. Test all API endpoints
3. Explore the frontend dashboard
4. Customize visualizations if needed
5. Deploy to cloud
6. Share repository link with Harshal

Good luck with your assignment! 🚀

