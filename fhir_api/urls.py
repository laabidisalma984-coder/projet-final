from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

router = DefaultRouter()
router.register(r'patients', views.PatientViewSet)
router.register(r'observations', views.ObservationViewSet)
router.register(r'practitioners', views.PractitionerViewSet)
router.register(r'appointments', views.AppointmentViewSet)
router.register(r'medications', views.MedicationViewSet)
router.register(r'alerts', views.AlertViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
