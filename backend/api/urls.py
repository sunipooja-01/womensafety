from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    RegisterView, ProfileView, EmergencyContactViewSet,
    SOSAlertViewSet, LocationTrackerViewSet, PoliceStationViewSet,
    HospitalViewSet, SafetyTipViewSet, FeedbackViewSet, system_stats
)

router = DefaultRouter()
router.register(r'contacts', EmergencyContactViewSet, basename='emergency-contacts')
router.register(r'sos', SOSAlertViewSet, basename='sos-alerts')
router.register(r'location', LocationTrackerViewSet, basename='location-tracker')
router.register(r'police', PoliceStationViewSet, basename='police-stations')
router.register(r'hospitals', HospitalViewSet, basename='hospitals')
router.register(r'safety-tips', SafetyTipViewSet, basename='safety-tips')
router.register(r'feedback', FeedbackViewSet, basename='feedback')

urlpatterns = [
    # Auth
    path('auth/register/', RegisterView.as_view(), name='auth_register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile/', ProfileView.as_view(), name='auth_profile'),
    
    # System Stats
    path('stats/', system_stats, name='system_stats'),
    
    # Router endpoints
    path('', include(router.urls)),
]
