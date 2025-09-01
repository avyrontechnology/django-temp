# lead/urls.py
from django.urls import path
from .views import LeadAPIView, LeadDetailAPIView

urlpatterns = [
    path("lead/", LeadAPIView.as_view(), name="lead-list-create"),
    path("lead/<int:pk>/", LeadDetailAPIView.as_view(), name="lead-detail"),
]
