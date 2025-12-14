from django.contrib import admin
from django.http import HttpResponse
from django.urls import path

from . views import *
urlpatterns = [
    path('signup/', signup_views, name='signup'),
    path('login/', login_view, name='login'),
    path('forget_password/', forget_password_view, name='forget_password'),
    path('reset_password/', reset_password_views, name='reset_password'),
    path('logout/', logout_view, name='logout')
    
]