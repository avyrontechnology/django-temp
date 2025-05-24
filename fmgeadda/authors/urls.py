from django.urls import path
from authors.views import (
    AuthorListCreateView,
    AuthorRetrieveUpdateDestroyView,
    serve_author_image_by_name
)
from django.http import HttpResponse


urlpatterns = [
    path('authors/', AuthorListCreateView.as_view(), name='author-list-create'),
    path('authors/<int:pk>/', AuthorRetrieveUpdateDestroyView.as_view(), name='author-detail'),
    path('authors/image/<str:image_name>/', serve_author_image_by_name, name='serve_author_image_by_name'),
]
