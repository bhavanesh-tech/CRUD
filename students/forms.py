from django import forms
from .models import Student

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["register_number", "full_name", "email", "department", "year", "phone"]
        widgets = {
            "register_number": forms.TextInput(attrs={"placeholder": "e.g. 26AIML001"}),
            "full_name": forms.TextInput(attrs={"placeholder": "Enter full name"}),
            "email": forms.EmailInput(attrs={"placeholder": "student@example.com"}),
            "department": forms.TextInput(attrs={"placeholder": "e.g. AIML"}),
            "phone": forms.TextInput(attrs={"placeholder": "Enter phone number"}),
        }
