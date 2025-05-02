from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Footer
from .serializers import FooterSerializer

class FooterView(APIView):
    def get(self, request):
        try:
            footer = Footer.objects.first()  # assuming only one footer instance
            if not footer:
                return Response({"detail": "Footer not found."}, status=status.HTTP_404_NOT_FOUND)
            serializer = FooterSerializer(footer)
            return Response(serializer.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
