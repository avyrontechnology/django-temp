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
    print("📸 HIT image view!", request.method, image_name)
    
    authors = Author.objects.all()
    print("Authors in DB:", [(a.image_alt_text, a.name) for a in authors])

    author = Author.objects.filter(image_alt_text=image_name).first()
    if author and author.image_data:
        print("✅ Author found:", author.name)
        return HttpResponse(author.image_data, content_type=author.image_content_type)

    print("❌ Author NOT found or missing image_data")
    raise Http404(f"Image '{image_name}' not found")