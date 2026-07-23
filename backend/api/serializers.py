from rest_framework import serializers
from django.contrib.auth.models import User
from .models import (
    UserProfile, EmergencyContact, SOSAlert, 
    LocationTracker, PoliceStation, Hospital, 
    SafetyTip, Feedback
)

class UserSerializer(serializers.ModelSerializer):
    phone_number = serializers.CharField(source='profile.phone_number', read_only=True)
    blood_group = serializers.CharField(source='profile.blood_group', read_only=True)
    emergency_message = serializers.CharField(source='profile.emergency_message', read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'phone_number', 'blood_group', 'emergency_message']


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    phone_number = serializers.CharField(required=False, allow_blank=True)
    blood_group = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name', 'phone_number', 'blood_group']

    def create(self, validated_data):
        phone_number = validated_data.pop('phone_number', '')
        blood_group = validated_data.pop('blood_group', 'O+')
        
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        
        UserProfile.objects.create(
            user=user,
            phone_number=phone_number,
            blood_group=blood_group
        )
        
        # Add default emergency hotline contact for the new user
        EmergencyContact.objects.create(
            user=user,
            name="Women Helpline (National)",
            phone_number="1091",
            relationship="Official Helpline",
            is_primary=True
        )
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)
    first_name = serializers.CharField(source='user.first_name', read_only=True)
    last_name = serializers.CharField(source='user.last_name', read_only=True)

    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'phone_number', 'address', 'blood_group', 'emergency_message', 'updated_at']


class EmergencyContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmergencyContact
        fields = ['id', 'user', 'name', 'phone_number', 'relationship', 'is_primary', 'created_at']
        read_only_fields = ['user', 'created_at']


class LocationTrackerSerializer(serializers.ModelSerializer):
    class Meta:
        model = LocationTracker
        fields = ['id', 'user', 'sos_alert', 'latitude', 'longitude', 'speed', 'heading', 'timestamp']
        read_only_fields = ['timestamp']


class SOSAlertSerializer(serializers.ModelSerializer):
    location_updates = LocationTrackerSerializer(many=True, read_only=True)

    class Meta:
        model = SOSAlert
        fields = [
            'id', 'user', 'user_name', 'phone_number', 
            'latitude', 'longitude', 'address', 'battery_level', 
            'trigger_type', 'status', 'siren_active', 
            'created_at', 'resolved_at', 'location_updates'
        ]
        read_only_fields = ['created_at', 'resolved_at']


class PoliceStationSerializer(serializers.ModelSerializer):
    class Meta:
        model = PoliceStation
        fields = '__all__'


class HospitalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospital
        fields = '__all__'


class SafetyTipSerializer(serializers.ModelSerializer):
    class Meta:
        model = SafetyTip
        fields = '__all__'


class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = '__all__'
        read_only_fields = ['created_at']
