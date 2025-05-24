# views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Navbar
from .serializers import NavbarSerializer

class NavbarView(APIView):
    def get(self, request):
        navbar = Navbar.objects.first()  # or filter by ID
        serializer = NavbarSerializer(navbar)
        return Response(serializer.data)
