from django.contrib import admin
from .models import Patient, Observation, Practitioner, Appointment, Medication, Alert


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('family_name', 'given_name', 'gender', 'birth_date', 'created_at')
    list_filter = ('gender', 'created_at')
    search_fields = ('family_name', 'given_name', 'identifier', 'email', 'phone')
    readonly_fields = ('identifier', 'created_at', 'updated_at')
    fields = ('identifier', 'family_name', 'given_name', 'gender', 'birth_date', 
              'phone', 'email', 'address', 'created_at', 'updated_at')


@admin.register(Observation)
class ObservationAdmin(admin.ModelAdmin):
    list_display = ('patient', 'observation_type', 'value', 'unit', 'effective_date')
    list_filter = ('observation_type', 'effective_date')
    search_fields = ('patient__family_name', 'patient__given_name')
    readonly_fields = ('created_at',)


@admin.register(Practitioner)
class PractitionerAdmin(admin.ModelAdmin):
    list_display = ('family_name', 'given_name', 'qualification', 'license_number', 'email')
    list_filter = ('qualification', 'created_at')
    search_fields = ('family_name', 'given_name', 'license_number', 'email')
    readonly_fields = ('identifier', 'created_at', 'updated_at')
    fields = ('identifier', 'family_name', 'given_name', 'qualification', 'license_number',
              'phone', 'email', 'specialty', 'created_at', 'updated_at')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'practitioner', 'status', 'start_time', 'reason')
    list_filter = ('status', 'start_time', 'created_at')
    search_fields = ('patient__family_name', 'practitioner__family_name', 'reason')
    readonly_fields = ('identifier', 'created_at', 'updated_at')
    fields = ('identifier', 'patient', 'practitioner', 'status', 'start_time', 'end_time',
              'reason', 'notes', 'location', 'created_at', 'updated_at')


@admin.register(Medication)
class MedicationAdmin(admin.ModelAdmin):
    list_display = ('medication_name', 'patient', 'dosage', 'dosage_unit', 'frequency', 'active')
    list_filter = ('active', 'frequency', 'start_date', 'created_at')
    search_fields = ('medication_name', 'patient__family_name', 'reason')
    readonly_fields = ('identifier', 'created_at', 'updated_at')
    fields = ('identifier', 'patient', 'practitioner', 'medication_name', 'dosage', 
              'dosage_unit', 'frequency', 'route', 'start_date', 'end_date', 'reason',
              'instructions', 'active', 'created_at', 'updated_at')


@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('severity', 'title', 'patient', 'is_resolved', 'created_at')
    list_filter = ('severity', 'is_resolved', 'created_at')
    search_fields = ('title', 'message', 'patient__family_name')
    readonly_fields = ('identifier', 'created_at', 'resolved_at')
    fields = ('identifier', 'patient', 'observation', 'severity', 'title', 'message',
              'is_resolved', 'created_at', 'resolved_at')
