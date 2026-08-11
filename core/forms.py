from django import forms
from .models import Donor, BloodRequest


class DonorForm(forms.ModelForm):
    class Meta:
        model = Donor
        fields = ["full_name", "blood_type", "email", "barangay", "is_available"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control"}),
            "blood_type": forms.Select(attrs={"class": "form-select"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
            "barangay": forms.TextInput(attrs={"class": "form-control"}),
            "is_available": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }


class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ["patient_name", "blood_type_needed", "hospital", "urgency"]
        widgets = {
            "patient_name": forms.TextInput(attrs={"class": "form-control"}),
            "blood_type_needed": forms.Select(attrs={"class": "form-select"}),
            "hospital": forms.TextInput(attrs={"class": "form-control"}),
            "urgency": forms.Select(attrs={"class": "form-select"}),
        }