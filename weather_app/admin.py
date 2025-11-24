from django.contrib import admin
from .models import WeatherParameter, Region, WeatherData, DataFetchLog


@admin.register(WeatherParameter)
class WeatherParameterAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'unit', 'created_at']
    search_fields = ['code', 'name']
    list_filter = ['created_at']


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'created_at']
    search_fields = ['code', 'name']
    list_filter = ['created_at']


@admin.register(WeatherData)
class WeatherDataAdmin(admin.ModelAdmin):
    list_display = ['parameter', 'region', 'year', 'month', 'value', 'is_annual', 'created_at']
    list_filter = ['parameter', 'region', 'year', 'is_annual']
    search_fields = ['parameter__code', 'region__code', 'year']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'  # Changed from 'year' to 'created_at' (DateTimeField)


@admin.register(DataFetchLog)
class DataFetchLogAdmin(admin.ModelAdmin):
    list_display = ['parameter_code', 'region_code', 'status', 'records_created', 'fetched_at']
    list_filter = ['status', 'fetched_at']
    search_fields = ['parameter_code', 'region_code']
    readonly_fields = ['fetched_at']

