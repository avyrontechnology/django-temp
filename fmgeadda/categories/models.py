from django.db import models
from utils.storage_backend import DigitalOceanStorage

class Category(models.Model):
    title = models.CharField(max_length=100)
    slug = models.CharField(max_length=100, unique=True)
    image = models.ImageField(upload_to='images/', storage=DigitalOceanStorage,blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    meta_title = models.CharField(max_length=400)
    meta_description = models.TextField()
    meta_keywords = models.TextField()
    og_title = models.CharField(max_length=300, blank=True, null=True)
    og_description = models.TextField(blank=True, null=True)
    og_url = models.URLField(max_length=500, blank=True, null=True)
    auto = models.BooleanField(default=True, help_text="Auto-generate Open Graph data")

    def __str__(self):
        return self.title
