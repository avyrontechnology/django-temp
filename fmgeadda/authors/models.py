from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)
    image_data = models.BinaryField(null=True, blank=True, editable=False)
    image_content_type = models.CharField(max_length=100, null=True, blank=True)
    image_alt_text = models.CharField(max_length=255, blank=True,unique=True)
    bio = models.TextField()
    twitter = models.URLField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name