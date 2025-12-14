from django import forms
from stock.models import Stock
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from datetime import date, datetime
import re



class StockForm(forms.ModelForm):
    class Meta:
        model = Stock
        fields = '__all__'
        widgets = {
        'Client_name': forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Enter full name', 'minlength': '3', 'maxlength': '50'}),
        'Email' : forms.EmailInput(attrs={'class':'form-control', 'placeholder':'example@domain.com'}),
        'Address' : forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter address', 'aria-describedly':'inputGrouoPrepend'}),
        'Phone_no' : forms.TextInput(attrs={'class':'form-control', 'placeholder':'Enter phone number with country code'}),
        'Gender' : forms.Select(attrs={'class':'form-select', 'id':'validationCustom04'}),
        'Date' : forms.DateInput(attrs={'type': 'date', 'class':'form-control', 'placeholder':'Enter a valid date in YYYY-MM-DD format'}),
            }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

            # name validation
        self.fields['Client_name'].validators.append(
            RegexValidator(
                regex=r'^[A-Za-z\s]{3,50}+$',
                message="Client name should be more than 3 or less than 50 character long"
            )
        )

            # address validation
        self.fields['Address'].validators.append(
            RegexValidator(
                regex=r'^[A-Za-z\s]{3,15}+$',
                message="Address should be more than 3 or less than 15 character long"
            )
        )

            # Phone no validation
        self.fields['Phone_no'].validators.append(
            RegexValidator(
                regex=r'^\+?[0-9]{10,15}$',
                message="Phone number must be 10-15 digits,optionally starting with +"
            )
        )

            # date validation
        self.fields['Date'].validators.append(
            RegexValidator(
                regex=r'^\d{4}-\d{2}-\d{2}$',
                message='Date must be in YYYY-MM-DD format.',
            )
        )

    def clean_emali(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise ValidationError("Email is required.")
            
        if not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z] {2,}$', email):
            raise ValidationError("Please enter a valid email address.")
            
            # Check for duplicate email (if not editing existing instance)
        if self.instance.pk is None and email.objects.filter(email=email).exists():
            raise ValidationError("This is email is already registered.")
            
        return email
        