# API Documentation

## Base URL
```
http://localhost:8000/api
```

## Authentication
Currently, the API allows anonymous access. For production, JWT authentication is configured:

```
Authorization: Bearer <token>
```

## Response Format
All responses use FHIR-compliant JSON format.

### Success Response
```json
{
  "resourceType": "Bundle",
  "total": 10,
  "entry": []
}
```

### Error Response
```json
{
  "detail": "Error message",
  "code": "ERROR_CODE"
}
```

---

## Endpoints

### 1. Patients

#### List Patients
```
GET /api/patients/
```

**Query Parameters:**
- `gender` - Filter by gender (male, female, other, unknown)
- `family_name` - Filter by family name
- `page` - Page number (default: 1)
- `page_size` - Items per page (default: 20)

**Example:**
```
GET /api/patients/?gender=male&page=1
```

**Response:**
```json
{
  "count": 45,
  "next": "http://localhost:8000/api/patients/?page=2",
  "previous": null,
  "results": [
    {
      "resourceType": "Patient",
      "id": 1,
      "identifier": [
        {
          "system": "https://hopital.fr/identifiers",
          "value": "uuid-string"
        }
      ],
      "name": [
        {
          "family": "Dupont",
          "given": ["Jean"]
        }
      ],
      "gender": "male",
      "birthDate": "1980-01-15",
      "meta": {
        "lastUpdated": "2024-04-16T10:00:00Z"
      }
    }
  ]
}
```

#### Create Patient
```
POST /api/patients/
Content-Type: application/json
```

**Request Body:**
```json
{
  "family_name": "Dupont",
  "given_name": "Jean",
  "gender": "male",
  "birth_date": "1980-01-15"
}
```

**Response:** `201 Created`
```json
{
  "resourceType": "Patient",
  "id": 1,
  "identifier": [
    {
      "system": "https://hopital.fr/identifiers",
      "value": "550e8400-e29b-41d4-a716-446655440000"
    }
  ],
  "name": [
    {
      "family": "Dupont",
      "given": ["Jean"]
    }
  ],
  "gender": "male",
  "birthDate": "1980-01-15",
  "meta": {
    "lastUpdated": "2024-04-16T10:00:00Z"
  }
}
```

#### Get Patient
```
GET /api/patients/{id}/
```

**Response:** `200 OK`
(Same format as Create Patient response)

#### Update Patient
```
PUT /api/patients/{id}/
Content-Type: application/json
```

**Request Body:**
```json
{
  "family_name": "Dupont-Martin",
  "given_name": "Jean",
  "gender": "male",
  "birth_date": "1980-01-15"
}
```

**Response:** `200 OK`

#### Delete Patient
```
DELETE /api/patients/{id}/
```

**Response:** `204 No Content`

#### Get Patient Observations
```
GET /api/patients/{id}/observations/
```

**Query Parameters:**
- `date_from` - Filter from date (ISO-8601)
- `date_to` - Filter to date (ISO-8601)

**Example:**
```
GET /api/patients/1/observations/?date_from=2024-01-01&date_to=2024-12-31
```

**Response:** `200 OK`
```json
[
  {
    "resourceType": "Observation",
    "id": 1,
    "status": "final",
    "code": {
      "coding": [
        {
          "system": "http://loinc.org",
          "code": "8867-4",
          "display": "Heart rate"
        }
      ]
    },
    "subject": {
      "reference": "Patient/1",
      "display": "Dupont Jean"
    },
    "effectiveDateTime": "2024-04-16T10:00:00Z",
    "valueQuantity": {
      "value": 72,
      "unit": "bpm",
      "system": "http://unitsofmeasure.org",
      "code": "bpm"
    },
    "issued": "2024-04-16T10:05:00Z"
  }
]
```

#### Search Patients
```
GET /api/patients/search/?q=dupont
```

**Query Parameters:**
- `q` - Search query (minimum 2 characters)

**Response:** `200 OK`
(Same format as List Patients)

---

### 2. Observations

#### List Observations
```
GET /api/observations/
```

**Query Parameters:**
- `patient` - Filter by patient ID
- `observation_type` - Filter by type
- `effective_date__gte` - Filter from date
- `effective_date__lte` - Filter to date
- `value__gte` - Filter from value
- `value__lte` - Filter to value
- `page` - Page number
- `page_size` - Items per page

**Example:**
```
GET /api/observations/?observation_type=heart-rate&value__gte=60&value__lte=100
```

**Response:** `200 OK`
(Paginated list of observations)

#### Create Observation
```
POST /api/observations/
Content-Type: application/json
```

**Request Body:**
```json
{
  "patient_id": 1,
  "observation_type": "heart-rate",
  "value": 72,
  "unit": "bpm",
  "effective_date": "2024-04-16T10:00:00Z"
}
```

**Response:** `201 Created`
(Same format as Get Observation response)

