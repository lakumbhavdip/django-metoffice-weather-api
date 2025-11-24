# Generated manually for initial migration

from django.db import migrations, models
import django.db.models.deletion
import django.core.validators


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='WeatherParameter',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('code', models.CharField(help_text='Parameter code (e.g., Tmax, Tmin, Rainfall)', max_length=50, unique=True)),
                ('name', models.CharField(help_text='Full name of the parameter', max_length=200)),
                ('description', models.TextField(blank=True)),
                ('unit', models.CharField(help_text='Unit of measurement (e.g., °C, mm)', max_length=20)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['code'],
            },
        ),
        migrations.CreateModel(
            name='Region',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('code', models.CharField(help_text='Region code (e.g., UK, England, Scotland)', max_length=50, unique=True)),
                ('name', models.CharField(help_text='Full name of the region', max_length=200)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'ordering': ['code'],
            },
        ),
        migrations.CreateModel(
            name='DataFetchLog',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('parameter_code', models.CharField(max_length=50)),
                ('region_code', models.CharField(max_length=50)),
                ('status', models.CharField(choices=[('success', 'Success'), ('failed', 'Failed'), ('partial', 'Partial')], max_length=20)),
                ('records_created', models.IntegerField(default=0)),
                ('error_message', models.TextField(blank=True)),
                ('fetched_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['-fetched_at'],
            },
        ),
        migrations.CreateModel(
            name='WeatherData',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('year', models.IntegerField(validators=[django.core.validators.MinValueValidator(1800), django.core.validators.MaxValueValidator(2100)])),
                ('month', models.IntegerField(blank=True, help_text='True if this is annual data (no month)', null=True, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(12)])),
                ('value', models.FloatField(blank=True, help_text='Weather value (temperature, rainfall, etc.)', null=True)),
                ('is_annual', models.BooleanField(default=False, help_text='True if this is annual data (no month)')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('parameter', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='weather_data', to='weather_app.weatherparameter')),
                ('region', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='weather_data', to='weather_app.region')),
            ],
            options={
                'ordering': ['-year', 'month'],
            },
        ),
        migrations.AddIndex(
            model_name='weatherdata',
            index=models.Index(fields=['parameter', 'region', 'year'], name='weather_app_parameter_idx'),
        ),
        migrations.AddIndex(
            model_name='weatherdata',
            index=models.Index(fields=['year', 'month'], name='weather_app_year_month_idx'),
        ),
        migrations.AlterUniqueTogether(
            name='weatherdata',
            unique_together={('parameter', 'region', 'year', 'month')},
        ),
    ]

