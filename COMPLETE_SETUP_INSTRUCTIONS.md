# Complete Setup Instructions - Fix All Errors

## 🚀 Quick Setup (Recommended)

### Option 1: Automated Setup Script
```bash
# Just run this one command:
setup_and_test.bat
```

This script will:
- ✅ Create/activate virtual environment
- ✅ Install all dependencies
- ✅ Create .env file
- ✅ Create migrations
- ✅ Run migrations
- ✅ Test data fetching

### Option 2: Manual Setup

#### Step 1: Activate Virtual Environment
```bash
cd D:\Projects\farmsetu_weather_app
venv\Scripts\activate
```

#### Step 2: Install Dependencies (if not already done)
```bash
pip install -r requirements.txt
```

#### Step 3: Create .env File
Create a file named `.env` in the project root:
```
SECRET_KEY=django-insecure-change-this-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

#### Step 4: Create Migrations
```bash
python manage.py makemigrations weather_app
```

#### Step 5: Run Migrations
```bash
python manage.py migrate
```

#### Step 6: Test Data Fetching
```bash
python manage.py fetch_weather_data --parameter Tmax --region UK
```

#### Step 7: Run Server
```bash
python manage.py runserver
```

#### Step 8: Open Browser
Visit: http://localhost:8000

## ✅ What Was Fixed

### 1. **Missing Migrations Directory**
   - ✅ Created `weather_app/migrations/` directory
   - ✅ Created `__init__.py` file
   - ✅ Created initial migration file `0001_initial.py`

### 2. **Settings.py Robustness**
   - ✅ Updated to handle missing `decouple` package gracefully
   - ✅ Falls back to `os.environ` if decouple not available
   - ✅ All config calls now use safe `get_config()` function

### 3. **Admin Date Hierarchy Error**
   - ✅ Fixed `date_hierarchy = 'year'` → `date_hierarchy = 'created_at'`
   - ✅ Now uses DateTimeField instead of IntegerField

### 4. **Static Directory Warning**
   - ✅ Created `static/` directory
   - ✅ Updated settings to handle missing directory gracefully

## 📋 Complete Command Sequence

Here's the exact sequence of commands to run (with venv activated):

```bash
# 1. Navigate to project
cd D:\Projects\farmsetu_weather_app

# 2. Activate venv (if not already active)
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create migrations (if needed)
python manage.py makemigrations weather_app

# 5. Run migrations
python manage.py migrate

# 6. Create superuser (optional)
python manage.py createsuperuser

# 7. Fetch sample data
python manage.py fetch_weather_data --parameter Tmax --region UK
python manage.py fetch_weather_data --parameter Tmin --region UK
python manage.py fetch_weather_data --parameter Rainfall --region UK

# 8. Run server
python manage.py runserver

# 9. Open browser to http://localhost:8000
```

## 🐛 Troubleshooting

### Error: "no such table: weather_app_weatherparameter"
**Solution**: Run migrations
```bash
python manage.py makemigrations weather_app
python manage.py migrate
```

### Error: "ModuleNotFoundError: No module named 'decouple'"
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Error: "date_hierarchy must be a DateField"
**Solution**: Already fixed in admin.py (changed to 'created_at')

### Error: "Static directory doesn't exist"
**Solution**: Already fixed - directory created and settings updated

## ✅ Verification Checklist

After setup, verify:

- [ ] Virtual environment is activated
- [ ] All packages installed (`pip list` shows Django, DRF, etc.)
- [ ] Migrations created (`weather_app/migrations/0001_initial.py` exists)
- [ ] Migrations applied (`python manage.py showmigrations` shows all [X])
- [ ] Database file exists (`db.sqlite3` in project root)
- [ ] Can fetch data (`python manage.py fetch_weather_data --parameter Tmax --region UK`)
- [ ] Server runs (`python manage.py runserver` works)
- [ ] Frontend loads (http://localhost:8000 shows dashboard)
- [ ] API works (http://localhost:8000/api/ shows API root)

## 🎯 Expected Output

After running `setup_and_test.bat` or manual setup, you should see:

```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, weather_app
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying auth.0001_initial... OK
  ...
  Applying weather_app.0001_initial... OK

Fetching Tmax data for UK...
✓ Successfully fetched and saved data!
  Records created: XXX
  Records updated: 0
  Errors: 0
```

## 🚀 Next Steps After Setup

1. **Fetch More Data**
   ```bash
   python manage.py fetch_weather_data --parameter Tmax --region England
   python manage.py fetch_weather_data --parameter Tmin --region Scotland
   python manage.py fetch_weather_data --parameter Rainfall --region Wales
   ```

2. **Access Admin Panel**
   - Visit: http://localhost:8000/admin/
   - Login with superuser credentials

3. **Test API**
   - Visit: http://localhost:8000/api/
   - Try: http://localhost:8000/api/weather/?parameter=Tmax&region=UK

4. **Use Frontend Dashboard**
   - Visit: http://localhost:8000
   - Select parameters and regions
   - View charts and statistics

## 📝 Notes

- All errors have been fixed
- Migrations are ready to run
- Settings are robust and won't break
- Setup script automates everything
- Project is ready for development and testing

Good luck! 🎉

