from django import forms
from medicine.models import Medicine
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from datetime import date, datetime
import re



class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = '__all__'
        widgets = {
    'Medicine_name': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Enter full name', 'minlength': '3', 'maxlength': '12'}),
    'Form' : forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter valid form'}),
    'Strength' : forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter valid strength', 'aria-describedly':'inputGrouoPrepend'}),
    'Quantity_stock' : forms.NumberInput(attrs={'class':'form-control', 'placeholder':'Enter valid quantity'}),
    'Batch_no' : forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter valid batch number'}),
    'Unit_price' : forms.NumberInput(attrs={'class':'form-control', 'placeholder':'Enter valid price'}),
    'Expiry_date' : forms.DateInput(attrs={'type': 'date', 'class':'form-control', 'placeholder':'Enter a valid date in YYYY-MM-DD format'}),
    'Supplier_name' : forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter valid supplier name'}),
    'Location' : forms.Select(attrs={'class':'form-select', 'id':'validationCustom04'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        #name validations
        self.fields['Medicine_name'].validators.append(
            RegexValidator(
            regex=r"^[A-Za-z]{3,12}+$",
            message="Medicine name should be more than 3 or less than 12 character long"
            )
        )
       
        self.fields['Form'].validators.append(
            RegexValidator(
            regex=r'^[A-Za-z\s]{2,50}$',
            message="Enter a valid form (e.g., tablet, syrup)"
            )
        )
       

        self.fields['Strength'].validators.append(
            RegexValidator(
            regex=r'^\d+(mg|ml|g|mcg)$',
            message="Enter a valid strength (e.g., 500mg, 5ml, 1g, 250mcg)"
            )
        )
        

        self.fields['Quantity_stock'].validators.append(
            RegexValidator(
            regex=r'^[1-9][0-9]*$',
            message="Enter a valid quantity (positive whole number, no leading zeros)"
            )
        )
       

        self.fields['Batch_no'].validators.append(
            RegexValidator(
            regex=r'^[A-Z0-9\-]{3,20}$',
            message="Enter a valid batch number (e.g., B1234, AB-567)"
            )
        )
       
        self.fields['Unit_price'].validators.append(
           RegexValidator(
            regex=r'^\d+(\.\d{1,2})?$',
            message='Enter a valid price (up to 2 decimal places).'
            )
        )

        self.fields['Expiry_date'].validators.append(
            RegexValidator(
            regex=r'^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$',
            message="Enter a valid date in YYYY-MM-DD format"
            )
        )
        

        self.fields['Supplier_name'].validators.append(
           RegexValidator(
            regex=r'^[A-Za-z0-9\s\.,&\-]{2,100}$',
            message="Enter a valid supplier name"
           )
       )
        
        

    