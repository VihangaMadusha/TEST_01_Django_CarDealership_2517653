from django import forms
from .models import Car

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = [
            'name',
            'brand',
            'year',
            'price',
            'description',
            'fuel_type',
            'is_available',
        ]