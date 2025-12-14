from django.contrib import admin
from django.urls import path, include

from . import views
urlpatterns = [
    path('', views.index_page, name='index'),
    
    path('invent_dashboard', views.invent_dashboard, name='invent_dashboard'),
]
