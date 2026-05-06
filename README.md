# FHIR Medical API - Project Setup Guide

## Project Overview

This is a comprehensive implementation of an HL7 FHIR-compliant Medical Data Management API built with Django REST Framework and React. The system manages patient records and medical observations with full FHIR compliance.

## Features

✅ **FHIR Compliance** - Full HL7 FHIR standard implementation for Patient and Observation resources
✅ **REST API** - Comprehensive REST API with filtering, pagination, and search
✅ **Authentication** - JWT and Basic authentication support
✅ **React Frontend** - Modern React UI for patient and observation management
✅ **IoT Simulation** - Client for simulating medical device data streams
✅ **Comprehensive Testing** - Full test suite for API validation
✅ **API Documentation** - Swagger UI and ReDoc documentation
✅ **Database Indexing** - Optimized queries with proper indexing

## Project Structure

```
tp-fhir-api/
├── config/                 # Django project settings
│   ├── settings.py        # Main settings
│   ├── urls.py            # URL routing
│   ├── wsgi.py            # WSGI config
│   └── __init__.py
├── fhir_api/              # Main Django app
│   ├── models.py          # Patient & Observation models
│   ├── serializers.py     # FHIR serializers
│   ├── views.py           # ViewSets and API views
│   ├── urls.py            # App URLs
│   ├── validators.py      # FHIR validation logic
│   ├── admin.py           # Django admin config
│   ├── apps.py            # App configuration
│   └── __init__.py
├── frontend/              # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── App.js         # Main App component
│   │   ├── App.css        # App styles
│   │   ├── index.js       # React entry point
│   │   └── index.css
│   ├── public/
│   │   └── index.html
│   └── package.json
├── tests/                 # Test suite
│   └── test_api.py        # API tests
├── client_iot.py          # IoT simulation client
├── manage.py              # Django management
├── requirements.txt       # Python dependencies
└── README.md              # This file

```

## Setup Instructions

### 1. Backend Setup (Django)

#### Create Virtual Environment (Windows)
```bash
cd tp-fhir-api
python -m venv venv
venv\Scripts\activate
```

#### Create Virtual Environment (Linux/Mac)
```bash
cd tp-fhir-api
python3 -m venv venv
source venv/bin/activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
```

#### Initialize Database
```bash
python manage.py makemigrations
python manage.py migrate
```

#### Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

#### Run Development Server
```bash
python manage.py runserver
```

Server will be available at: `http://localhost:8000`

### 2. Frontend Setup (React)

#### Install Node Packages
```bash
cd frontend
npm install
```

#### Start React Development Server
```bash
npm start
```

Frontend will be available at: `http://localhost:3000`

## API Endpoints

### Patients
- `GET /api/patients/` - List all patients
- `POST /api/patients/` - Create new patient
- `GET /api/patients/{id}/` - Retrieve patient details
- `PUT /api/patients/{id}/` - Update patient
- `DELETE /api/patients/{id}/` - Delete patient
- `GET /api/patients/{id}/observations/` - Get patient observations
- `GET /api/patients/search/?q=name` - Search patients

### Observations
- `GET /api/observations/` - List all observations
- `POST /api/observations/` - Create new observation
- `GET /api/observations/{id}/` - Retrieve observation details
- `PUT /api/observations/{id}/` - Update observation
- `DELETE /api/observations/{id}/` - Delete observation
- `GET /api/observations/latest/` - Get latest observations
- `GET /api/observations/by_patient/?patient_id=X` - Get observations by patient

### Documentation
- `GET /api/docs/` - Swagger UI
- `GET /api/redoc/` - ReDoc documentation
- `GET /api/schema/` - OpenAPI schema

## Data Models

### Patient (FHIR Resource)
```json
{
  "resourceType": "Patient",
  "identifier": [
    {
      "system": "https://hopital.fr/identifiers",
      "value": "UUID"
    }
  ],
  "name": [
    {
      "family": "Family Name",
      "given": ["Given Name"]
    }
  ],
  "gender": "male|female|other|unknown",
  "birthDate": "YYYY-MM-DD",
  "meta": {
    "lastUpdated": "ISO-8601 datetime"
  }
}
```

