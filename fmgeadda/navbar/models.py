# models.py
from django.db import models
from utils.storage_backend import DigitalOceanStorage
class Navbar(models.Model):
    name = models.CharField(max_length=100)
    logo_data = models.BinaryField(editable=False, null=True, blank=True)
    logo_content_type = models.CharField(max_length=100, null=True, blank=True)

    fav_icon_data = models.BinaryField(editable=False, null=True, blank=True)
    fav_icon_content_type = models.CharField(max_length=100, null=True, blank=True)
    nav_bg_color = models.CharField(max_length=20, default="#ffffff")
    nav_text_color = models.CharField(max_length=20, default="#000000")
    heading_text_color = models.CharField(max_length=20, default="#000000", null=True, blank=True)
    table_bg_color = models.CharField(max_length=20, default="#ffffff",null=True, blank=True)
    table_text_color = models.CharField(max_length=20, default="#000000",null=True, blank=True)
    site_meta_title = models.CharField(max_length=400, default="FMGE Adda")
    site_meta_description = models.TextField(default="FMGE Adda")
    site_meta_keywords = models.TextField(default="FMGE Adda")
    og_title = models.CharField(max_length=300, blank=True, null=True)
    og_description = models.TextField(blank=True, null=True)
    og_url = models.URLField(max_length=500, blank=True, null=True)
    auto = models.BooleanField(default=True, help_text="Auto-generate Open Graph data")
    script = models.TextField(blank=True, null=True, help_text="Inject script in head")
    robots_txt = models.TextField(blank=True, help_text="Enter custom robots.txt content")

    def __str__(self):
        return self.name


class NavItem(models.Model):
    navbar = models.ForeignKey(Navbar, related_name="nav_items", on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    url = models.CharField(max_length=200, blank=True)
    parent = models.ForeignKey("self", null=True, blank=True, related_name="children", on_delete=models.CASCADE)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.title}"
