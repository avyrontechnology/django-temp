# admin.py

from django.contrib import admin
from .models import Footer

@admin.register(Footer)
class FooterAdmin(admin.ModelAdmin):
    list_display = ['about_title', 'quick_links_title', 'category_title']
