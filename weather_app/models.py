from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class WeatherParameter(models.Model):
    """Model to store different weather parameters (Tmax, Tmin, Rainfall, etc.)"""
    code = models.CharField(max_length=50, unique=True, help_text="Parameter code (e.g., Tmax, Tmin, Rainfall)")
    name = models.CharField(max_length=200, help_text="Full name of the parameter")
    description = models.TextField(blank=True)
    unit = models.CharField(max_length=20, help_text="Unit of measurement (e.g., °C, mm)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['code']

    def __str__(self):
        return f"{self.name} ({self.code})"


class Region(models.Model):
    """Model to store different regions (UK, England, Scotland, etc.)"""
    code = models.CharField(max_length=50, unique=True, help_text="Region code (e.g., UK, England, Scotland)")
    name = models.CharField(max_length=200, help_text="Full name of the region")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['code']

    def __str__(self):
        return self.name


class WeatherData(models.Model):
    """Model to store parsed weather data from MetOffice"""
    parameter = models.ForeignKey(WeatherParameter, on_delete=models.CASCADE, related_name='weather_data')
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='weather_data')
    year = models.IntegerField(validators=[MinValueValidator(1800), MaxValueValidator(2100)])
    month = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(12)], null=True, blank=True)
    value = models.FloatField(null=True, blank=True, help_text="Weather value (temperature, rainfall, etc.)")
    is_annual = models.BooleanField(default=False, help_text="True if this is annual data (no month)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-year', 'month']
        unique_together = ['parameter', 'region', 'year', 'month']
        indexes = [
            models.Index(fields=['parameter', 'region', 'year']),
            models.Index(fields=['year', 'month']),
        ]

    def __str__(self):
        if self.month:
            return f"{self.parameter.code} - {self.region.code} - {self.year}-{self.month:02d}: {self.value}"
        return f"{self.parameter.code} - {self.region.code} - {self.year}: {self.value}"


class DataFetchLog(models.Model):
    """Model to log data fetching operations"""
    parameter_code = models.CharField(max_length=50)
    region_code = models.CharField(max_length=50)
    status = models.CharField(max_length=20, choices=[
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('partial', 'Partial'),
    ])
    records_created = models.IntegerField(default=0)
    error_message = models.TextField(blank=True)
    fetched_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fetched_at']

    def __str__(self):
        return f"{self.parameter_code} - {self.region_code} - {self.status} - {self.fetched_at}"


