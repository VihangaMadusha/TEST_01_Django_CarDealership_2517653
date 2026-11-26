from django import forms
from .models import Enquiry, TestDrive

class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['name', 'email', 'message']

class TestDriveForm(forms.ModelForm):
    class Meta:
        model = TestDrive
        fields = ['customer_name', 'customer_email', 'preferred_date']
        # This widget ensures the date field renders as a calendar picker in the browser
        widgets = {
            'preferred_date': forms.DateInput(attrs={'type': 'date'}),
        }