from django.db import models
import uuid
from django.core.validators import MinValueValidator, MaxValueValidator


class Patient(models.Model):
    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
        ('unknown', 'Unknown')
    ]
    
    identifier = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    family_name = models.CharField(max_length=100)
    given_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    birth_date = models.DateField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    address = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['identifier']),
            models.Index(fields=['family_name', 'given_name'])
        ]
    
    def __str__(self):
        return f"{self.family_name} {self.given_name}"


class Observation(models.Model):
    OBS_TYPES = [
        ('blood-pressure', 'Tension artérielle'),
        ('heart-rate', 'Fréquence cardiaque'),
        ('temperature', 'Température corporelle'),
        ('weight', 'Poids'),
        ('height', 'Taille')
    ]
    
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='observations')
    observation_type = models.CharField(max_length=50, choices=OBS_TYPES)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    unit = models.CharField(max_length=20)
    effective_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['patient', 'effective_date'])
        ]
    
    def __str__(self):
        return f"{self.patient} - {self.observation_type}: {self.value} {self.unit}"
    
    def get_observation_type_display(self):
        return dict(self.OBS_TYPES).get(self.observation_type, self.observation_type)


class Practitioner(models.Model):
    QUALIFICATION_CHOICES = [
        ('general', 'General Practitioner'),
        ('cardiologist', 'Cardiologist'),
        ('neurologist', 'Neurologist'),
        ('pediatrician', 'Pediatrician'),
        ('dermatologist', 'Dermatologist'),
        ('surgeon', 'Surgeon'),
        ('psychiatrist', 'Psychiatrist'),
    ]
    
    identifier = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    family_name = models.CharField(max_length=100)
    given_name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=50, choices=QUALIFICATION_CHOICES)
    license_number = models.CharField(max_length=50, unique=True)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    specialty = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['license_number']),
            models.Index(fields=['qualification'])
        ]
    
    def __str__(self):
        return f"Dr. {self.family_name} {self.given_name} ({self.get_qualification_display()})"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('scheduled', 'Scheduled'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
        ('noshow', 'No Show'),
    ]
    
    identifier = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    practitioner = models.ForeignKey(Practitioner, on_delete=models.SET_NULL, null=True, related_name='appointments')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    reason = models.CharField(max_length=255)
    notes = models.TextField(blank=True)
    location = models.CharField(max_length=255, default='Hospital')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['patient', 'start_time']),
            models.Index(fields=['practitioner', 'start_time']),
            models.Index(fields=['status'])
        ]
    
    def __str__(self):
        return f"Appointment: {self.patient} with Dr. {self.practitioner.family_name if self.practitioner else 'N/A'} on {self.start_time}"


class Medication(models.Model):
    DOSAGE_UNITS = [
        ('mg', 'Milligrams'),
        ('mcg', 'Micrograms'),
        ('g', 'Grams'),
        ('ml', 'Milliliters'),
        ('tabs', 'Tablets'),
    ]
    
    FREQUENCY_CHOICES = [
        ('once_daily', 'Once Daily'),
        ('twice_daily', 'Twice Daily'),
        ('three_times', 'Three Times Daily'),
        ('four_times', 'Four Times Daily'),
        ('every_4h', 'Every 4 Hours'),
        ('every_6h', 'Every 6 Hours'),
        ('every_8h', 'Every 8 Hours'),
        ('every_12h', 'Every 12 Hours'),
        ('as_needed', 'As Needed'),
    ]
    
    identifier = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='medications')
    practitioner = models.ForeignKey(Practitioner, on_delete=models.SET_NULL, null=True)
    medication_name = models.CharField(max_length=200)
    dosage = models.DecimalField(max_digits=8, decimal_places=2)
    dosage_unit = models.CharField(max_length=10, choices=DOSAGE_UNITS)
    frequency = models.CharField(max_length=50, choices=FREQUENCY_CHOICES)
    route = models.CharField(max_length=50, default='Oral')  # Oral, IV, Injection, etc.
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    reason = models.CharField(max_length=255)
    instructions = models.TextField(blank=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['patient', 'active']),
            models.Index(fields=['start_date'])
        ]
    
    def __str__(self):
        return f"{self.medication_name} - {self.dosage}{self.dosage_unit} ({self.patient})"


class Alert(models.Model):
    SEVERITY_CHOICES = [
        ('info', 'Information'),
        ('warning', 'Warning'),
        ('critical', 'Critical'),
    ]
    
    identifier = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='alerts')
    observation = models.ForeignKey(Observation, on_delete=models.SET_NULL, null=True, blank=True)
    severity = models.CharField(max_length=20, choices=SEVERITY_CHOICES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(blank=True, null=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['patient', 'is_resolved']),
            models.Index(fields=['severity', 'created_at'])
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.severity.upper()}: {self.title} - {self.patient}"
