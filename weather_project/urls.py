"""
URL configuration for weather_project project.
"""
from django.contrib import admin
from django.urls import path, include
from weather_app.views import dashboard_view, fetch_data_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('weather_app.urls')),
    path('fetch-data/', fetch_data_view, name='fetch_data'),
    path('', dashboard_view, name='home'),
]

