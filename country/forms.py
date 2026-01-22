from django import forms
from .models import Country1

class CountryForm(forms.ModelForm):
    class Meta:
        model = Country1
        fields = ['name', 'capital', 'population', 'area',]