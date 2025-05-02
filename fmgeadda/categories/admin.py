# categories/admin.py
from django.contrib import admin
from .models import Category
from blogs.models import Blog

class BlogInline(admin.TabularInline):  # or use admin.StackedInline for a different layout
    model = Blog
    fields = ['title', 'blog_url', 'created_at']
    readonly_fields = ['title', 'blog_url', 'created_at']
    extra = 0 
    
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug']
    prepopulated_fields = {'slug': ('title',)}
