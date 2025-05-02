from django.urls.conf import include, path
from rest_framework.routers import DefaultRouter

from user_properties import views

router = DefaultRouter()

router.register(
    "user-properties", views.UserpropertiesViewSet, basename="user-properties"
)

urlpatterns = [path("", include(router.urls))]
