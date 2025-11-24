from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    WeatherParameterViewSet, RegionViewSet, WeatherDataViewSet,
    DataFetchViewSet, DataFetchLogViewSet
)

router = DefaultRouter()
router.register(r'parameters', WeatherParameterViewSet, basename='parameter')
router.register(r'regions', RegionViewSet, basename='region')
router.register(r'weather', WeatherDataViewSet, basename='weather')
router.register(r'fetch', DataFetchViewSet, basename='fetch')
router.register(r'fetch-logs', DataFetchLogViewSet, basename='fetch-log')

urlpatterns = [
    path('', include(router.urls)),
]

