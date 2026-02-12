from django import forms
from .models import Student
class DateInput(forms.DateInput):
    input_type='date'
class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=[
            'roll_no', 'name','email','phone','course','address'
        ]