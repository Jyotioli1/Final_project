from django.contrib import admin
from django.urls import path, include

from . import views
urlpatterns = [
    path('', views.medicine_dashboard, name='medicine_dashboard'),
    path('add_medicine/', views.add_medicine, name='add_medicine'),
    path('view_medicine', views.view_medicine, name='view_medicine'),
    path('display_medicine/<int:id>',views.display_medicine, name='display_medicine'),
    path('delete_medicine/<int:id>', views.delete_medicine, name='delete_medicine'),
    path('update_medicine/<int:id>', views.update_medicine, name='update_medicine'),
    
]