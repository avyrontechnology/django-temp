from rest_framework import generics
from .models import Blog
from .serializers import BlogListSerializer, BlogSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from django.db.models import Q
from rest_framework.views import APIView
from blogs.contants import STATUS_PUBLISHED

class BlogListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Blog.objects.filter(status=STATUS_PUBLISHED)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return BlogListSerializer
        return BlogSerializer

    def perform_create(self, serializer):
        serializer.save()

class BlogRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Blog.objects.filter(status=STATUS_PUBLISHED)

    serializer_class = BlogSerializer

class BlogRetrieveByUrlView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'blog_url'

    def get_queryset(self):
        return Blog.objects.filter(status=STATUS_PUBLISHED)

    serializer_class = BlogSerializer

class BlogSearchView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, *args, **kwargs):
        search_term = request.query_params.get('search', '')
        if search_term:
            blogs = Blog.objects.filter(
                Q(status=STATUS_PUBLISHED) &
                (Q(title__icontains=search_term) | Q(meta_description__icontains=search_term))
            )
        else:
            blogs = Blog.objects.none()

        serializer = BlogListSerializer(blogs, many=True)
        return Response(serializer.data)
