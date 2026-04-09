"""
Serializers for PatientDoctorMapping.
"""

from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorSerializer


class MappingSerializer(serializers.ModelSerializer):
    """Used for create (accepts patient/doctor IDs)."""

    class Meta:
        model = PatientDoctorMapping
        fields = ('id', 'patient', 'doctor', 'notes', 'assigned_at')
        read_only_fields = ('id', 'assigned_at')

    def validate(self, data):
        patient = data.get('patient')
        doctor = data.get('doctor')
        instance = self.instance

        qs = PatientDoctorMapping.objects.filter(patient=patient, doctor=doctor)
        if instance:
            qs = qs.exclude(pk=instance.pk)
        if qs.exists():
            raise serializers.ValidationError(
                'This doctor is already assigned to the patient.'
            )
        return data


class MappingDetailSerializer(serializers.ModelSerializer):
    """Used for list/retrieve — returns nested patient & doctor objects."""
    patient = PatientSerializer(read_only=True)
    doctor = DoctorSerializer(read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = ('id', 'patient', 'doctor', 'notes', 'assigned_at')
