# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Navbar
from .serializers import NavbarSerializer

# navbar/views.py
from django.http import Http404, HttpResponse
from django.views.decorators.http import require_GET

class NavbarView(APIView):
    def get(self, request):
        navbar = Navbar.objects.first()
        serializer = NavbarSerializer(navbar, context={"request": request})  # ✅ fixed
        return Response(serializer.data)



@require_GET
def serve_navbar_image(request, image_name):
    try:
        navbar = Navbar.objects.first()
        if not navbar:
            raise Http404("Navbar not found")

        if image_name == "logo" and navbar.logo_data:
            return HttpResponse(navbar.logo_data, content_type=navbar.logo_content_type)

        if image_name == "fav_icon" and navbar.fav_icon_data:
            return HttpResponse(navbar.fav_icon_data, content_type=navbar.fav_icon_content_type)

        raise Http404("Image not found")
    except Exception:
        raise Http404("Error retrieving image")
