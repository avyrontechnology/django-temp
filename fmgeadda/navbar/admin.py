from django.contrib import admin
from django.utils.html import format_html
import base64
from .models import Navbar, NavItem
from .forms import NavbarAdminForm


class NavItemInline(admin.TabularInline):
    model = NavItem
    fields = ("title", "url", "parent", "order")
    extra = 1


@admin.register(Navbar)
class NavbarAdmin(admin.ModelAdmin):
    form = NavbarAdminForm
    list_display = ("name", "nav_bg_color", "nav_text_color", "logo_preview", "fav_icon_preview")
    inlines = [NavItemInline]
    readonly_fields = ('logo_preview', 'fav_icon_preview')

    def logo_preview(self, obj):
        if obj.logo_data and obj.logo_content_type:
            b64 = base64.b64encode(obj.logo_data).decode('ascii')
            return format_html('<img src="data:{};base64,{}" style="height:40px;" />', obj.logo_content_type, b64)
        return "-"

    def fav_icon_preview(self, obj):
        if obj.fav_icon_data and obj.fav_icon_content_type:
            b64 = base64.b64encode(obj.fav_icon_data).decode('ascii')
            return format_html('<img src="data:{};base64,{}" style="height:20px;" />', obj.fav_icon_content_type, b64)
        return "-"

    logo_preview.short_description = 'Logo'
    fav_icon_preview.short_description = 'Favicon'

@admin.register(NavItem)
class NavItemAdmin(admin.ModelAdmin):
    list_display = ("title", "navbar", "parent", "order")
    list_filter = ("navbar", "parent")
    search_fields = ("title",)
    ordering = ("navbar", "parent__id", "order")