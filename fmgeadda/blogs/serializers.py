from rest_framework import serializers
from .models import Blog
from authors.serializers import AuthorSerializer
from authors.models import Author
from comments.serializers import CommentSerializer
from categories.list_serializer import CategoryListSerializer
from django.urls import reverse


class BlogListSerializer(serializers.ModelSerializer):
    blog_img_url = serializers.SerializerMethodField()

    class Meta:
        model = Blog
        fields = [
            'id', 'blog_url', 'blog_img_url', 'blog_img_alt_text', 'title',
            'status', 'is_popular', 'created_at', 'updated_at'
        ]

    def get_blog_img_url(self, obj):
        request = self.context.get('request')
        if obj.blog_img_data and obj.blog_img_content_type:
            return request.build_absolute_uri(reverse('serve_blog_image_by_name', args=[obj.blog_img_alt_text]))
        return None


class BlogSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    author_id = serializers.PrimaryKeyRelatedField(
        source='author',
        queryset=Author.objects.all(),
        write_only=True,
        required=False,
    )
    comments = CommentSerializer(many=True, read_only=True)
    category = CategoryListSerializer(read_only=True)

    blog_img_url = serializers.SerializerMethodField()
    banner_img_url = serializers.SerializerMethodField()

    class Meta:
        model = Blog
        fields = [
            'id', 'blog_url', 'meta_title', 'meta_description', 'meta_keywords', 'meta_canonical',
            'title', 'banner_img_url', 'banner_img_alt_text', 'blog_img_url', 'blog_img_alt_text',
            'content', 'tags', 'created_at', 'updated_at', 'author', 'author_id',
            'category', 'comments', 'og_title', 'og_description', 'og_url', 'auto', 'status'
        ]

    def get_blog_img_url(self, obj):
        request = self.context.get('request')
        if obj.blog_img_data and obj.blog_img_content_type:
            return request.build_absolute_uri(reverse('serve_blog_image_by_name', args=[obj.blog_img_alt_text]))
        return None

    def get_banner_img_url(self, obj):
        request = self.context.get('request')
        if obj.banner_img_data and obj.banner_img_content_type:
            return request.build_absolute_uri(reverse('serve_blog_image_by_name', args=[obj.banner_img_alt_text]))
        return None