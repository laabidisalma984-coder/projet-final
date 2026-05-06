from rest_framework import serializers
from .models import Patient, Observation, Practitioner, Appointment, Medication, Alert
try:
    from fhir.resources.patient import Patient as FHIRPatient
    from fhir.resources.observation import Observation as FHIRObservation
except ImportError:
    FHIRPatient = None
    FHIRObservation = None


class PatientFHIRSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = ['id', 'identifier', 'family_name', 'given_name', 'gender', 'birth_date', 
                  'phone', 'email', 'address', 'created_at', 'updated_at']
    
    def to_representation(self, instance):
        fhir_data = {
            "resourceType": "Patient",
            "id": str(instance.id),
            "identifier": [
                {
                    "system": "https://hopital.fr/identifiers",
                    "value": str(instance.identifier)
                }
            ],
            "name": [
                {
                    "family": instance.family_name,
                    "given": [instance.given_name]
                }
            ],
            "gender": instance.gender,
            "birthDate": instance.birth_date.isoformat(),
            "meta": {
                "lastUpdated": instance.updated_at.isoformat()
            }
        }
        
        if FHIRPatient:
            try:
                return FHIRPatient(**fhir_data).dict()
            except Exception:
                return fhir_data
        return fhir_data
    
    def to_internal_value(self, data):
        # Handle both plain format (from React) and FHIR format
        if data.get('resourceType') == 'Patient':
            # FHIR format
            internal_data = {
                "identifier": data['identifier'][0]['value'] if data.get('identifier') else None,
                "family_name": data['name'][0]['family'] if data.get('name') else None,
                "given_name": data['name'][0]['given'][0] if data.get('name') else None,
                "gender": data.get('gender'),
                "birth_date": data.get('birthDate')
            }
        else:
            # Plain format (from React form)
            internal_data = {
                "family_name": data.get('family_name'),
                "given_name": data.get('given_name'),
                "gender": data.get('gender'),
                "birth_date": data.get('birth_date'),
                "phone": data.get('phone'),
                "email": data.get('email'),
                "address": data.get('address')
            }
        
        return super().to_internal_value(internal_data)


class ObservationFHIRSerializer(serializers.ModelSerializer):
    patient_id = serializers.PrimaryKeyRelatedField(
        queryset=Patient.objects.all(),
        source='patient',
        write_only=True
    )
    patient_name = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Observation
        fields = ['id', 'patient_id', 'patient_name', 'observation_type', 'value', 'unit', 'effective_date', 'created_at']
    
    def get_patient_name(self, obj):
        return f"{obj.patient.family_name} {obj.patient.given_name}"
    
    def to_representation(self, instance):
        loinc = {
            'blood-pressure': '85354-9',
            'heart-rate': '8867-4',
            'temperature': '8310-5',
            'weight': '29463-7',
            'height': '8302-2'
        }
        
        return {
            "resourceType": "Observation",
            "id": str(instance.id),
            "status": "final",
            "code": {
                "coding": [
                    {
                        "system": "http://loinc.org",
                        "code": loinc.get(instance.observation_type, 'unknown'),
                        "display": instance.get_observation_type_display()
                    }
                ]
            },
            "subject": {
                "reference": f"Patient/{instance.patient.id}",
                "display": f"{instance.patient.family_name} {instance.patient.given_name}"
            },
            "effectiveDateTime": instance.effective_date.isoformat(),
            "valueQuantity": {
                "value": float(instance.value),
                "unit": instance.unit,
                "system": "http://unitsofmeasure.org",
                "code": instance.unit
            },
            "issued": instance.created_at.isoformat()
        }


class PractitionerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Practitioner
        fields = ['id', 'identifier', 'family_name', 'given_name', 'qualification', 
                  'license_number', 'phone', 'email', 'specialty', 'created_at', 'updated_at']
    
    def to_representation(self, instance):
        return {
            "resourceType": "Practitioner",
            "id": str(instance.id),
            "identifier": [
                {
                    "system": "https://hopital.fr/license",
                    "value": instance.license_number
                }
            ],
            "name": [
                {
                    "family": instance.family_name,
                    "given": [instance.given_name]
                }
            ],
            "qualification": {
                "code": instance.qualification,
                "display": instance.get_qualification_display()
            },
            "telecom": [
                {"system": "phone", "value": instance.phone},
                {"system": "email", "value": instance.email}
            ],
            "specialty": instance.specialty,
            "meta": {"lastUpdated": instance.updated_at.isoformat()}
        }


class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField(read_only=True)
    practitioner_name = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Appointment
        fields = ['id', 'identifier', 'patient', 'patient_name', 'practitioner', 
                  'practitioner_name', 'status', 'start_time', 'end_time', 'reason', 
                  'notes', 'location', 'created_at', 'updated_at']
    
    def get_patient_name(self, obj):
        return f"{obj.patient.family_name} {obj.patient.given_name}"
    
    def get_practitioner_name(self, obj):
        return f"Dr. {obj.practitioner.family_name} {obj.practitioner.given_name}" if obj.practitioner else None


class MedicationSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField(read_only=True)
    practitioner_name = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Medication
        fields = ['id', 'identifier', 'patient', 'patient_name', 'practitioner', 
                  'practitioner_name', 'medication_name', 'dosage', 'dosage_unit', 
                  'frequency', 'route', 'start_date', 'end_date', 'reason', 
                  'instructions', 'active', 'created_at', 'updated_at']
    
    def get_patient_name(self, obj):
        return f"{obj.patient.family_name} {obj.patient.given_name}"
    
    def get_practitioner_name(self, obj):
        return f"Dr. {obj.practitioner.family_name} {obj.practitioner.given_name}" if obj.practitioner else None


class AlertSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField(read_only=True)
    observation_details = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = Alert
        fields = ['id', 'identifier', 'patient', 'patient_name', 'observation', 
                  'observation_details', 'severity', 'title', 'message', 'is_resolved', 
                  'created_at', 'resolved_at']
    
    def get_patient_name(self, obj):
        return f"{obj.patient.family_name} {obj.patient.given_name}"
    
    def get_observation_details(self, obj):
        if obj.observation:
            return {
                'type': obj.observation.observation_type,
                'value': float(obj.observation.value),
                'unit': obj.observation.unit
            }
        return None
