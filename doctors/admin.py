from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization', 'email', 'contact', 'experience_years', 'available')
    list_filter = ('specialization', 'available')
    search_fields = ('name', 'email', 'specialization')
    readonly_fields = ('created_at', 'updated_at')
