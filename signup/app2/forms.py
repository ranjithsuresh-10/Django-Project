from django import forms


# class SignupForm(forms.Form):
#     gender_choices=(('male','Male'),('female','Female'))
#     role_choices=(('admin','Admin'),('user','User'))
#
#     name=forms.CharField()
#     password=forms.CharField(widget=forms.PasswordInput)
#     place=forms.CharField()
#     gender=forms.ChoiceField(choices=gender_choices,widget=forms.RadioSelect)
#     role=forms.ChoiceField(choices=role_choices)
#     email=forms.EmailField()

class CalorieForm(forms.Form):
    gender_choices=(('male','Male'),('female','Female'))
    activity_choices=((1.2,'secondary'),
                      (1.375,'lightly active'),
                      (1.55,'moderately active'),
                      (1.725,'very active'),
                      (1.9,'extra active'))


    gender = forms.ChoiceField(choices=gender_choices, widget=forms.RadioSelect)
    weight=forms.CharField()
    height=forms.CharField()
    ages=forms.CharField()
    activity=forms.ChoiceField(choices=activity_choices)