### Observation (FHIR Resource)
```json
{
  "resourceType": "Observation",
  "status": "final",
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "CODE",
        "display": "Type"
      }
    ]
  },
  "subject": {
    "reference": "Patient/ID",
    "display": "Patient Name"
  },
  "effectiveDateTime": "ISO-8601 datetime",
  "valueQuantity": {
    "value": 123.45,
    "unit": "unit",
    "system": "http://unitsofmeasure.org",
    "code": "unit"
  },
  "issued": "ISO-8601 datetime"
}
```

## Testing

### Run API Tests
```bash
python manage.py test tests.test_api -v 2
```

### Run Specific Test
```bash
python manage.py test tests.test_api.PatientTestCase.test_create_patient -v 2
```

### Run with Coverage
```bash
coverage run --source='.' manage.py test tests.test_api
coverage report
```

## IoT Simulation

### Run Demo
```bash
python client_iot.py --demo
```

### Send Single Observation
```bash
python client_iot.py --patient-id 1 --observation-type heart-rate --value 72
```

### Options
- `--api-url` - API base URL (default: http://localhost:8000)
- `--demo` - Run interactive demo
- `--patient-id` - Patient ID for observations
- `--observation-type` - Observation type (heart-rate, blood-pressure, temperature, weight, height)
- `--value` - Observation value

## Filtering & Querying

### Filter Patients
```
GET /api/patients/?gender=male&family_name=Dupont
```

### Filter Observations
```
GET /api/observations/?observation_type=heart-rate&effective_date__gte=2024-01-01
```

### Date Range Query
```
GET /api/observations/?effective_date__gte=2024-01-01&effective_date__lte=2024-12-31
```

### Value Range Query
```
GET /api/observations/?value__gte=100&value__lte=150
```

## Validation

The API implements strict FHIR validation:

1. **Patient Validation**
   - Required fields: family_name, given_name, gender, birth_date
   - Gender must be: male, female, other, unknown
   - Birth date must be valid ISO-8601 date

2. **Observation Validation**
   - Required fields: patient_id, observation_type, value, unit, effective_date
   - Valid types: blood-pressure, heart-rate, temperature, weight, height
   - Value must be numeric
   - Patient must exist

## Configuration

### Django Settings (config/settings.py)

Key configurations:
- **DEBUG**: Set to False in production
- **ALLOWED_HOSTS**: Add your domain
- **DATABASES**: Configure database connection
- **CORS_ALLOWED_ORIGINS**: Add frontend URL for CORS
- **REST_FRAMEWORK**: API settings
- **SPECTACULAR_SETTINGS**: OpenAPI documentation

### React Settings (frontend/.env)

```env
REACT_APP_API_URL=http://localhost:8000/api
```

## Deployment

### Backend (Gunicorn + Nginx)
```bash
pip install gunicorn whitenoise
gunicorn config.wsgi:application --bind 0.0.0.0:8000
```

### Frontend (Build for Production)
```bash
cd frontend
npm run build
```

## Common Issues

### CORS Errors
- Ensure `CORS_ALLOWED_ORIGINS` includes your frontend URL
- Check `CORS_ALLOW_CREDENTIALS` is set correctly

### Database Errors
- Run migrations: `python manage.py migrate`
- Check database permissions and connection

### Port Already in Use
- Django: `python manage.py runserver 8001`
- React: `PORT=3001 npm start`

## Security Notes

⚠️ **Development Only**: Current setup is for development. For production:
- Change `SECRET_KEY`
- Set `DEBUG = False`
- Use environment variables for sensitive data
- Configure proper authentication
- Set up HTTPS
- Configure firewall rules
- Use database backups

## License

This project is provided for educational purposes.

## Support

For issues or questions, refer to:
- [FHIR Documentation](https://www.hl7.org/fhir/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [React Documentation](https://react.dev/)

---

**Created**: 2024
**Version**: 1.0.0
