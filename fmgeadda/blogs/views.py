from rest_framework import generics
from .models import Blog
from .serializers import BlogListSerializer, BlogSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.response import Response
from django.db.models import Q
from rest_framework.views import APIView
from blogs.contants import STATUS_PUBLISHED
from django.http import Http404, HttpResponse

class BlogListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return Blog.objects.filter(status=STATUS_PUBLISHED)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return BlogListSerializer
        return BlogSerializer

    def perform_create(self, serializer):
        blog_img = self.request.FILES.get('blog_img')
        banner_img = self.request.FILES.get('banner_img')

        instance = serializer.save()
        if blog_img:
            instance.blog_img_data = blog_img.read()
            instance.blog_img_content_type = blog_img.content_type
        if banner_img:
            instance.banner_img_data = banner_img.read()
            instance.banner_img_content_type = banner_img.content_type
        instance.save()

class BlogRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Blog.objects.filter(status=STATUS_PUBLISHED)
    serializer_class = BlogSerializer

class BlogRetrieveByUrlView(generics.RetrieveAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    lookup_field = 'blog_url'
    queryset = Blog.objects.filter(status=STATUS_PUBLISHED)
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

        serializer = BlogListSerializer(blogs, many=True, context={'request': request})
        return Response(serializer.data)

# serve image endpoint
from django.views.decorators.http import require_GET
from django.utils.decorators import method_decorator
from django.views import View

@require_GET
def serve_blog_image_by_name(request, image_name):
    try:
        blog = Blog.objects.filter(blog_img_alt_text=image_name).first()
        if blog and blog.blog_img_data:
            return HttpResponse(blog.blog_img_data, content_type=blog.blog_img_content_type)

        blog = Blog.objects.filter(banner_img_alt_text=image_name).first()
        if blog and blog.banner_img_data:
            return HttpResponse(blog.banner_img_data, content_type=blog.banner_img_content_type)

        raise Http404("No image found")
    except Exception:
        raise Http404("Image fetch failed")