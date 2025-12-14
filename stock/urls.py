from django.contrib import admin
from django.urls import path, include

from . import views
urlpatterns = [
    path('stock/', views.stock_dashboard, name='stock_dashboard'),
    path('add_client/', views.add_client, name='add_client'),
    path('view_client',views.view_client, name='view_client'),
    path('display_client/<int:id>', views.display_client, name='display_client'),
    path('delete_client/<int:id>', views.delete_client, name='delete_client'),
    path('update_client/<int:id>', views.update_client, name='update_client'),

]
