# ads/urls.py

from django.urls import path
from .views import AdsListAPIView

urlpatterns = [
    path('api/ads/', AdsListAPIView.as_view(), name='ads-list'),
]
