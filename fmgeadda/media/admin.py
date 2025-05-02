from django.contrib import admin
from django.contrib.contenttypes.admin import GenericTabularInline
from media.models import Files, Images


class ImageInline(GenericTabularInline):
    model = Images
    extra = 1
    ct_field_name = "content_type"
    id_field_name = "object_id"


class FileInline(GenericTabularInline):
    model = Files
    extra = 1
    ct_field_name = "content_type"
    id_field_name = "object_id"
