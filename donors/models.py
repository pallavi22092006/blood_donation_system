from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse


BLOOD_GROUP_CHOICES = [
    ('A+', 'A+'), ('A-', 'A-'),
    ('B+', 'B+'), ('B-', 'B-'),
    ('AB+', 'AB+'), ('AB-', 'AB-'),
    ('O+', 'O+'), ('O-', 'O-'),
]

GENDER_CHOICES = [
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other'),
]

REQUEST_STATUS_CHOICES = [
    ('PENDING', 'Pending'),
    ('APPROVED', 'Approved'),
    ('FULFILLED', 'Fulfilled'),
    ('REJECTED', 'Rejected'),
]


class Donor(models.Model):
    """A registered blood donor record."""
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donors')
    full_name = models.CharField(max_length=150)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES)
    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    address = models.TextField()
    city = models.CharField(max_length=100)
    last_donation_date = models.DateField(null=True, blank=True)
    is_available = models.BooleanField(default=True, help_text="Available to donate?")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.full_name} ({self.blood_group})"

    def get_absolute_url(self):
        return reverse('donor-detail', kwargs={'pk': self.pk})


class BloodRequest(models.Model):
    """A request for blood raised by/for a patient."""
    requested_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blood_requests')
    patient_name = models.CharField(max_length=150)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUP_CHOICES)
    units_needed = models.PositiveIntegerField(default=1)
    hospital_name = models.CharField(max_length=200)
    contact_number = models.CharField(max_length=15)
    status = models.CharField(max_length=10, choices=REQUEST_STATUS_CHOICES, default='PENDING')
    required_by_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.patient_name} needs {self.blood_group}"

    def get_absolute_url(self):
        return reverse('request-detail', kwargs={'pk': self.pk})
