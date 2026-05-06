# FHIR Medical API - Architecture & Design

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                       FHIR Medical API System                   │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────┐          ┌─────────────────┐
│   React UI      │◄────────►│  Django REST    │
│   (Port 3000)   │   HTTP   │  API (8000)     │
└─────────────────┘          └────────┬────────┘
        │                             │
        │                    ┌────────▼─────────┐
        │                    │   SQLite/PostgreSQL
        │                    │   Database       │
        └────────────────────┴──────────────────┘

┌──────────────────────────────────────────────────────┐
│           IoT Simulation Client (client_iot.py)      │
│        Sends vital signs to API periodically        │
└──────────────────────────────────────────────────────┘
```

## Architecture Layers

### 1. Presentation Layer (React Frontend)
- **Location**: `frontend/src/`
- **Components**:
  - `App.js` - Main application component
  - `PatientList.js` - Patient list display
  - `PatientForm.js` - Patient creation/editing
  - `ObservationList.js` - Observation list display
  - `ObservationForm.js` - Observation creation/editing
- **Features**:
  - Responsive UI with CSS Grid
  - Tab-based navigation
  - Real-time search and filtering
  - CRUD operations

### 2. API Layer (Django REST Framework)
- **Location**: `fhir_api/`
- **Components**:
  - `views.py` - ViewSets for API endpoints
  - `serializers.py` - FHIR-compliant data serialization
  - `urls.py` - URL routing
  - `validators.py` - Business logic validation

### 3. Data Layer (Models)
- **Location**: `fhir_api/models.py`
- **Models**:
  - `Patient` - Patient demographic data
  - `Observation` - Medical observations/measurements

### 4. Configuration Layer
- **Location**: `config/`
- **Components**:
  - `settings.py` - Django settings
  - `urls.py` - Project URL configuration
  - `wsgi.py` - WSGI application

## Data Models

### Patient Model
```
Patient
├── id (Auto)
├── identifier (UUID)
├── family_name (String, 100)
├── given_name (String, 100)
├── gender (Choice: male, female, other, unknown)
├── birth_date (Date)
├── created_at (DateTime)
├── updated_at (DateTime)
└── Indexes:
    ├── identifier
    └── family_name + given_name
```

### Observation Model
```
Observation
├── id (Auto)
├── patient (ForeignKey → Patient)
├── observation_type (Choice: blood-pressure, heart-rate, temperature, weight, height)
├── value (Decimal, 10.2)
├── unit (String, 20)
├── effective_date (DateTime)
├── created_at (DateTime)
└── Indexes:
    └── patient + effective_date
