from django.urls import path
from .views import BlogListCreateView, BlogRetrieveByUrlView,BlogSearchView,serve_blog_image_by_name

urlpatterns = [
    path('blogs/search/', BlogSearchView.as_view(), name='blog-search'),
    path('blogs/', BlogListCreateView.as_view(), name='blog-list-create'),
    path('blogs/<str:blog_url>/', BlogRetrieveByUrlView.as_view(), name='blog-detail'),
    path('blogs/image/<str:image_name>/', serve_blog_image_by_name, name='serve_blog_image_by_name'),
]
