# 🚀 Quick Start Guide - FarmSetu Weather App

## ⚡ Fastest Way to Get Started

### Option 1: Automated Setup (Windows)
```bash
# Just run the setup script
run_setup.bat
```

### Option 2: Manual Setup

#### 1. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # Linux/Mac
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 3. Create .env File
Create `.env` file with:
```
SECRET_KEY=django-insecure-change-this-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

#### 4. Run Migrations
```bash
python manage.py migrate
```

#### 5. Fetch Data
```bash
python manage.py fetch_weather_data --parameter Tmax --region UK
```

#### 6. Run Server
```bash
python manage.py runserver
```

#### 7. Open Browser
Visit: http://localhost:8000

## 🎯 What to Do Next

1. **Test the Frontend**
   - Open http://localhost:8000
   - Click "Fetch from MetOffice"
   - Select different parameters and regions
   - View charts and statistics

2. **Test the API**
   - Visit http://localhost:8000/api/
   - Try different endpoints
   - Use filters in URLs

3. **Set Up Git**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

4. **Push to GitHub/GitLab**
   - Create repository
   - Push code
   - Share link with Harshal

## 📋 Assignment Checklist

- ✅ Project created
- ✅ Data parser implemented
- ✅ Models created
- ✅ APIs working
- ✅ Frontend ready
- ✅ Docker configured
- ⬜ Git repository set up
- ⬜ Code pushed to GitHub/GitLab
- ⬜ (Optional) Deployed to cloud

## 🆘 Need Help?

- Read `ASSIGNMENT_EXPLANATION.md` for detailed explanation
- Read `SETUP_GUIDE.md` for step-by-step instructions
- Read `README.md` for full documentation

## 📞 Ready to Submit?

1. Test everything works
2. Push to Git
3. Email Harshal with:
   - Repository link
   - Brief description
   - Available time slots for call

Good luck! 🎉

