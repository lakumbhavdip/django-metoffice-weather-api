from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db.models import Q, Avg, Max, Min, Count
from django.utils import timezone
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
import json
from .models import WeatherParameter, Region, WeatherData, DataFetchLog
from .serializers import (
    WeatherParameterSerializer, RegionSerializer, WeatherDataSerializer,
    WeatherDataSummarySerializer, DataFetchLogSerializer
)
from .parsers import MetOfficeParser


class WeatherParameterViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for weather parameters"""
    queryset = WeatherParameter.objects.all()
    serializer_class = WeatherParameterSerializer
    permission_classes = [AllowAny]


class RegionViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for regions"""
    queryset = Region.objects.all()
    serializer_class = RegionSerializer
    permission_classes = [AllowAny]


class WeatherDataViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for weather data with filtering and aggregation"""
    queryset = WeatherData.objects.select_related('parameter', 'region').all()
    serializer_class = WeatherDataSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by parameter code
        parameter_code = self.request.query_params.get('parameter', None)
        if parameter_code:
            queryset = queryset.filter(parameter__code=parameter_code)
        
        # Filter by region code
        region_code = self.request.query_params.get('region', None)
        if region_code:
            queryset = queryset.filter(region__code=region_code)
        
        # Filter by year
        year = self.request.query_params.get('year', None)
        if year:
            queryset = queryset.filter(year=year)
        
        # Filter by year range
        year_from = self.request.query_params.get('year_from', None)
        year_to = self.request.query_params.get('year_to', None)
        if year_from:
            queryset = queryset.filter(year__gte=year_from)
        if year_to:
            queryset = queryset.filter(year__lte=year_to)
        
        # Filter by month
        month = self.request.query_params.get('month', None)
        if month:
            queryset = queryset.filter(month=month)
        
        # Filter annual data only
        annual_only = self.request.query_params.get('annual_only', None)
        if annual_only and annual_only.lower() == 'true':
            queryset = queryset.filter(is_annual=True)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get statistics for weather data"""
        queryset = self.get_queryset()
        
        # Get aggregation parameters
        parameter_code = request.query_params.get('parameter', None)
        region_code = request.query_params.get('region', None)
        year_from = request.query_params.get('year_from', None)
        year_to = request.query_params.get('year_to', None)
        
        # Aggregate statistics
        stats = queryset.filter(value__isnull=False).aggregate(
            avg_value=Avg('value'),
            max_value=Max('value'),
            min_value=Min('value'),
            count=Count('id')
        )
        
        # Year-wise statistics
        year_stats = queryset.filter(value__isnull=False).values('year').annotate(
            avg_value=Avg('value'),
            max_value=Max('value'),
            min_value=Min('value'),
            count=Count('id')
        ).order_by('year')
        
        return Response({
            'overall': stats,
            'by_year': list(year_stats),
            'filters': {
                'parameter': parameter_code,
                'region': region_code,
                'year_from': year_from,
                'year_to': year_to,
            }
        })
    
    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Get summary of weather data grouped by year and month"""
        queryset = self.get_queryset()
        
        summary = queryset.filter(value__isnull=False).values(
            'year', 'month', 'parameter__code', 'region__code'
        ).annotate(
            avg_value=Avg('value')
        ).order_by('year', 'month')
        
        serializer = WeatherDataSummarySerializer(summary, many=True)
        return Response(serializer.data)


class DataFetchViewSet(viewsets.ViewSet):
    """ViewSet for fetching and importing weather data from MetOffice"""
    permission_classes = [AllowAny]
    
    @action(detail=False, methods=['post'])
    def fetch_data(self, request):
        """
        Fetch weather data from MetOffice and save to database
        
        Expected payload:
        {
            "parameter_code": "Tmax",
            "region_code": "UK",
            "date_type": "date"  // optional, defaults to "date"
        }
        """
        parameter_code = request.data.get('parameter_code')
        region_code = request.data.get('region_code', 'UK')
        date_type = request.data.get('date_type', 'date')
        
        if not parameter_code:
            return Response(
                {'error': 'parameter_code is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        parser = MetOfficeParser()
        result = parser.fetch_and_save(parameter_code, region_code, date_type)
        
        if result['success']:
            return Response({
                'message': 'Data fetched and saved successfully',
                'records_created': result['records_created'],
                'records_updated': result['records_updated'],
                'errors': result['errors'],
            }, status=status.HTTP_201_CREATED)
        else:
            return Response(
                {'error': result.get('error', 'Failed to fetch data')},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    @action(detail=False, methods=['get'])
    def fetch_logs(self, request):
        """Get fetch operation logs"""
        logs = DataFetchLog.objects.all().order_by('-fetched_at')[:50]
        serializer = DataFetchLogSerializer(logs, many=True)
        return Response(serializer.data)


class DataFetchLogViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for data fetch logs"""
    queryset = DataFetchLog.objects.all().order_by('-fetched_at')
    serializer_class = DataFetchLogSerializer
    permission_classes = [AllowAny]


