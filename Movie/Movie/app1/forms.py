from django import forms
from app1.models import Moivedetails
class MovieForm(forms.ModelForm):
    class Meta:
        model=Moivedetails
        fields = '__all__'