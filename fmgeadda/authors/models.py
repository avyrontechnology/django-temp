from django.db import models
from utils.storage_backend import DigitalOceanStorage

class Author(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images/', storage=DigitalOceanStorage, blank=True)
    bio = models.TextField()
    twitter = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name
