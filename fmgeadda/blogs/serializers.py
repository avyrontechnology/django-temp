from rest_framework import serializers
from .models import Blog
from authors.serializers import AuthorSerializer
from authors.models import Author
from comments.serializers import CommentSerializer
from categories.list_serializer import CategoryListSerializer

class BlogListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = ['id', 'blog_url', 'blog_img', 'blog_img_alt_text', 'title','status' ,'is_popular', 'created_at', 'updated_at']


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

    class Meta:
        model = Blog
        fields = [
            'id',
            'blog_url',
            'meta_title',
            'meta_description',
            'meta_keywords',
            'meta_canonical',
            'title',
            'banner_img',
            'banner_img_alt_text',
            'content',
            'tags',
            'created_at',
            'updated_at',
            'author',
            'author_id',
            'category',
            'comments',
            'og_title',
            'og_description',
            'og_url',
            'auto',
            'status'
        ]