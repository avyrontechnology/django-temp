from django.contrib import admin
from django.utils.html import format_html
import base64
from .models import Blog
from .forms import BlogAdminForm
from comments.models import Comment

class CommentInline(admin.StackedInline):
    model = Comment
    extra = 0
    fields = ('name', 'email', 'comment', 'created_at', 'is_approved')
    readonly_fields = ('created_at',)

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    form = BlogAdminForm
    list_display = ('id', 'blog_url', 'title', 'status', 'created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'meta_description')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    readonly_fields = ('blog_img_preview', 'banner_img_preview')
    inlines = [CommentInline]

    def blog_img_preview(self, obj):
        if obj.blog_img_data and obj.blog_img_content_type:
            b64 = base64.b64encode(obj.blog_img_data).decode('ascii')
            return format_html(
                '<img src="data:{};base64,{}" style="width: 100px; height: auto;" />',
                obj.blog_img_content_type, b64
            )
        return "-"

    def banner_img_preview(self, obj):
        if obj.banner_img_data and obj.banner_img_content_type:
            b64 = base64.b64encode(obj.banner_img_data).decode('ascii')
            return format_html(
                '<img src="data:{};base64,{}" style="width: 100px; height: auto;" />',
                obj.banner_img_content_type, b64
            )
        return "-"

    blog_img_preview.short_description = 'Blog Image'
    banner_img_preview.short_description = 'Banner Image'