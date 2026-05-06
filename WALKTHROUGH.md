# 🏥 FHIR Medical API - Complete Walkthrough Guide

## Table of Contents
1. [Project Overview](#project-overview)
2. [Getting Started](#getting-started)
3. [Project Structure](#project-structure)
4. [Running the Application](#running-the-application)
5. [Using the System](#using-the-system)
6. [API Endpoints](#api-endpoints)
7. [Frontend Navigation](#frontend-navigation)
8. [Database & Models](#database--models)
9. [Advanced Features](#advanced-features)
10. [Troubleshooting](#troubleshooting)

---

## Project Overview

This is a **FHIR-compliant (HL7 FHIR standard) Medical Data Management System** built with:
- **Backend**: Django REST Framework (Python)
- **Frontend**: React.js (JavaScript)
- **Database**: SQLite
- **API Documentation**: Swagger UI & ReDoc

### What It Does
- ✅ Manage patient records (demographics, contact info)
- ✅ Record medical observations (vital signs: temperature, heart rate, blood pressure, weight, height)
- ✅ Search and filter patient data
- ✅ Provide RESTful API for integration
- ✅ Simulate IoT medical devices

---

## Getting Started

### System Requirements
- Windows, Linux, or macOS
- Python 3.8+
- Node.js 14+ (for frontend)
- ~500MB disk space

### Prerequisites Check
```bash
python --version        # Should be 3.8+
node --version         # Should be 14+
npm --version          # Should be 6+
```

---

## Project Structure

```
sabri tp/
├── config/                    # Django configuration
│   ├── settings.py           # Main Django settings
│   ├── urls.py               # URL routing
│   ├── wsgi.py               # Web server config
│   └── __init__.py
│
├── fhir_api/                 # Main Django app
│   ├── models.py             # Database models (Patient, Observation)
│   ├── serializers.py        # Convert models to JSON (FHIR format)
│   ├── views.py              # API endpoint handlers
│   ├── urls.py               # App-level routing
│   ├── validators.py         # FHIR validation rules
│   ├── admin.py              # Django admin configuration
│   ├── apps.py               # App config
│   └── migrations/           # Database migrations
│
├── frontend/                 # React application
│   ├── src/
│   │   ├── components/       # React components
│   │   │   ├── PatientList.js
│   │   │   ├── PatientForm.js
│   │   │   ├── ObservationList.js
│   │   │   ├── ObservationForm.js
│   │   │   ├── Analytics.js
│   │   │   ├── AlertDashboard.js
│   │   │   └── ...
│   │   ├── App.js            # Main React component
│   │   ├── index.js          # React entry point
│   │   ├── App.css           # Styles
│   │   └── index.css
│   ├── public/
│   │   └── index.html        # HTML template
│   └── package.json          # Node dependencies
│
├── tests/                    # Test suite
│   └── test_api.py          # API unit tests
│
├── .venv/                    # Virtual environment (created by you)
├── db.sqlite3                # SQLite database
├── manage.py                 # Django management command
├── requirements.txt          # Python dependencies
├── client_iot.py            # IoT simulator
├── populate_data.py         # Script to populate sample data
├── startup.bat              # Windows startup script
├── startup.sh               # Linux/Mac startup script
└── README.md                # Basic setup guide
```

---

## Running the Application

### Option 1: Windows Batch (Fastest) ⭐

```bash
cd c:\Users\SALMA\OneDrive\Desktop\sabri tp
startup.bat
```

This automatically:
- Creates virtual environment (if needed)
- Installs dependencies
- Runs database migrations
- Starts Django server on port 8000

### Option 2: Manual Setup

#### Step 1: Start Backend (Terminal 1)
```bash
cd c:\Users\SALMA\OneDrive\Desktop\sabri tp

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate

# Start Django server
python manage.py runserver
```

**Output should show:**
```
Starting development server at http://127.0.0.1:8000/
```

#### Step 2: Start Frontend (Terminal 2)
```bash
cd c:\Users\SALMA\OneDrive\Desktop\sabri tp\frontend

# Install Node packages
npm install

# Start React development server
npm start
```

**Output should show:**
```
Compiled successfully!
You can now view the app in the browser.
Local: http://localhost:3000
```

### ✅ Verify Everything is Running

Open these URLs in your browser:

| URL | Expected | Status |
|-----|----------|--------|
| http://localhost:3000 | React UI loads | ✅ Frontend |
| http://localhost:8000 | Django page | ✅ Backend |
| http://localhost:8000/api/patients/ | JSON list of patients | ✅ API Working |

---

## Using the System

### Basic Workflow

#### 1️⃣ **Create a Patient**
Navigate to **React UI** (http://localhost:3000)
- Click "Add Patient" or "Patient Form" tab
- Fill in:
  - **First Name**: John
  - **Last Name**: Doe
  - **Gender**: Male
  - **Birth Date**: 1990-01-15
  - **Phone**: +33612345678 (optional)
  - **Email**: john@example.com (optional)
  - **Address**: 123 Medical St (optional)
- Click "Save Patient"

#### 2️⃣ **Add Observations to Patient**
- Go to "Observations" tab
- Click "Add Observation"
- Select the patient you created
- Choose observation type:
  - Blood Pressure (mmHg)
  - Heart Rate (bpm)
  - Temperature (°C)
  - Weight (kg)
  - Height (cm)
- Enter value and unit
- Set effective date/time
- Click "Save Observation"

#### 3️⃣ **View and Search**
- **Patient List**: See all patients with basic info
- **Search**: Filter by name or date of birth
- **Patient Details**: Click patient name to see all observations
- **Analytics**: View charts and trends (if available)

#### 4️⃣ **Manage Data**
- **Edit**: Click edit icon to modify patient/observation
- **Delete**: Click delete icon to remove (be careful!)
- **Export**: API endpoints for external systems

---

## API Endpoints

### Base URL
```
http://localhost:8000/api/
```

### Patient Endpoints

#### List all patients
```
GET /api/patients/
```
**Response:**
```json
[
  {
    "id": 1,
    "identifier": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
    "family_name": "Doe",
    "given_name": "John",
    "gender": "male",
    "birth_date": "1990-01-15",
    "phone": "+33612345678",
    "email": "john@example.com",
    "address": "123 Medical St",
    "created_at": "2026-04-20T10:30:00Z",
    "updated_at": "2026-04-20T10:30:00Z"
  }
]
```

#### Get single patient
```
GET /api/patients/{id}/
```

#### Create patient
```
POST /api/patients/
Content-Type: application/json

{
  "family_name": "Doe",
  "given_name": "John",
  "gender": "male",
  "birth_date": "1990-01-15",
  "phone": "+33612345678",
  "email": "john@example.com",
  "address": "123 Medical St"
}
```

#### Update patient
```
PATCH /api/patients/{id}/
Content-Type: application/json

{
  "phone": "+33687654321"
}
```

#### Delete patient
```
DELETE /api/patients/{id}/
```

---

### Observation Endpoints

#### List all observations
```
GET /api/observations/
```

#### List patient's observations
```
GET /api/observations/?patient={patient_id}
```

#### Get single observation
```
GET /api/observations/{id}/
```

#### Create observation
```
POST /api/observations/
Content-Type: application/json

{
  "patient": 1,
  "observation_type": "heart-rate",
  "value": "72.00",
  "unit": "bpm",
  "effective_date": "2026-04-20T14:30:00Z"
}
```

#### Observation types available:
- `blood-pressure` - Mmhg
- `heart-rate` - bpm
- `temperature` - °C
- `weight` - kg
- `height` - cm

#### Update observation
```
PATCH /api/observations/{id}/
Content-Type: application/json

{
  "value": "75.00"
}
```

#### Delete observation
```
DELETE /api/observations/{id}/
```

---

### API Documentation

#### Interactive Swagger UI
```
http://localhost:8000/api/docs/
```
- Try out API calls directly
- See request/response schemas
- View parameter descriptions

#### ReDoc Documentation
```
http://localhost:8000/api/redoc/
```
- Read-only documentation
- Better for reference
- Mobile-friendly

#### OpenAPI Schema
```
http://localhost:8000/api/schema/
```
- Raw OpenAPI/Swagger JSON
- For integration with other tools

---

## Frontend Navigation

### Main Tabs/Sections

#### 👥 Patient List
- View all patients
- Sort by name, creation date
- **Search box**: Filter by name
- **Buttons**: 
  - 📝 Edit - Modify patient info
  - 🗑️ Delete - Remove patient
  - 👁️ View Details - See all observations

#### ➕ Patient Form
- Create new patients
- Fields: First Name, Last Name, Gender, Birth Date, Phone, Email, Address
- Validation: All required fields must be filled
- Success message: "Patient created successfully"

#### 📊 Observation List
- View all observations across all patients
- Shows: Patient name, observation type, value, unit, date
- **Filter**: By observation type
- **Sort**: By date (newest first)

#### ➕ Observation Form
- Add new observations
- **Select Patient**: Dropdown list of all patients
- **Observation Type**: Blood pressure, heart rate, temperature, weight, height
- **Value**: Numeric input
- **Unit**: Auto-filled based on type
- **Effective Date**: When measurement was taken

#### 📈 Analytics (if available)
- Charts showing observation trends
- Patient statistics
- Data visualization

#### 🚨 Alert Dashboard (if available)
- Critical observations
- Alerts based on abnormal values
- Patient notifications

---

## Database & Models

### Patient Model
```python
class Patient(models.Model):
    identifier = UUIDField        # Unique FHIR identifier
    family_name = CharField       # Last name
    given_name = CharField        # First name
    gender = CharField            # male/female/other/unknown
    birth_date = DateField        # Date of birth
    phone = CharField             # Contact phone
    email = EmailField            # Contact email
    address = CharField           # Street address
    created_at = DateTimeField    # Record created time
    updated_at = DateTimeField    # Last updated time
```

### Observation Model
```python
class Observation(models.Model):
    patient = ForeignKey(Patient)      # Links to patient
    observation_type = CharField       # blood-pressure/heart-rate/etc
    value = DecimalField               # Numeric measurement
    unit = CharField                   # Unit of measurement
    effective_date = DateTimeField     # When measurement was taken
    created_at = DateTimeField         # Record created time
```

### Database File
```
db.sqlite3
```
- Location: Root project directory
- Size: ~100KB
- Contains: All patients and observations
- Backup: Copy `db.sqlite3` to backup

---

## Advanced Features

### 1️⃣ IoT Simulator

Generate test observations from medical devices:

```bash
# Demo mode - creates sample data
python client_iot.py --demo

# Send specific observation
python client_iot.py --patient-id 1 --observation-type heart-rate --value 72

# Continuous monitoring
python client_iot.py --patient-id 1 --continuous
```

### 2️⃣ Populate Sample Data

Pre-populate database with test patients:

```bash
python populate_data.py
```

### 3️⃣ Run Tests

Validate API functionality:

```bash
# Run all tests
python manage.py test tests.test_api -v 2

# Run specific test
python manage.py test tests.test_api.APITestCase.test_patient_creation -v 2
```

### 4️⃣ Django Admin Panel

Manage data directly:

```
http://localhost:8000/admin/
```

**Create superuser (one-time):**
```bash
python manage.py createsuperuser
```

Then login with admin credentials.

---

### 5️⃣ Custom Queries

Access Django shell:

```bash
python manage.py shell
```

Then run Python commands:

```python
from fhir_api.models import Patient, Observation

# Get all patients
patients = Patient.objects.all()

# Get specific patient
john = Patient.objects.get(given_name='John')

# Get patient observations
observations = john.observations.all()

# Filter observations by type
heart_rates = john.observations.filter(observation_type='heart-rate')

# Count observations
count = Observation.objects.count()

# Get all male patients
males = Patient.objects.filter(gender='male')

# Create new patient
new_patient = Patient.objects.create(
    family_name='Smith',
    given_name='Jane',
    gender='female',
    birth_date='1995-05-20'
)

# Exit shell
exit()
```

---

### 6️⃣ Database Backup

```bash
# Windows
copy db.sqlite3 db.sqlite3.backup

# Linux/Mac
cp db.sqlite3 db.sqlite3.backup
```

---

### 7️⃣ Reset Database

⚠️ **Warning: This deletes all data!**

```bash
# Delete database
rm db.sqlite3

# Recreate from scratch
python manage.py migrate

# Repopulate sample data
python populate_data.py
```

---

## Troubleshooting

### Issue: Port 8000 already in use

**Solution:**
```bash
# Windows - Find process using port 8000
netstat -ano | findstr :8000

# Kill process (replace PID)
taskkill /PID <PID> /F

# Or use different port
python manage.py runserver 8001
```

### Issue: Port 3000 already in use

**Solution:**
```bash
# Windows - Find process using port 3000
netstat -ano | findstr :3000

# Kill process (replace PID)
taskkill /PID <PID> /F

# Or use different port
set PORT=3001 && npm start
```

### Issue: Module not found error

**Solution:**
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Or for frontend
cd frontend && npm install --force
```

### Issue: Database locked

**Solution:**
```bash
# Delete old database
rm db.sqlite3

# Recreate
python manage.py migrate

# Repopulate
python populate_data.py
```

### Issue: CORS errors

**Cause:** Frontend and backend on different ports
**Solution:** Should work automatically (already configured)

### Issue: Changes not showing in browser

**Solution:**
```bash
# Clear browser cache
# Ctrl+Shift+Delete -> Clear all

# Restart development servers
# Close Terminal windows and restart npm/python
```

---

## Quick Reference

### Common Commands

```bash
# Backend management
python manage.py runserver              # Start server
python manage.py migrate                # Apply migrations
python manage.py makemigrations         # Create migrations
python manage.py createsuperuser        # Create admin user
python manage.py test                   # Run tests
python manage.py shell                  # Python REPL

# Frontend management
npm install                             # Install packages
npm start                               # Start dev server
npm build                               # Build for production
npm test                                # Run React tests

# Project utilities
python client_iot.py --demo            # Run IoT simulator
python populate_data.py                 # Add sample data
```

### Key URLs

| URL | Purpose |
|-----|---------|
| http://localhost:3000 | React frontend |
| http://localhost:8000 | Django backend |
| http://localhost:8000/api/patients/ | Patient API |
| http://localhost:8000/api/observations/ | Observation API |
| http://localhost:8000/api/docs/ | Swagger UI |
| http://localhost:8000/api/redoc/ | ReDoc |
| http://localhost:8000/admin/ | Django admin |

---

## Support & Learning

### FHIR Standard
- Official: https://www.hl7.org/fhir/
- Patient Resource: https://www.hl7.org/fhir/patient.html
- Observation Resource: https://www.hl7.org/fhir/observation.html

### Django Documentation
- Django Docs: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/

### React Documentation
- React Docs: https://react.dev/
- React Components: https://react.dev/reference/react

---

## Next Steps

1. ✅ Run the application
2. ✅ Create a test patient
3. ✅ Add observations
4. ✅ Explore the API with Swagger UI
5. ✅ Customize components and models
6. ✅ Add more features

Enjoy! 🎉
