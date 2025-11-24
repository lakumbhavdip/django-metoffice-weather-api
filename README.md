# FarmSetu Weather Data Application

A Django REST Framework application to parse and serve UK MetOffice weather data via RESTful APIs with a beautiful frontend dashboard for data visualization.

## 📋 Assignment Overview

This project fulfills the requirements for the FarmSetu coding assignment:

1. ✅ **Project Setup** - Complete Django + DRF setup
2. ✅ **Data Parsing** - Parser for MetOffice weather data files
3. ✅ **Data Modelling** - Django models for weather data storage
4. ✅ **API** - RESTful APIs using Django REST Framework
5. ✅ **Frontend** - Interactive dashboard with Chart.js visualization
6. ✅ **Docker** - Dockerfile and docker-compose.yml for containerization
7. ✅ **Deployment Ready** - Configured for cloud deployment

## 🚀 Features

- **Data Fetching**: Automatically fetch weather data from UK MetOffice
- **Data Storage**: Store parsed data in SQLite (development) or PostgreSQL (production)
- **REST APIs**: Comprehensive API endpoints for weather data access
- **Interactive Dashboard**: Beautiful frontend with charts and data visualization
- **Filtering**: Filter data by parameter, region, year, month
- **Statistics**: Get aggregated statistics (avg, min, max)
- **Docker Support**: Easy deployment with Docker

## 📦 Installation & Setup

### Prerequisites

- Python 3.11+
- pip
- (Optional) Docker and Docker Compose

### Local Development Setup

1. **Clone the repository**
   ```bash
   cd farmsetu_weather_app
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and set your SECRET_KEY
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Frontend: http://localhost:8000
   - API: http://localhost:8000/api/
   - Admin: http://localhost:8000/admin/

### Docker Setup

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Run migrations in Docker**
   ```bash
   docker-compose exec web python manage.py migrate
   ```

3. **Create superuser in Docker**
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

## 📊 Usage

### Fetching Weather Data

#### Option 1: Using Management Command
```bash
python manage.py fetch_weather_data --parameter Tmax --region UK
```

Available parameters:
- `Tmax` - Maximum Temperature
- `Tmin` - Minimum Temperature
- `Tmean` - Mean Temperature
- `Rainfall` - Rainfall
- `Sunshine` - Sunshine hours

Available regions:
- `UK` - United Kingdom


#### Option 2: Using API
```bash
POST /api/fetch/fetch_data/
Content-Type: application/json

{
    "parameter_code": "Tmax",
    "region_code": "UK",
    "date_type": "date"
}
```

#### Option 3: Using Frontend
1. Open http://localhost:8000
2. Select parameter and region
3. Click "Fetch from MetOffice" button

### API Endpoints

#### Weather Data
- `GET /api/weather/` - List all weather data (with filters)
- `GET /api/weather/{id}/` - Get specific weather record
- `GET /api/weather/statistics/` - Get aggregated statistics
- `GET /api/weather/summary/` - Get data summary

**Query Parameters:**
- `parameter` - Filter by parameter code (e.g., Tmax)
- `region` - Filter by region code (e.g., UK)
- `year` - Filter by specific year
- `year_from` - Filter from year
- `year_to` - Filter to year
- `month` - Filter by month (1-12)
- `annual_only` - Show only annual data (true/false)

**Example:**
```
GET /api/weather/?parameter=Tmax&region=UK&year_from=2000&year_to=2023
```

#### Weather Parameters
- `GET /api/parameters/` - List all parameters
- `GET /api/parameters/{id}/` - Get specific parameter

#### Regions
- `GET /api/regions/` - List all regions
- `GET /api/regions/{id}/` - Get specific region

#### Data Fetching
- `POST /api/fetch/fetch_data/` - Fetch data from MetOffice
- `GET /api/fetch-logs/` - Get fetch operation logs

### Frontend Dashboard

The frontend provides:
- **Data Visualization**: Interactive charts showing yearly trends and monthly distributions
- **Statistics**: Average, min, max values
- **Data Table**: Tabular view of weather data
- **Filtering**: Filter by parameter, region, year range, month
- **Data Fetching**: One-click data fetching from MetOffice

## 🗄️ Database Models

### WeatherParameter
Stores different weather parameters (Tmax, Tmin, Rainfall, etc.)

### Region
Stores different regions (UK, England, Scotland, etc.)

### WeatherData
Stores parsed weather data with:
- Parameter and Region (Foreign Keys)
- Year and Month
- Value
- Is Annual flag

### DataFetchLog
Logs all data fetching operations for tracking

## 🐳 Docker

### Dockerfile
The Dockerfile creates a production-ready container with:
- Python 3.11
- All dependencies
- Static files collection
- Gunicorn for production server

### Docker Compose
Includes:
- PostgreSQL database
- Django web application
- Volume persistence
- Health checks

## ☁️ Deployment

### Heroku Deployment

1. **Install Heroku CLI**
2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create Heroku app**
   ```bash
   heroku create your-app-name
   ```

4. **Set environment variables**
   ```bash
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set DEBUG=False
   heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com
   ```

5. **Add PostgreSQL addon**
   ```bash
   heroku addons:create heroku-postgresql:hobby-dev
   ```

6. **Deploy**
   ```bash
   git push heroku main
   ```

7. **Run migrations**
   ```bash
   heroku run python manage.py migrate
   ```

### AWS/Azure/GCP Deployment

1. Build Docker image
2. Push to container registry
3. Deploy to container service (ECS, AKS, Cloud Run)
4. Set up PostgreSQL database
5. Configure environment variables
6. Set up static file serving

## 📝 Git Workflow

```bash
# Initialize git repository
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit: FarmSetu Weather Data Application"

# Add remote repository
git remote add origin <your-repo-url>

# Push to repository
git push -u origin main
```

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage report
```

## 📚 Project Structure

```
farmsetu_weather_app/
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .gitignore
├── README.md
├── weather_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── weather_app/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── parsers.py
│   └── management/
│       └── commands/
│           └── fetch_weather_data.py
└── templates/
    └── index.html
```

## 🎯 Assignment Checklist

- [x] Project Setup (Django + DRF)
- [x] Data Parsing (MetOffice parser)
- [x] Data Modelling (Django models)
- [x] API (RESTful endpoints)
- [x] Frontend (Dashboard with visualization)
- [x] Docker (Dockerfile + docker-compose)
- [x] Deployment Ready (Cloud configuration)
- [x] Git Workflow (Repository structure)
- [x] Documentation (README)

## 👨‍💻 Author

**Bhavdip Lakum**
- Python Developer with 3+ years of experience
- Applied for Python Developer position at FarmSetu

## 📧 Contact

For questions about this assignment, please contact:
- **Harshal Galgale** - CPTO at FarmSetu

## 📄 License

This project is created for FarmSetu coding assignment purposes.

---

**Note**: This application fetches data from UK MetOffice public datasets. Make sure to comply with their terms of use when deploying.

