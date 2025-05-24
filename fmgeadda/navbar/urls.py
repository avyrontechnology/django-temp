from django.urls import path
from .views import NavbarView, serve_navbar_image

urlpatterns = [
    path("navbar/", NavbarView.as_view(), name="navbar"),
    path("navbar/image/<str:image_name>/", serve_navbar_image, name="serve_navbar_image"),
]
