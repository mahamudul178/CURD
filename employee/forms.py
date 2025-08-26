from django import forms
from .models import Employee

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ["employee_id", "emploee_name", "employee_email", "employee_contact"]

        widgets = {
            "employee_id": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter Employee ID"}),
            "emploee_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter Full Name"}),
            "employee_email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Enter Email"}),
            "employee_contact": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter Contact Number"}),
        }
