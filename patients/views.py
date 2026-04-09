"""
Views for Patient CRUD — all require authentication.
Patients are scoped to the authenticated user (created_by).
"""

from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import Patient
from .serializers import PatientSerializer


class PatientListCreateView(APIView):
    """
    GET  /api/patients/  — list patients created by the current user
    POST /api/patients/  — create a new patient
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        patients = Patient.objects.filter(created_by=request.user)
        serializer = PatientSerializer(patients, many=True)
        return Response(
            {'success': True, 'count': patients.count(), 'patients': serializer.data},
            status=status.HTTP_200_OK,
        )

    def post(self, request):
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(
                {'success': True, 'message': 'Patient created successfully.', 'patient': serializer.data},
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {'success': False, 'errors': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )


class PatientDetailView(APIView):
    """
    GET    /api/patients/<id>/  — retrieve a specific patient
    PUT    /api/patients/<id>/  — update a patient
    DELETE /api/patients/<id>/  — delete a patient
    """
    permission_classes = [IsAuthenticated]

    def _get_patient(self, pk, user):
        return get_object_or_404(Patient, pk=pk, created_by=user)

    def get(self, request, pk):
        patient = self._get_patient(pk, request.user)
        serializer = PatientSerializer(patient)
        return Response(
            {'success': True, 'patient': serializer.data},
            status=status.HTTP_200_OK,
        )

    def put(self, request, pk):
        patient = self._get_patient(pk, request.user)
        serializer = PatientSerializer(patient, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {'success': True, 'message': 'Patient updated successfully.', 'patient': serializer.data},
                status=status.HTTP_200_OK,
            )
        return Response(
            {'success': False, 'errors': serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )

    def delete(self, request, pk):
        patient = self._get_patient(pk, request.user)
        patient.delete()
        return Response(
            {'success': True, 'message': 'Patient deleted successfully.'},
            status=status.HTTP_200_OK,
        )
