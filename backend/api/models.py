from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=20, blank=True, default='')
    address = models.TextField(blank=True, default='')
    blood_group = models.CharField(max_length=10, blank=True, default='O+')
    emergency_message = models.TextField(
        blank=True, 
        default="EMERGENCY ALERT: I am in danger! Please check my live location and contact emergency services immediately."
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile of {self.user.username}"


class EmergencyContact(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='emergency_contacts')
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=20)
    relationship = models.CharField(max_length=50, default='Family')
    is_primary = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.relationship}) - {self.user.username}"


class SOSAlert(models.Model):
    STATUS_CHOICES = (
        ('ACTIVE', 'Active SOS Alert'),
        ('RESOLVED', 'Resolved'),
        ('CANCELLED', 'Cancelled'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sos_alerts', null=True, blank=True)
    user_name = models.CharField(max_length=100, default='Anonymous User')
    phone_number = models.CharField(max_length=20, blank=True, default='')
    latitude = models.FloatField()
    longitude = models.FloatField()
    address = models.CharField(max_length=255, blank=True, default='Location captured via GPS')
    battery_level = models.IntegerField(default=100)
    trigger_type = models.CharField(max_length=50, default='Manual Button Press')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    siren_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"SOS Alert #{self.id} by {self.user_name} ({self.status})"


class LocationTracker(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='location_history', null=True, blank=True)
    sos_alert = models.ForeignKey(SOSAlert, on_delete=models.CASCADE, related_name='location_updates', null=True, blank=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    speed = models.FloatField(default=0.0)
    heading = models.FloatField(default=0.0)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Loc ({self.latitude}, {self.longitude}) at {self.timestamp}"


class PoliceStation(models.Model):
    name = models.CharField(max_length=150)
    address = models.TextField()
    city = models.CharField(max_length=100, default='Metropolitan Area')
    phone_number = models.CharField(max_length=20)
    hotline = models.CharField(max_length=20, default='100')
    latitude = models.FloatField()
    longitude = models.FloatField()
    distance_km = models.FloatField(default=1.2)
    is_24_7 = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.city}"


class Hospital(models.Model):
    name = models.CharField(max_length=150)
    address = models.TextField()
    city = models.CharField(max_length=100, default='Metropolitan Area')
    phone_number = models.CharField(max_length=20)
    emergency_line = models.CharField(max_length=20, default='108')
    has_ambulance = models.BooleanField(default=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    distance_km = models.FloatField(default=1.8)

    def __str__(self):
        return f"{self.name} - {self.city}"


class SafetyTip(models.Model):
    CATEGORY_CHOICES = (
        ('CAB', 'Cab & Commute Safety'),
        ('NIGHT', 'Night Travel'),
        ('SELF_DEFENSE', 'Physical Self Defense'),
        ('DIGITAL', 'Digital Privacy & Cyber Safety'),
        ('GENERAL', 'General Awareness'),
    )

    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='GENERAL')
    title = models.CharField(max_length=200)
    summary = models.TextField()
    content = models.TextField()
    icon_name = models.CharField(max_length=50, default='ShieldAlert')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.category}] {self.title}"


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    category = models.CharField(max_length=50, default='General Feedback')
    subject = models.CharField(max_length=200)
    message = models.TextField()
    rating = models.IntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback from {self.name} - {self.subject}"