#### Get Observation
```
GET /api/observations/{id}/
```

**Response:** `200 OK`
```json
{
  "resourceType": "Observation",
  "id": 1,
  "status": "final",
  "code": {
    "coding": [
      {
        "system": "http://loinc.org",
        "code": "8867-4",
        "display": "Heart rate"
      }
    ]
  },
  "subject": {
    "reference": "Patient/1",
    "display": "Dupont Jean"
  },
  "effectiveDateTime": "2024-04-16T10:00:00Z",
  "valueQuantity": {
    "value": 72,
    "unit": "bpm",
    "system": "http://unitsofmeasure.org",
    "code": "bpm"
  },
  "issued": "2024-04-16T10:05:00Z"
}
```

#### Update Observation
```
PUT /api/observations/{id}/
Content-Type: application/json
```

**Request Body:**
```json
{
  "patient_id": 1,
  "observation_type": "heart-rate",
  "value": 75,
  "unit": "bpm",
  "effective_date": "2024-04-16T10:00:00Z"
}
```

**Response:** `200 OK`

#### Delete Observation
```
DELETE /api/observations/{id}/
```

**Response:** `204 No Content`

#### Get Latest Observations
```
GET /api/observations/latest/
```

**Query Parameters:**
- `limit` - Number of results (default: 10)

**Example:**
```
GET /api/observations/latest/?limit=5
```

**Response:** `200 OK`
(List of latest observations)

#### Get Observations by Patient
```
GET /api/observations/by_patient/?patient_id=1
```

**Response:** `200 OK`
(List of observations for patient)

---

## Data Types & Validation

### Patient Fields
| Field | Type | Required | Validation |
|-------|------|----------|-----------|
| family_name | String | Yes | Max 100 chars |
| given_name | String | Yes | Max 100 chars |
| gender | String | Yes | male, female, other, unknown |
| birth_date | Date | Yes | ISO-8601 format (YYYY-MM-DD) |

### Observation Fields
| Field | Type | Required | Validation |
|-------|------|----------|-----------|
| patient_id | Integer | Yes | Must be valid patient ID |
| observation_type | String | Yes | blood-pressure, heart-rate, temperature, weight, height |
| value | Decimal | Yes | Numeric value with up to 2 decimal places |
| unit | String | Yes | Max 20 chars |
| effective_date | DateTime | Yes | ISO-8601 format |

### Gender Values
- `male` - Male
- `female` - Female
- `other` - Other
- `unknown` - Unknown

### Observation Types
| Type | Display | Unit | LOINC Code |
|------|---------|------|-----------|
| blood-pressure | Blood Pressure | mmHg | 85354-9 |
| heart-rate | Heart Rate | bpm | 8867-4 |
| temperature | Temperature | °C | 8310-5 |
| weight | Weight | kg | 29463-7 |
| height | Height | cm | 8302-2 |

---

## Error Codes

### 400 Bad Request
```json
{
  "field": ["Error message"]
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Internal Server Error
```json
{
  "detail": "Internal server error"
}
```

---

## Examples

### Create a patient and add observations

#### Step 1: Create Patient
```bash
curl -X POST http://localhost:8000/api/patients/ \
  -H "Content-Type: application/json" \
  -d '{
    "family_name": "Dupont",
    "given_name": "Jean",
    "gender": "male",
    "birth_date": "1980-01-15"
  }'
```

#### Step 2: Add Observation
```bash
curl -X POST http://localhost:8000/api/observations/ \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "observation_type": "heart-rate",
    "value": 72,
    "unit": "bpm",
    "effective_date": "2024-04-16T10:00:00Z"
  }'
```

#### Step 3: Get Patient Observations
```bash
curl http://localhost:8000/api/patients/1/observations/
```

---

## Pagination

Default pagination is 20 items per page.

### Request
```
GET /api/patients/?page=2&page_size=10
```

### Response Headers
```
Link: <http://localhost:8000/api/patients/?page=3>; rel="next", 
      <http://localhost:8000/api/patients/?page=1>; rel="previous"
```

### Response Body
```json
{
  "count": 100,
  "next": "http://localhost:8000/api/patients/?page=3",
  "previous": "http://localhost:8000/api/patients/?page=1",
  "results": []
}
```

---

## Filtering Examples

### Filter patients by gender
```
GET /api/patients/?gender=female
```

### Filter observations by type and date range
```
GET /api/observations/?observation_type=temperature&effective_date__gte=2024-01-01&effective_date__lte=2024-12-31
```

### Filter observations by value range
```
GET /api/observations/?observation_type=heart-rate&value__gte=60&value__lte=100
```

### Combine filters
```
GET /api/observations/?patient=1&observation_type=blood-pressure&effective_date__gte=2024-04-01
```

---

## Version
API Version: 1.0.0
Last Updated: 2024-04-16
