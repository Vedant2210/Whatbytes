"""
Views for Patient-Doctor Mapping APIs.
"""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import PatientDoctorMapping
from .serializers import MappingSerializer, MappingDetailSerializer
from patients.models import Patient


class MappingListCreateView(APIView):
    """
    GET  /api/mappings/  — list all patient-doctor mappings
    POST /api/mappings/  — assign a doctor to a patient
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        mappings = PatientDoctorMapping.objects.select_related('patient', 'doctor').all()
        serializer = MappingDetailSerializer(mappings, many=True)
        return Response(
            {'success': True, 'count': mappings.count(), 'mappings': serializer.data},
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = MappingSerializer(data=request.data)
        if serializer.is_valid():
            mapping = serializer.save()
            return Response(
                {
                    'success': True,
                    'message': 'Doctor assigned to patient successfully.',
                    'mapping': MappingDetailSerializer(mapping).data,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {'success': False, 'errors': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class MappingByPatientView(APIView):
    """
    GET /api/mappings/<patient_id>/  — get all doctors assigned to a specific patient
    """
    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id):
        # Verify patient exists
        patient = get_object_or_404(Patient, pk=patient_id)
        mappings = PatientDoctorMapping.objects.select_related('patient', 'doctor').filter(
            patient=patient
        )
        serializer = MappingDetailSerializer(mappings, many=True)
        return Response(
            {
                'success': True,
                'patient': patient.name,
                'count': mappings.count(),
                'mappings': serializer.data,
            },
            status=status.HTTP_200_OK,
        )


class MappingDeleteView(APIView):
    """
    DELETE /api/mappings/<id>/  — remove a doctor from a patient
    """
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        mapping = get_object_or_404(PatientDoctorMapping, pk=pk)
        mapping.delete()
        return Response(
            {'success': True, 'message': 'Doctor removed from patient successfully.'},
            status=status.HTTP_200_OK,
        )
