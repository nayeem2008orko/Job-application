from django.db import forms
class Jobapplications(forms.Form):
    Name = forms.CharField(max_length=100)
    date-of-birth = forms.DateTimeField()
    religion = forms.CharField(max_length=100)
    nationality = forms.CharField()
    HSC = forms.FloatField(decimal_places = 1 , min_value = 2000 , max_value = 2020)
    HS-GRAD = forms.IntegerField(min_value = 2000 , max_value = 2020)
    major = forms.CharField()
    gradyear = forms.IntegerField(min_value = 2000 , max_value = 2025)
    Email = forms.EmailField()
    telephone = forms.IntegerField()
    socials = forms.CharField(max_length=100)
    projects = forms.Char_Field(widget = forms.Textarea)