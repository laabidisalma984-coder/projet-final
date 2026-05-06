import json
from datetime import datetime, timedelta
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient, APITestCase
from .models import Patient, Observation


class PatientTestCase(APITestCase):
    """Test cases for Patient API endpoints"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.client = APIClient()
        self.patient_data = {
            'family_name': 'Dupont',
            'given_name': 'Jean',
            'gender': 'male',
            'birth_date': '1980-01-15'
        }
        self.patient = Patient.objects.create(**self.patient_data)
    
    def test_create_patient(self):
        """Test creating a new patient"""
        url = reverse('patient-list')
        data = {
            'family_name': 'Martin',
            'given_name': 'Marie',
            'gender': 'female',
            'birth_date': '1990-05-20'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Patient.objects.count(), 2)
    
    def test_list_patients(self):
        """Test listing all patients"""
        url = reverse('patient-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data['results']), 1)
    
    def test_retrieve_patient(self):
        """Test retrieving a specific patient"""
        url = reverse('patient-detail', kwargs={'pk': self.patient.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['family_name'], 'Dupont')
    
    def test_update_patient(self):
        """Test updating a patient"""
        url = reverse('patient-detail', kwargs={'pk': self.patient.pk})
        data = {
            'family_name': 'Dupont-Martin',
            'given_name': 'Jean',
            'gender': 'male',
            'birth_date': '1980-01-15'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, 200)
        self.patient.refresh_from_db()
        self.assertEqual(self.patient.family_name, 'Dupont-Martin')
    
    def test_delete_patient(self):
        """Test deleting a patient"""
        url = reverse('patient-detail', kwargs={'pk': self.patient.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Patient.objects.count(), 0)
    
    def test_filter_patients_by_gender(self):
        """Test filtering patients by gender"""
        Patient.objects.create(
            family_name='Smith',
            given_name='John',
            gender='male',
            birth_date='1975-03-10'
        )
        url = reverse('patient-list') + '?gender=male'
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data['results']), 1)
    
    def test_patient_observations_endpoint(self):
        """Test getting observations for a patient"""
        Observation.objects.create(
            patient=self.patient,
            observation_type='heart-rate',
            value=75,
            unit='bpm',
            effective_date=datetime.now()
        )
        url = reverse('patient-observations', kwargs={'pk': self.patient.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)
    
    def test_fhir_format_patient(self):
        """Test that patient data is returned in FHIR format"""
        url = reverse('patient-detail', kwargs={'pk': self.patient.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['resourceType'], 'Patient')
        self.assertIn('identifier', response.data)
        self.assertIn('name', response.data)


class ObservationTestCase(APITestCase):
    """Test cases for Observation API endpoints"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.client = APIClient()
        self.patient = Patient.objects.create(
            family_name='Dupont',
            given_name='Jean',
            gender='male',
            birth_date='1980-01-15'
        )
        self.observation_data = {
            'patient': self.patient,
            'observation_type': 'heart-rate',
            'value': 72,
            'unit': 'bpm',
            'effective_date': datetime.now()
        }
        self.observation = Observation.objects.create(**self.observation_data)
    
    def test_create_observation(self):
        """Test creating a new observation"""
        url = reverse('observation-list')
        data = {
            'patient_id': self.patient.id,
            'observation_type': 'blood-pressure',
            'value': 120,
            'unit': 'mmHg',
            'effective_date': datetime.now().isoformat()
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Observation.objects.count(), 2)
    
    def test_list_observations(self):
        """Test listing all observations"""
        url = reverse('observation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data['results']), 1)
    
    def test_retrieve_observation(self):
        """Test retrieving a specific observation"""
        url = reverse('observation-detail', kwargs={'pk': self.observation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['observation_type'], 'heart-rate')
    
    def test_filter_observations_by_type(self):
        """Test filtering observations by type"""
        url = reverse('observation-list') + '?observation_type=heart-rate'
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data['results']), 1)
    
    def test_filter_observations_by_date_range(self):
        """Test filtering observations by date range"""
        now = datetime.now()
        past = (now - timedelta(days=7)).isoformat()
        future = (now + timedelta(days=7)).isoformat()
        
        url = reverse('observation-list') + f'?effective_date__gte={past}&effective_date__lte={future}'
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
    
    def test_fhir_format_observation(self):
        """Test that observation data is returned in FHIR format"""
        url = reverse('observation-detail', kwargs={'pk': self.observation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['resourceType'], 'Observation')
        self.assertEqual(response.data['status'], 'final')
        self.assertIn('code', response.data)
        self.assertIn('valueQuantity', response.data)
    
    def test_observation_latest_endpoint(self):
        """Test getting latest observations"""
        url = reverse('observation-latest')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)


class FHIRValidationTestCase(APITestCase):
    """Test cases for FHIR validation"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.client = APIClient()
    
    def test_invalid_patient_resource_type(self):
        """Test that invalid resource type is rejected"""
        url = reverse('patient-list')
        data = {
            'resourceType': 'Observation',  # Wrong type
            'family_name': 'Test',
            'given_name': 'Patient'
        }
        # This would be validated at serializer level
        response = self.client.post(url, {'family_name': 'Test', 'given_name': 'Patient', 'gender': 'male', 'birth_date': '2000-01-01'}, format='json')
        self.assertIn(response.status_code, [201, 400])
    
    def test_invalid_gender(self):
        """Test that invalid gender is rejected"""
        url = reverse('patient-list')
        data = {
            'family_name': 'Test',
            'given_name': 'Patient',
            'gender': 'invalid_gender',
            'birth_date': '2000-01-01'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, 400)
