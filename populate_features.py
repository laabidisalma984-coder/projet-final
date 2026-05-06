#!/usr/bin/env python
"""
Script to populate database with sample data for new features:
- Practitioners
- Appointments
- Medications
- Alerts
"""

import os
import django
from datetime import datetime, timedelta
from decimal import Decimal
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from fhir_api.models import Patient, Practitioner, Appointment, Medication, Alert, Observation

def create_practitioners():
    """Create sample practitioners"""
    specialties = [
        ('general', 'General Practitioner', 'General Medicine'),
        ('cardiologist', 'Cardiologist', 'Cardiology'),
        ('neurologist', 'Neurologist', 'Neurology'),
        ('pediatrician', 'Pediatrician', 'Pediatrics'),
        ('dermatologist', 'Dermatologist', 'Dermatology'),
    ]
    
    practitioners = []
    
    for i, (qual, qual_display, specialty) in enumerate(specialties):
        practitioner, created = Practitioner.objects.get_or_create(
            license_number=f'LIC{1000 + i}',
            defaults={
                'family_name': f'Dr. Smith',
                'given_name': f'{qual_display.split()[0]}',
                'qualification': qual,
                'phone': f'+1-555-{1000 + i:04d}',
                'email': f'dr_{qual}@hospital.com',
                'specialty': specialty
            }
        )
        if created:
            practitioners.append(practitioner)
            print(f"✓ Created practitioner: {practitioner}")
    
    return practitioners

def create_appointments(patients, practitioners):
    """Create sample appointments"""
    if not patients or not practitioners:
        print("⚠️  Need patients and practitioners for appointments")
        return
    
    statuses = ['scheduled', 'confirmed', 'completed']
    reasons = [
        'Regular Checkup',
        'Follow-up Consultation',
        'Cardiac Assessment',
        'Neurological Evaluation',
        'Skin Examination'
    ]
    
    appointments = []
    now = datetime.now()
    
    for i in range(min(5, len(patients))):
        patient = random.choice(patients)
        practitioner = random.choice(practitioners)
        start_time = now + timedelta(days=random.randint(1, 30), hours=random.randint(9, 17))
        end_time = start_time + timedelta(hours=1)
        
        appointment, created = Appointment.objects.get_or_create(
            patient=patient,
            start_time=start_time,
            defaults={
                'practitioner': practitioner,
                'status': random.choice(statuses),
                'end_time': end_time,
                'reason': random.choice(reasons),
                'location': 'Main Hospital',
                'notes': f'Appointment for {patient.given_name}'
            }
        )
        if created:
            appointments.append(appointment)
            print(f"✓ Created appointment: {appointment}")
    
    return appointments

def create_medications(patients, practitioners):
    """Create sample medications"""
    if not patients or not practitioners:
        print("⚠️  Need patients and practitioners for medications")
        return
    
    medications_data = [
        ('Aspirin', '100', 'mg', 'once_daily', 'Oral', 'Cardiovascular disease prevention'),
        ('Metformin', '500', 'mg', 'twice_daily', 'Oral', 'Type 2 Diabetes'),
        ('Lisinopril', '10', 'mg', 'once_daily', 'Oral', 'Hypertension'),
        ('Atorvastatin', '20', 'mg', 'once_daily', 'Oral', 'High Cholesterol'),
        ('Levothyroxine', '75', 'mcg', 'once_daily', 'Oral', 'Hypothyroidism'),
    ]
    
    medications = []
    
    for i, (med_name, dosage, unit, freq, route, reason) in enumerate(medications_data):
        for patient in random.sample(patients, min(3, len(patients))):
            medication, created = Medication.objects.get_or_create(
                patient=patient,
                medication_name=med_name,
                defaults={
                    'practitioner': random.choice(practitioners),
                    'dosage': Decimal(dosage),
                    'dosage_unit': unit,
                    'frequency': freq,
                    'route': route,
                    'start_date': datetime.now().date() - timedelta(days=random.randint(30, 180)),
                    'reason': reason,
                    'active': True
                }
            )
            if created:
                medications.append(medication)
                print(f"✓ Created medication: {medication}")
    
    return medications

def create_alerts(patients, observations=None):
    """Create sample alerts"""
    if not patients:
        print("⚠️  Need patients for alerts")
        return
    
    alert_types = [
        ('warning', 'High Blood Pressure', 'Patient has elevated blood pressure reading'),
        ('critical', 'Critical Low Oxygen', 'Oxygen saturation below 90%'),
        ('info', 'Medication Reminder', 'Patient has pending medications'),
        ('warning', 'Upcoming Appointment', 'Appointment scheduled in 2 days'),
    ]
    
    alerts = []
    
    for i, (severity, title, message) in enumerate(alert_types):
        for patient in random.sample(patients, min(2, len(patients))):
            alert, created = Alert.objects.get_or_create(
                patient=patient,
                title=title,
                created_at=datetime.now() - timedelta(hours=random.randint(1, 48)),
                defaults={
                    'severity': severity,
                    'message': message,
                    'is_resolved': random.choice([True, False]),
                    'resolved_at': datetime.now() if random.choice([True, False]) else None
                }
            )
            if created:
                alerts.append(alert)
                print(f"✓ Created alert: {alert}")
    
    return alerts

def main():
    """Main function to populate database"""
    print("\n" + "="*50)
    print("🏥 FHIR Medical API - Data Population Script")
    print("="*50 + "\n")
    
    # Get existing patients
    patients = list(Patient.objects.all())
    if not patients:
        print("⚠️  No patients found. Create patients first!")
        return
    
    print(f"Found {len(patients)} existing patients\n")
    
    # Create practitioners
    print("Creating practitioners...")
    practitioners = create_practitioners()
    print(f"✓ Total practitioners: {Practitioner.objects.count()}\n")
    
    # Create appointments
    print("Creating appointments...")
    create_appointments(patients, practitioners)
    print(f"✓ Total appointments: {Appointment.objects.count()}\n")
    
    # Create medications
    print("Creating medications...")
    create_medications(patients, practitioners)
    print(f"✓ Total medications: {Medication.objects.count()}\n")
    
    # Create alerts
    print("Creating alerts...")
    observations = list(Observation.objects.all())
    create_alerts(patients, observations if observations else None)
    print(f"✓ Total alerts: {Alert.objects.count()}\n")
    
    print("="*50)
    print("✅ Database population complete!")
    print("="*50)
    print("\nNew Features Available:")
    print("  👨‍⚕️  Practitioners - View healthcare providers")
    print("  📅 Appointments - Schedule and manage appointments")
    print("  💊 Medications - Track patient medications")
    print("  ⚠️  Alerts - System and patient alerts dashboard")
    print("  📈 Analytics - System statistics and analytics")
    print("\n")

if __name__ == '__main__':
    main()
