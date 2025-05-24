# admin.py
from django.contrib import admin
from .models import Navbar, NavItem

class NavItemInline(admin.TabularInline):
    model = NavItem
    fields = ("title", "url", "parent", "order")
    extra = 1

@admin.register(Navbar)
class NavbarAdmin(admin.ModelAdmin):
    list_display = ("name", "nav_bg_color", "nav_text_color")
    inlines = [NavItemInline]


@admin.register(NavItem)
class NavItemAdmin(admin.ModelAdmin):
    list_display = ("title", "navbar", "parent", "order")
    list_filter = ("navbar", "parent")
    search_fields = ("title",)
    ordering = ("navbar", "parent__id", "order")
