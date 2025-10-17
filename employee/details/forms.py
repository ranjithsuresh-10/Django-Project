from django import forms
from details.models import Empdetails
class EmpForm(forms.ModelForm):
    class Meta:
        model=Empdetails
        fields = '__all__'