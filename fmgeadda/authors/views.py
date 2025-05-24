from django.http import HttpResponse, Http404
from django.views.decorators.http import require_GET
from rest_framework import generics
from .models import Author
from .serializers import AuthorSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class AuthorListCreateView(generics.ListCreateAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class AuthorRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


@require_GET
def serve_author_image_by_name(request, image_name):
    
    author = Author.objects.filter(image_alt_text=image_name).first()
    if author and author.image_data:
        return HttpResponse(author.image_data, content_type=author.image_content_type)

    raise Http404(f"Image '{image_name}' not found")