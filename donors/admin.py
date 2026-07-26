from django.contrib import admin
from .models import Donor, BloodRequest


@admin.register(Donor)
class DonorAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'blood_group', 'phone_number', 'city', 'is_available', 'created_at')
    list_filter = ('blood_group', 'is_available', 'city')
    search_fields = ('full_name', 'phone_number', 'email', 'city')


@admin.register(BloodRequest)
class BloodRequestAdmin(admin.ModelAdmin):
    list_display = ('patient_name', 'blood_group', 'units_needed', 'hospital_name', 'status', 'created_at')
    list_filter = ('status', 'blood_group')
    search_fields = ('patient_name', 'hospital_name', 'contact_number')
