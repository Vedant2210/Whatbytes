"""
Serializers for the Doctor model.
"""

from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = (
            'id', 'name', 'specialization', 'contact',
            'email', 'experience_years', 'available',
            'created_at', 'updated_at',
        )
        read_only_fields = ('id', 'created_at', 'updated_at')

    def validate_contact(self, value):
        if not value.replace('+', '').replace('-', '').replace(' ', '').isdigit():
            raise serializers.ValidationError('Contact must contain only digits, spaces, + or -.')
        return value

    def validate_email(self, value):
        # Allow updating without triggering unique error on the same instance
        instance = self.instance
        qs = Doctor.objects.filter(email=value)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError('A doctor with this email already exists.')
        return value
