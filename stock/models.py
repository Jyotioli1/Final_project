from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import datetime

# Create your models here.
class Stock(models.Model):
    GENDER = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    Client_name = models.CharField(max_length=100)
    Email = models.EmailField( max_length=100, null=True)
    Address = models.TextField(null=True)
    Phone_no = models.CharField(max_length=15, unique=True)
    Gender = models.CharField(max_length=100, null=True, choices=GENDER)
    Date = models.DateField()

   

# def __str__(self):
#     return self.client_name

# def clean(self):
#     "validation dates directly as date objects"
#     if (self.Date and self.ateate < self.Date):
#         raise ValidationError("Date cannot be in the future.")
        
