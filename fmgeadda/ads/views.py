# ads/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Ads
from .serializers import AdsSerializer

class AdsListAPIView(APIView):
    def get(self, request):
        ads = Ads.objects.all()
        serializer = AdsSerializer(ads, many=True)
        return Response(serializer.data)