# Django Template Views (for frontend dashboard)
def dashboard_view(request):
    """
    Django view to render the dashboard template with server-side data.
    This is the proper Django way - using templates with data passed from views.
    """
    # Get all parameters and regions for dropdowns
    parameters = WeatherParameter.objects.all().order_by('code')
    regions = Region.objects.all().order_by('code')
    
    # Get filter parameters from request
    parameter_code = request.GET.get('parameter', 'Tmax')
    region_code = request.GET.get('region', 'UK')
    year_from = request.GET.get('year_from', None)
    year_to = request.GET.get('year_to', None)
    month = request.GET.get('month', None)
    
    # Build queryset with filters
    queryset = WeatherData.objects.select_related('parameter', 'region').filter(
        parameter__code=parameter_code,
        region__code=region_code
    )
    
    if year_from:
        queryset = queryset.filter(year__gte=int(year_from))
    if year_to:
        queryset = queryset.filter(year__lte=int(year_to))
    if month:
        queryset = queryset.filter(month=int(month))
    
    # Get statistics
    stats = queryset.filter(value__isnull=False).aggregate(
        avg_value=Avg('value'),
        max_value=Max('value'),
        min_value=Min('value'),
        count=Count('id')
    )
    
    # Prepare data for charts (yearly data)
    yearly_data = queryset.filter(
        value__isnull=False,
        is_annual=True
    ).order_by('year').values('year', 'value')
    
    # Prepare monthly data (last 5 years)
    recent_years = queryset.filter(
        value__isnull=False,
        month__isnull=False
    ).order_by('-year').values_list('year', flat=True).distinct()[:5]
    
    monthly_data = {}
    for year in recent_years:
        monthly_data[year] = {}
        for month_num in range(1, 13):
            month_data = queryset.filter(
                year=year,
                month=month_num,
                value__isnull=False
            ).first()
            monthly_data[year][month_num] = month_data.value if month_data else None
    
    # Get sample data for table (first 50 records)
    sample_data = queryset.filter(value__isnull=False).order_by('-year', 'month')[:50]
    
    # Convert to list for template
    weather_data_list = [
        {
            'year': item.year,
            'month': item.month if item.month else 'Annual',
            'parameter': item.parameter.code,
            'region': item.region.code,
            'value': float(item.value) if item.value else None,
        }
        for item in sample_data
    ]
    
    # Serialize data for JavaScript (JSON in template)
    yearly_data_json = json.dumps([
        {'year': item['year'], 'value': float(item['value']) if item['value'] else None}
        for item in yearly_data
    ])
    
    monthly_data_json = json.dumps(monthly_data)
    recent_years_json = json.dumps(list(recent_years))
    
    context = {
        'parameters': parameters,
        'regions': regions,
        'current_parameter': parameter_code,
        'current_region': region_code,
        'year_from': year_from,
        'year_to': year_to,
        'month': month,
        'stats': stats,
        'yearly_data': yearly_data_json,
        'monthly_data': monthly_data_json,
        'weather_data': weather_data_list,
        'recent_years': recent_years_json,
    }
    
    return render(request, 'index.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def fetch_data_view(request):
    """
    Django view to handle data fetching via POST request.
    Returns JSON response for AJAX calls.
    """
    try:
        data = json.loads(request.body)
        parameter_code = data.get('parameter_code')
        region_code = data.get('region_code', 'UK')
        date_type = data.get('date_type', 'date')
        
        if not parameter_code:
            return JsonResponse({'error': 'parameter_code is required'}, status=400)
        
        parser = MetOfficeParser()
        result = parser.fetch_and_save(parameter_code, region_code, date_type)
        
        if result['success']:
            return JsonResponse({
                'success': True,
                'message': 'Data fetched and saved successfully',
                'records_created': result['records_created'],
                'records_updated': result['records_updated'],
                'errors': result['errors'],
            })
        else:
            return JsonResponse({
                'success': False,
                'error': result.get('error', 'Failed to fetch data')
            }, status=400)
            
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


