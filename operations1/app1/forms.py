from django import forms

# class AdditionForm(forms.Form):
#     num1=forms.IntegerField()
#     num2=forms.IntegerField()

class BmiForm(forms.Form):
    h=forms.IntegerField()
    w=forms.IntegerField()

