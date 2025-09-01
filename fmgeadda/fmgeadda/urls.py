"""
URL configuration for fmgeadda project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions

from auth_pro.views import RegisterView, APILogoutView, DeleteUserView
from django.views.generic import TemplateView

from .constants import INDEX_TITLE, SITE_HEADER, SITE_URL

# Django admin customization
admin.site.site_header = SITE_HEADER
admin.site.index_title = INDEX_TITLE
admin.site.site_url = SITE_URL

# Service details
SERVICE_NAME = "ignou-getadmissioninfo-service"
VERSION_1 = "v1"
BASE_URL_V1 = f"{SERVICE_NAME}/{VERSION_1}/"

# Swagger/OpenAPI schema view
schema_view = get_schema_view(
    openapi.Info(
        title="FMGEAdda API",
        default_version="v1",
        description="API documentation for the FMGEAdda backend.",
        terms_of_service="https://makunaiglobal.com/terms/",
        contact=openapi.Contact(email="aditya@makunaiglobal.ai"),
        license=openapi.License(name="Test License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

# URL patterns
urlpatterns = [
    # Admin panel
    path(f"{BASE_URL_V1}admin/", admin.site.urls),

    # Authentication
    path(f"{BASE_URL_V1}auth/register/", RegisterView.as_view(), name="auth-register"),

    # Swagger documentation
    path(
        "swagger<format>/",
        schema_view.without_ui(cache_timeout=0),
        name="schema-json",
    ),
    path(
        f"{BASE_URL_V1}swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path(
        f"{BASE_URL_V1}redoc/",
        schema_view.with_ui("redoc", cache_timeout=0),
        name="schema-redoc",
    ),
    path(f"{BASE_URL_V1}auth/logout/", APILogoutView.as_view(), name="logout-token"),
    path(f"{BASE_URL_V1}auth/delete/", DeleteUserView.as_view(), name="logout-token"),
    path(f"{BASE_URL_V1}", include("otp.urls")),
    path(f"{BASE_URL_V1}", include("user_properties.urls")),
    path(f"{BASE_URL_V1}", include('blogs.urls')),
    path(f"{BASE_URL_V1}", include('comments.urls')),
    path(f"{BASE_URL_V1}", include('authors.urls')),
    path(f"{BASE_URL_V1}", include('navbar.urls')),
    path(f"{BASE_URL_V1}", include('footer.urls')),
    path(f"{BASE_URL_V1}", include('ads.urls')),
    path(f"{BASE_URL_V1}", include('lead.urls')),
    path(f"{BASE_URL_V1}robots.txt", TemplateView.as_view(template_name="robots.txt", content_type="text/plain")),
    path(f"{BASE_URL_V1}category/", include('categories.urls')),
    path(f'{BASE_URL_V1}ckeditor/', include('ckeditor_uploader.urls')),
]
