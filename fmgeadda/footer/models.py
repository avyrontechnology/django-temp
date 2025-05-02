# models.py

from django.db import models

class Footer(models.Model):
    about_title = models.CharField(max_length=100, default="FMGE Adda")
    about_description = models.TextField(help_text="Short description under the brand name")

    quick_links_title = models.CharField(max_length=100, default="Quick Links")
    quick_links = models.JSONField(help_text="List of {'label': 'About', 'url': '/about'}")

    contact_title = models.CharField(max_length=100, default="Contact Us")
    contact_address = models.CharField(max_length=255)
    contact_phone = models.CharField(max_length=20)
    contact_email = models.EmailField()

    copyright_text = models.CharField(
        max_length=255, 
        default="© 2025 FMGE Adda. All rights reserved."
    )
    
    background_color = models.CharField(max_length=20, default="#ffffff")
    text_color = models.CharField(max_length=20, default="#000000")

    def __str__(self):
        return "Footer Content"
