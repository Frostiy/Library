
from .models import  *
from django import forms

class MuallifForm(forms.Form):
    name = forms.CharField(max_length=255)
    gender = forms.CharField(max_length=255, min_length=3)
    birthdate = forms.DateField()
    books_quantity = forms.IntegerField(min_value=0)
    alive = forms.BooleanField()

class RecordForm(forms.ModelForm):
    class Meta:
        model = Record
        fields = "__all__"