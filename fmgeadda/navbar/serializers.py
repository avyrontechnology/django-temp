# serializers.py
from rest_framework import serializers
from .models import Navbar, NavItem
from django.urls import reverse

class NavItemSerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()

    class Meta:
        model = NavItem
        fields = ("id", "title", "url", "order", "children")

    def get_children(self, obj):
        return NavItemSerializer(obj.children.order_by("order"), many=True).data



class NavbarSerializer(serializers.ModelSerializer):
    nav_items = serializers.SerializerMethodField()
    logo_url = serializers.SerializerMethodField()
    fav_icon_url = serializers.SerializerMethodField()

    class Meta:
        model = Navbar
        fields = (
            "id", "name", "logo_url", "fav_icon_url", "nav_bg_color", "nav_text_color", "heading_text_color",
            "table_bg_color", "table_text_color", "nav_items", "site_meta_title", "site_meta_description",
            "site_meta_keywords", "og_title", "og_description", "og_url", "auto", "script", "robots_txt"
        )

    def get_nav_items(self, obj):
        top_items = obj.nav_items.filter(parent__isnull=True).order_by("order")
        return NavItemSerializer(top_items, many=True).data

    def get_logo_url(self, obj):
        request = self.context.get("request")
        if obj.logo_data and obj.logo_content_type:
            return request.build_absolute_uri(reverse("serve_navbar_image", args=["logo"]))
        return None

    def get_fav_icon_url(self, obj):
        request = self.context.get("request")
        if obj.fav_icon_data and obj.fav_icon_content_type:
            return request.build_absolute_uri(reverse("serve_navbar_image", args=["fav_icon"]))
        return None

    