```

## FHIR Compliance

### Patient Resource (FHIR R4)
```json
{
  "resourceType": "Patient",
  "id": "integer",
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

### Observation Resource (FHIR R4)
```json
{
  "resourceType": "Observation",
  "id": "integer",
  "status": "final",
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "LOINC-CODE",
        "display": "Type Name"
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

## API Endpoints Structure

```
/api/
├── /patients/
│   ├── GET          (List all)
│   ├── POST         (Create)
│   ├── /{id}/
│   │   ├── GET      (Retrieve)
│   │   ├── PUT      (Update)
│   │   ├── DELETE   (Delete)
│   │   └── /observations/
│   │       └── GET  (Get patient observations)
│   └── /search/
│       └── GET      (Search patients)
├── /observations/
│   ├── GET          (List all)
│   ├── POST         (Create)
│   ├── /{id}/
│   │   ├── GET      (Retrieve)
│   │   ├── PUT      (Update)
│   │   ├── DELETE   (Delete)
│   │   └── /history/
│   │       └── GET  (Get history)
│   ├── /latest/
│   │   └── GET      (Latest observations)
│   └── /by_patient/
│       └── GET      (Filter by patient)
├── /schema/
│   └── GET          (OpenAPI schema)
├── /docs/
│   └── GET          (Swagger UI)
└── /redoc/
    └── GET          (ReDoc documentation)
```

## Request/Response Flow

```
1. Client Request
   ↓
2. Django URL Router
   ↓
3. ViewSet (CRUD Handler)
   ↓
4. Serializer (Data Validation & Conversion)
   ↓
5. Model (Database Operation)
   ↓
6. Serializer (FHIR Formatting)
   ↓
7. Response to Client
```

## Database Schema

```sql
-- Patient Table
CREATE TABLE fhir_api_patient (
    id SERIAL PRIMARY KEY,
    identifier UUID UNIQUE NOT NULL,
    family_name VARCHAR(100) NOT NULL,
    given_name VARCHAR(100) NOT NULL,
    gender VARCHAR(10) NOT NULL,
    birth_date DATE NOT NULL,
    created_at TIMESTAMP AUTO_NOW_ADD,
    updated_at TIMESTAMP AUTO_NOW
);
CREATE INDEX idx_patient_identifier ON fhir_api_patient(identifier);
CREATE INDEX idx_patient_name ON fhir_api_patient(family_name, given_name);

-- Observation Table
CREATE TABLE fhir_api_observation (
    id SERIAL PRIMARY KEY,
    patient_id INTEGER FOREIGN KEY,
    observation_type VARCHAR(50) NOT NULL,
    value DECIMAL(10, 2) NOT NULL,
    unit VARCHAR(20) NOT NULL,
    effective_date TIMESTAMP NOT NULL,
    created_at TIMESTAMP AUTO_NOW_ADD
);
CREATE INDEX idx_observation_patient_date ON fhir_api_observation(patient_id, effective_date);
```

## Authentication & Security

### Current Setup (Development)
- Anonymous access allowed
- Basic authentication configured
- Session authentication available

### Production Setup
- JWT tokens (via `djangorestframework-simplejwt`)
- Token refresh mechanism
- CORS headers validation
- HTTPS enforcement
- CSRF protection

## Validation Flow

```
Input Data
    ↓
1. Serializer Field Validation
   - Type checking
   - Format validation
   - Length constraints
    ↓
2. Model Validation
   - Choices validation
   - Relationships validation
    ↓
3. Custom Validation
   - FHIR schema validation
   - Business logic validation
    ↓
4. Database Constraints
   - Unique constraints
   - Foreign key constraints
    ↓
Valid Data → Database
or
Error Response → Client
```

## Performance Optimization

### Database Optimization
- ✓ Indexed on frequently queried fields
- ✓ `select_related()` for foreign keys
- ✓ Pagination (default 20 items)
- ✓ Filtering backend integration

### API Optimization
- ✓ Sparse fieldsets support
- ✓ Request/Response compression
- ✓ Connection pooling
- ✓ Query optimization

### Frontend Optimization
- ✓ Component memoization
- ✓ Lazy loading
- ✓ CSS modules
- ✓ Minimal re-renders

## Deployment Architecture

### Development
```
Single Machine Setup
├── Backend: localhost:8000
├── Frontend: localhost:3000
└── Database: SQLite (local file)
```

### Production (Docker)
```
Docker Compose Setup
├── PostgreSQL Container
├── Django Backend Container
├── React Frontend Container
└── Nginx Reverse Proxy (optional)
```

### Scaling (Advanced)
```
Microservices Architecture
├── Load Balancer
├── Multiple Django Instances
├── PostgreSQL with Replication
├── Redis Cache Layer
└── Frontend CDN
```

## Testing Strategy

### Unit Tests
- Model validation
- Serializer functionality
- Validator functions

### Integration Tests
- API endpoints
- Database operations
- Authentication flow

### End-to-End Tests
- Complete user workflows
- Cross-system functionality

## Error Handling

```
┌──────────────────────────────────┐
│    Request Validation Error      │
├──────────────────────────────────┤
│ 400 Bad Request                  │
│ { "field": ["error message"] }   │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│    Resource Not Found Error      │
├──────────────────────────────────┤
│ 404 Not Found                    │
│ { "detail": "Not found." }       │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│    Server Error                  │
├──────────────────────────────────┤
│ 500 Internal Server Error        │
│ { "detail": "error message" }    │
└──────────────────────────────────┘
```

## Monitoring & Logging

### Logging Points
- Request arrival
- Authentication
- Database queries
- Validation errors
- Response generation

### Metrics to Track
- Request response time
- Database query time
- Error rates
- User activity

## Development Workflow

```
1. Feature Branch
   git checkout -b feature/new-feature

2. Make Changes
   - Update models
   - Update serializers
   - Update views
   - Write tests

3. Run Tests
   python manage.py test

4. Code Review
   - Check FHIR compliance
   - Validate performance
   - Security review

5. Merge to Main
   git merge main

6. Deploy
   docker-compose up -d
```

---

## Future Enhancements

- [ ] HL7 v2 support
- [ ] CDA (Clinical Document Architecture) support
- [ ] Real-time notifications (WebSocket)
- [ ] Advanced analytics dashboard
- [ ] Machine learning for anomaly detection
- [ ] Multi-tenant support
- [ ] Advanced security (OAuth2, SAML)
- [ ] Mobile app integration
- [ ] Audit trail & compliance reporting

---

**Document Version**: 1.0.0
**Last Updated**: 2024-04-16
