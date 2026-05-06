from rest_framework.exceptions import ValidationError
try:
    from fhir.resources.patient import Patient as FHIRPatient
    from fhir.resources.observation import Observation as FHIRObservation
except ImportError:
    FHIRPatient = None
    FHIRObservation = None


def validate_fhir_resource(data, resource_type='Patient'):
    """
    Validate FHIR resource structure and content
    """
    if resource_type == 'Patient':
        required_fields = ['identifier', 'name', 'gender', 'birthDate']
        if not isinstance(data.get('identifier'), list) or not data['identifier']:
            raise ValidationError({"identifier": "Identifier array is required and must not be empty"})
        if not isinstance(data.get('name'), list) or not data['name']:
            raise ValidationError({"name": "Name array is required and must not be empty"})
        if data.get('gender') not in ['male', 'female', 'other', 'unknown']:
            raise ValidationError({"gender": "Gender must be one of: male, female, other, unknown"})
        
    elif resource_type == 'Observation':
        if not data.get('code'):
            raise ValidationError({"code": "Code is required"})
        if not data.get('subject'):
            raise ValidationError({"subject": "Subject (patient reference) is required"})
        if not data.get('effectiveDateTime'):
            raise ValidationError({"effectiveDateTime": "Effective date time is required"})
        if not data.get('valueQuantity'):
            raise ValidationError({"valueQuantity": "Value quantity is required"})
    
    # Try FHIR validation if available
    if FHIRPatient and resource_type == 'Patient':
        try:
            FHIRPatient(**data)
            return True
        except Exception as e:
            raise ValidationError({"fhir_validation": str(e)})
    
    elif FHIRObservation and resource_type == 'Observation':
        try:
            FHIRObservation(**data)
            return True
        except Exception as e:
            raise ValidationError({"fhir_validation": str(e)})
    
    return True


def validate_patient_data(data):
    """Validate patient creation/update data"""
    required = ['family_name', 'given_name', 'gender', 'birth_date']
    for field in required:
        if field not in data:
            raise ValidationError({field: f"{field} is required"})
    
    if data.get('gender') not in ['male', 'female', 'other', 'unknown']:
        raise ValidationError({"gender": "Invalid gender choice"})
    
    return True


def validate_observation_data(data):
    """Validate observation creation/update data"""
    required = ['patient_id', 'observation_type', 'value', 'unit', 'effective_date']
    for field in required:
        if field not in data:
            raise ValidationError({field: f"{field} is required"})
    
    valid_types = ['blood-pressure', 'heart-rate', 'temperature', 'weight', 'height']
    if data.get('observation_type') not in valid_types:
        raise ValidationError({"observation_type": "Invalid observation type"})
    
    try:
        float(data.get('value'))
    except (ValueError, TypeError):
        raise ValidationError({"value": "Value must be a valid number"})
    
    return True
