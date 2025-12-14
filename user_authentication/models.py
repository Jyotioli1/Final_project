from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.core.mail import send_mail
from django.conf import settings
import uuid
from django.utils.crypto import get_random_string
from django.utils import timezone

class CustomUser(AbstractUser):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(max_length=100, unique=True, db_index=True)
    is_authenticated = models.BooleanField(default=False)
    login_token = models.CharField(max_length=12, blank=True, null=True)
    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    date_joined = models.DateField(auto_now_add=True)

    #Fields for user roles
    is_admin = models.BooleanField(default=False)
    is_stock = models.BooleanField(default=False)
    is_client = models.BooleanField(default=False)

    #set related_name to none to prevent reverse relation creation
    groups = models.ManyToManyField(
        'auth.Group',
        related_name=None,
        blank=True,
    )

    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name=None,
        blank=True,
    )
    def __str__(self):
        return self.username
    
class PasswordResetRequest(models.Model):
    user = models.ForeignKey('CustomUser', on_delete=models.CASCADE)
    email = models.EmailField()
    token = models.CharField(max_length=32, unique=True, default=get_random_string(32), editable=False)
    created_at = models.DateTimeField(auto_now_add=True)

    #Define tokeen expiration time (e.g., 1 hour)
    TOKEN_VALIDITY_PERIOD = timezone.timedelta(hours=1)

    def is_valid(self):
        return timezone.now() <= self.created_at + self.TOKEN_VALIDITY_PERIOD
    
    def send_reset_email(self):
        reset_Link = f"http://localhost:8000/reset_password/{self.token}/"
        send_mail(
            'Pasword Reset Request',
            f'Click the link to reset your password: {reset_Link}',
            settings.DEFAULT_FROM_EMAIL,
            [self.email],
            fail_silently=False,
        )