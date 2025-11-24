from rest_framework import serializers
from .models import WeatherParameter, Region, WeatherData, DataFetchLog


class WeatherParameterSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeatherParameter
        fields = ['id', 'code', 'name', 'description', 'unit', 'created_at', 'updated_at']


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'code', 'name', 'created_at', 'updated_at']


class WeatherDataSerializer(serializers.ModelSerializer):
    parameter = WeatherParameterSerializer(read_only=True)
    parameter_id = serializers.PrimaryKeyRelatedField(
        queryset=WeatherParameter.objects.all(),
        source='parameter',
        write_only=True,
        required=False
    )
    region = RegionSerializer(read_only=True)
    region_id = serializers.PrimaryKeyRelatedField(
        queryset=Region.objects.all(),
        source='region',
        write_only=True,
        required=False
    )

    class Meta:
        model = WeatherData
        fields = [
            'id', 'parameter', 'parameter_id', 'region', 'region_id',
            'year', 'month', 'value', 'is_annual', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']


class WeatherDataSummarySerializer(serializers.Serializer):
    """Serializer for aggregated weather data summaries"""
    year = serializers.IntegerField()
    month = serializers.IntegerField(allow_null=True)
    value = serializers.FloatField(allow_null=True)
    parameter_code = serializers.CharField()
    region_code = serializers.CharField()


class DataFetchLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = DataFetchLog
        fields = ['id', 'parameter_code', 'region_code', 'status', 'records_created', 'error_message', 'fetched_at']
        read_only_fields = ['fetched_at']


