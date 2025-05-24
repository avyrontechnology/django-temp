from django.db import models
from ckeditor.fields import RichTextField
from media.helper import MediaHelper
from authors.models import Author
from utils.storage_backend import DigitalOceanStorage
from categories.models import Category
from blogs.contants import STATUS_CHOICES, STATUS_DRAFT

class Blog(models.Model):
    id = models.AutoField(primary_key=True)
    blog_url = models.CharField(max_length=100, unique=True)
    meta_title = models.CharField(max_length=400)
    meta_description = models.TextField()
    meta_keywords = models.TextField()
    meta_canonical = models.CharField(max_length=200,blank=True, null=True)
    og_title = models.CharField(max_length=300, blank=True, null=True)
    og_description = models.TextField(blank=True, null=True)
    og_url = models.URLField(max_length=500, blank=True, null=True)
    auto = models.BooleanField(default=True, help_text="Auto-generate Open Graph data")
    title = models.CharField(max_length=400)
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, related_name='blogs')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='blogs')
    content = RichTextField()
    tags = models.TextField(null=True, blank=True)
    is_popular = models.BooleanField(default=False)
    is_breadcrumb_enable = models.BooleanField(default=False)

    blog_img_data = models.BinaryField(editable=False, null=True, blank=True)
    blog_img_content_type = models.CharField(max_length=100, null=True, blank=True)
    blog_img_alt_text = models.CharField(max_length=300, blank=True)

    banner_img_data = models.BinaryField(editable=False, null=True, blank=True)
    banner_img_content_type = models.CharField(max_length=100, null=True, blank=True)
    banner_img_alt_text = models.CharField(max_length=300, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default=STATUS_DRAFT,
        help_text="Set blog status to Draft or Published"
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']