from django.urls import path
from .views import NavbarView

urlpatterns = [
    path("navbar/", NavbarView.as_view(), name="navbar"),
]
