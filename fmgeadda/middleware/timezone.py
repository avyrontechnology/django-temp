import pytz
from django.urls import reverse
from django.utils import timezone


class TimezoneMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Check if the request path starts with the admin URL prefix
        if request.path.startswith(reverse("admin:index")):
            # Activate the 'Asia/Kolkata' timezone for admin URLs
            timezone.activate(pytz.timezone("Asia/Kolkata"))

        else:
            # Ensure the default timezone is set for non-admin URLs
            timezone.deactivate()

        response = self.get_response(request)
        return response
