"""
Populate test data into the database
Usage: python manage.py shell < populate_data.py
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from fhir_api.models import Patient, Observation
from datetime import datetime, timedelta
import random

# Clear existing data (optional)
print("Creating test data...")

# Create sample patients
patients_data = [
    {'family_name': 'Dupont', 'given_name': 'Jean', 'gender': 'male', 'birth_date': '1980-01-15'},
    {'family_name': 'Martin', 'given_name': 'Marie', 'gender': 'female', 'birth_date': '1992-05-20'},
    {'family_name': 'Bernard', 'given_name': 'Pierre', 'gender': 'male', 'birth_date': '1965-03-10'},
    {'family_name': 'Dubois', 'given_name': 'Claire', 'gender': 'female', 'birth_date': '1988-07-25'},
    {'family_name': 'Lefevre', 'given_name': 'Thomas', 'gender': 'male', 'birth_date': '1995-12-03'},
]

patients = []
for data in patients_data:
    patient, created = Patient.objects.get_or_create(
        family_name=data['family_name'],
        given_name=data['given_name'],
        defaults={
            'gender': data['gender'],
            'birth_date': data['birth_date']
        }
    )
    patients.append(patient)
    if created:
        print(f"✓ Created patient: {patient.family_name} {patient.given_name}")
    else:
        print(f"  Patient already exists: {patient.family_name} {patient.given_name}")

# Create sample observations
observation_types = ['blood-pressure', 'heart-rate', 'temperature', 'weight', 'height']

# Generate observations for each patient
for patient in patients:
    # Check if patient already has observations
    if patient.observations.count() > 0:
        print(f"  Patient {patient.family_name} already has observations")
        continue
    
    # Create 5 observations per patient
    for i in range(5):
        obs_type = random.choice(observation_types)
        
        # Generate realistic values
        if obs_type == 'heart-rate':
            value = random.randint(60, 100)
            unit = 'bpm'
        elif obs_type == 'blood-pressure':
            value = random.randint(100, 140)
            unit = 'mmHg'
        elif obs_type == 'temperature':
            value = round(random.uniform(36.5, 37.5), 1)
            unit = '°C'
        elif obs_type == 'weight':
            value = random.randint(60, 100)
            unit = 'kg'
        else:  # height
            value = random.randint(160, 200)
            unit = 'cm'
        
        effective_date = datetime.now() - timedelta(days=i, hours=random.randint(0, 23))
        
        observation = Observation.objects.create(
            patient=patient,
            observation_type=obs_type,
            value=value,
            unit=unit,
            effective_date=effective_date
        )
        print(f"  ✓ Created observation: {patient.family_name} - {obs_type}: {value} {unit}")

print("\n✓ Test data created successfully!")
print(f"\nSummary:")
print(f"  Total Patients: {Patient.objects.count()}")
print(f"  Total Observations: {Observation.objects.count()}")
