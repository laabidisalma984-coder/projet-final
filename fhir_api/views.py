from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django_filters import rest_framework as filters
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.utils import timezone
from .models import Patient, Observation, Practitioner, Appointment, Medication, Alert
from .serializers import (PatientFHIRSerializer, ObservationFHIRSerializer, 
                         PractitionerSerializer, AppointmentSerializer, 
                         MedicationSerializer, AlertSerializer)


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all().order_by('-created_at')
    serializer_class = PatientFHIRSerializer
    filter_backends = [filters.DjangoFilterBackend]
    filterset_fields = ['gender', 'family_name']
    permission_classes = [AllowAny]  # Changed to AllowAny for testing
    
    @action(detail=True, methods=['get'])
    def observations(self, request, pk=None):
        """Get all observations for a specific patient with optional date filtering"""
        patient = self.get_object()
        obs = patient.observations.all()
        
        if date_from := request.query_params.get('date_from'):
            obs = obs.filter(effective_date__gte=date_from)
        if date_to := request.query_params.get('date_to'):
            obs = obs.filter(effective_date__lte=date_to)
        
        serializer = ObservationFHIRSerializer(obs, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search patients by name"""
        query = request.query_params.get('q', '')
        if len(query) < 2:
            return Response({"error": "Search query must be at least 2 characters"}, status=400)
        
        patients = Patient.objects.filter(
            family_name__icontains=query
        ) | Patient.objects.filter(
            given_name__icontains=query
        )
        
        serializer = self.get_serializer(patients, many=True)
        return Response(serializer.data)


class ObservationViewSet(viewsets.ModelViewSet):
    queryset = Observation.objects.select_related('patient').all().order_by('-effective_date')
    serializer_class = ObservationFHIRSerializer
    filter_backends = [filters.DjangoFilterBackend]
    filterset_fields = {
        'patient': ['exact'],
        'observation_type': ['exact'],
        'effective_date': ['gte', 'lte', 'exact'],
        'value': ['gte', 'lte']
    }
    permission_classes = [AllowAny]  # Changed to AllowAny for testing
    
    @action(detail=False, methods=['get'])
    def by_patient(self, request):
        """Get observations filtered by patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({"error": "patient_id is required"}, status=400)
        
        try:
            observations = Observation.objects.filter(patient_id=patient_id)
            serializer = self.get_serializer(observations, many=True)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=400)
    
    @action(detail=False, methods=['get'])
    def latest(self, request):
        """Get latest observations for all patients"""
        limit = int(request.query_params.get('limit', 10))
        observations = Observation.objects.select_related('patient').order_by('-effective_date')[:limit]
        serializer = self.get_serializer(observations, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def history(self, request, pk=None):
        """Get history of an observation (simulated)"""
        observation = self.get_object()
        return Response({
            "observation": ObservationFHIRSerializer(observation).data,
            "history": []
        })


class PractitionerViewSet(viewsets.ModelViewSet):
    queryset = Practitioner.objects.all().order_by('-created_at')
    serializer_class = PractitionerSerializer
    filter_backends = [filters.DjangoFilterBackend]
    filterset_fields = ['qualification', 'specialty']
    permission_classes = [AllowAny]
    
    @action(detail=True, methods=['get'])
    def appointments(self, request, pk=None):
        """Get all appointments for a specific practitioner"""
        practitioner = self.get_object()
        appointments = practitioner.appointments.all().order_by('-start_time')
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def available(self, request):
        """Get available practitioners by specialty"""
        specialty = request.query_params.get('specialty', '')
        practitioners = Practitioner.objects.filter(specialty__icontains=specialty) if specialty else Practitioner.objects.all()
        serializer = self.get_serializer(practitioners, many=True)
        return Response(serializer.data)


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all().order_by('-start_time')
    serializer_class = AppointmentSerializer
    filter_backends = [filters.DjangoFilterBackend]
    filterset_fields = {
        'patient': ['exact'],
        'practitioner': ['exact'],
        'status': ['exact'],
        'start_time': ['gte', 'lte']
    }
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        """Get upcoming appointments"""
        now = timezone.now()
        appointments = Appointment.objects.filter(
            start_time__gte=now,
            status__in=['scheduled', 'confirmed']
        ).order_by('start_time')
        limit = int(request.query_params.get('limit', 10))
        serializer = self.get_serializer(appointments[:limit], many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def patient_appointments(self, request):
        """Get all appointments for a patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({"error": "patient_id is required"}, status=400)
        
        appointments = Appointment.objects.filter(patient_id=patient_id).order_by('-start_time')
        serializer = self.get_serializer(appointments, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def confirm(self, request, pk=None):
        """Confirm an appointment"""
        appointment = self.get_object()
        appointment.status = 'confirmed'
        appointment.save()
        return Response(AppointmentSerializer(appointment).data)
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel an appointment"""
        appointment = self.get_object()
        appointment.status = 'cancelled'
        appointment.save()
        return Response(AppointmentSerializer(appointment).data)


class MedicationViewSet(viewsets.ModelViewSet):
    queryset = Medication.objects.all().order_by('-start_date')
    serializer_class = MedicationSerializer
    filter_backends = [filters.DjangoFilterBackend]
    filterset_fields = {
        'patient': ['exact'],
        'practitioner': ['exact'],
        'active': ['exact'],
        'start_date': ['gte', 'lte']
    }
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'])
    def active_medications(self, request):
        """Get active medications for a patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({"error": "patient_id is required"}, status=400)
        
        medications = Medication.objects.filter(patient_id=patient_id, active=True).order_by('-start_date')
        serializer = self.get_serializer(medications, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def patient_medications(self, request):
        """Get all medications (active and inactive) for a patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({"error": "patient_id is required"}, status=400)
        
        medications = Medication.objects.filter(patient_id=patient_id).order_by('-start_date')
        serializer = self.get_serializer(medications, many=True)
        return Response(serializer.data)


class AlertViewSet(viewsets.ModelViewSet):
    queryset = Alert.objects.all().order_by('-created_at')
    serializer_class = AlertSerializer
    filter_backends = [filters.DjangoFilterBackend]
    filterset_fields = {
        'patient': ['exact'],
        'severity': ['exact'],
        'is_resolved': ['exact']
    }
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['get'])
    def critical_alerts(self, request):
        """Get all unresolved critical alerts"""
        alerts = Alert.objects.filter(severity='critical', is_resolved=False).order_by('-created_at')
        serializer = self.get_serializer(alerts, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def patient_alerts(self, request):
        """Get all alerts for a patient"""
        patient_id = request.query_params.get('patient_id')
        if not patient_id:
            return Response({"error": "patient_id is required"}, status=400)
        
        alerts = Alert.objects.filter(patient_id=patient_id).order_by('-created_at')
        serializer = self.get_serializer(alerts, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        """Mark an alert as resolved"""
        alert = self.get_object()
        alert.is_resolved = True
        alert.resolved_at = timezone.now()
        alert.save()
        return Response(AlertSerializer(alert).data)
