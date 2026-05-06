# Quick Start Guide

## 🚀 Start Backend (Django)

### Windows
```bash
# Navigate to project directory
cd c:\Users\SALMA\OneDrive\Desktop\sabri tp

# Run startup script
startup.bat
```

### Linux/Mac
```bash
cd /path/to/sabri\ tp
chmod +x startup.sh
./startup.sh
```

### Manual Setup
```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Start server
python manage.py runserver
```

Backend URL: http://localhost:8000

---

## 🎨 Start Frontend (React)

### In a New Terminal
```bash
cd frontend
npm install
npm start
```

Frontend URL: http://localhost:3000

---

## 📚 API Documentation

- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **API Schema**: http://localhost:8000/api/schema/
- **Full Documentation**: See `API_DOCUMENTATION.md`

---

## 🧪 Run Tests

```bash
python manage.py test tests.test_api -v 2
```

---

## 🤖 IoT Simulator

### Run Demo
```bash
python client_iot.py --demo
```

### Send Data
```bash
python client_iot.py --patient-id 1 --observation-type heart-rate --value 72
```

---

## 📝 Create Initial Data

Use the React UI or API to create:

1. **Patient**
   - Name: John Doe
   - Gender: Male
   - Birth Date: 1990-01-15

2. **Observation**
   - Type: Heart Rate
   - Value: 72
   - Unit: bpm

---

## ⚙️ Configuration

### Backend (.env)
Copy `.env.example` to `.env` and modify if needed.

### Frontend (.env.local)
Already configured in `frontend/.env.local`

---

## 🔗 Common URLs

| Service | URL | Purpose |
|---------|-----|---------|
| Django | http://localhost:8000 | API Backend |
| React | http://localhost:3000 | Frontend UI |
| Swagger | http://localhost:8000/api/docs/ | API Docs |
| ReDoc | http://localhost:8000/api/redoc/ | API Reference |
| Admin | http://localhost:8000/admin/ | Django Admin |

---

## 📦 Project Features

✅ FHIR-compliant Patient & Observation resources
✅ REST API with filtering & pagination
✅ React UI with patient & observation management
✅ IoT simulation for medical device data
✅ Comprehensive test suite
✅ Swagger documentation
✅ JWT authentication ready
✅ Database indexing optimized

---

## 🆘 Troubleshooting

### Port already in use
```bash
# Django on different port
python manage.py runserver 8001

# React on different port
PORT=3001 npm start
```

### CORS errors
- Check `CORS_ALLOWED_ORIGINS` in Django settings
- Ensure frontend URL is included

### Database errors
```bash
python manage.py migrate
python manage.py makemigrations
```

---

## 📞 Next Steps

1. Create a patient record
2. Add observations
3. Test filtering and search
4. Run the IoT simulator
5. Check API documentation
6. Run test suite

Happy coding! 🎉
