from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from datetime import datetime

# Create your models here.
class Medicine(models.Model):
    LOCATION_CHOICES = [
    ('Main store', 'Main store'),
    ('Secondary shelf', 'Secondary shelf'),
    ('Cold storage', 'Cold storage'),

    ]
    Medicine_name= models.CharField(max_length=100)
    Form = models.CharField(max_length=100, unique=True)
    Strength = models.CharField(max_length=100)
    Quantity_stock = models.IntegerField(blank=False)
    Batch_no = models.CharField(max_length=100, default='2075')
    Unit_price = models.IntegerField(default=0)
    Expiry_date = models.DateField()
    Supplier_name = models.CharField(max_length=100, default='KTM')
    Location = models.CharField(max_length=100, choices=LOCATION_CHOICES)

  

# def __str__(self):
#     return self.medicine_name

# def clean(self):
#         cleaned_data = super().clean()
#         date = cleaned_data.get('Date')
#         expiry_date = cleaned_data.get('Expiry_date')

#         if date and expiry_date and expiry_date < date:
#             raise ValidationError("Expiry date cannot be earlier than manufacture date.")