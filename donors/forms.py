from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Donor, BloodRequest


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=False)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data.get('last_name', '')
        if commit:
            user.save()
        return user


class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = [
            'full_name', 'age', 'gender', 'blood_group', 'phone_number',
            'email', 'address', 'city', 'last_donation_date', 'is_available',
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'last_donation_date': forms.DateInput(attrs={'type': 'date'}),
        }


class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = [
            'patient_name', 'blood_group', 'units_needed', 'hospital_name',
            'contact_number', 'status', 'required_by_date', 'notes',
        ]
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
            'required_by_date': forms.DateInput(attrs={'type': 'date'}),
        }
