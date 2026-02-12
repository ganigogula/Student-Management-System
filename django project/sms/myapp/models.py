from django.db import models
import datetime
class Student(models.Model):
    GENDER_CHOICES=[
        ('M', 'Male'),
        ('F','Female'),
        ('O','other')
    ]
    roll_no=models.PositiveIntegerField(unique=True)
    name=models.CharField(max_length=30)
    email=models.EmailField(unique=True)
    phone=models.CharField(max_length=10,blank=True)
    course=models.CharField(max_length=10,blank=True)
    dob=models.DateTimeField(auto_now_add=True)
    address=models.CharField(max_length=20,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
# Create your models here.
