from django.contrib import admin
from django.utils.html import format_html
from .models import Blog
from comments.models import Comment  # 👈 import Comment

class CommentInline(admin.StackedInline):  # or admin.StackedInline
    model = Comment
    extra = 0
    fields = ('name', 'email', 'comment', 'created_at', 'is_approved')
    readonly_fields = ('created_at',)

@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('id', 'blog_url','title', 'status','created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'description')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    readonly_fields = ('blog_img_preview', 'banner_img_preview')

    inlines = [CommentInline]  # 👈 ADD THIS LINE

    def blog_img_preview(self, obj):
        if obj.blog_img:
            return format_html('<img src="{}" style="width: 100px; height: auto;" />', obj.blog_img.url)
        return "-"
    blog_img_preview.short_description = 'Blog Image'

    def banner_img_preview(self, obj):
        if obj.banner_img:
            return format_html('<img src="{}" style="width: 100px; height: auto;" />', obj.banner_img.url)
        return "-"
    banner_img_preview.short_description = 'Banner Image'
