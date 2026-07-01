from django import forms
from vasanth.models import student

class StudentModelForm(forms.ModelForm):
    class Meta:
        model=student
        fields='__all__'

