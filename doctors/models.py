"""
Doctor model.
"""

from django.db import models


class Doctor(models.Model):
    name = models.CharField(max_length=200)
    specialization = models.CharField(max_length=200)
    contact = models.CharField(max_length=20)
    email = models.EmailField(unique=True)
    experience_years = models.PositiveIntegerField(default=0)
    available = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'doctors'
        ordering = ['name']

    def __str__(self):
        return f'Dr. {self.name} — {self.specialization}'
