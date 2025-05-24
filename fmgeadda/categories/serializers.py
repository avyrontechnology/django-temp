# categories/serializer.py
from rest_framework import serializers
from .models import Category
from blogs.serializers import BlogListSerializer

class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'title', 'slug', 'description']
        ref_name = 'ListSerializerCategory'


class CategorySerializer(serializers.ModelSerializer):
    blogs = BlogListSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['id', 'title', 'slug', 'description', 'image', 'meta_title', 'meta_description', 'meta_keywords', 'blogs','og_title','og_description','og_url','auto']