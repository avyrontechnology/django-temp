from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.db import models
from media import validators
from media.helper import MediaHelper

from fmgeadda.models import TimeStampModel


class Images(TimeStampModel):
    name = models.CharField(max_length=128, default="<image-name>")
    image = models.ImageField(
        upload_to=MediaHelper.get_image_filename,
    )
    content_type = models.ForeignKey(
        ContentType, on_delete=models.CASCADE, null=True, blank=True
    )
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey("content_type", "object_id")

    def __str__(self):
        return self.name

    class Meta:
        indexes = [
            models.Index(fields=["content_type", "object_id"]),
        ]


class Images_2(TimeStampModel):
    name = models.CharField(max_length=128, default="<image-name>")
    image = models.ImageField(
        upload_to=MediaHelper.get_image_filename,
    )
    content_type = models.ForeignKey(
        ContentType, on_delete=models.CASCADE, null=True, blank=True
    )
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey("content_type", "object_id")

    def __str__(self):
        return self.name

    class Meta:
        indexes = [
            models.Index(fields=["content_type", "object_id"]),
        ]


class Files(TimeStampModel):
    FILE_TYPE_CHOICES = [
        ("VIDEO", "VIDEO"),
        ("PDF", "PDF"),
        ("AUDIO", "AUDIO"),
    ]
    name = models.CharField(max_length=128, default="<file-name>")
    type = models.CharField(max_length=10, choices=FILE_TYPE_CHOICES, default="PDF")
    file = models.FileField(
        upload_to=MediaHelper.get_filename,
    )
    content_type = models.ForeignKey(
        ContentType, on_delete=models.CASCADE, null=True, blank=True
    )
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey("content_type", "object_id")

    def __str__(self):
        return self.name

    def clean(self):
        super().clean()

        if self.type == "VIDEO":
            validators.AllowedVideoFormatValidator.validate_file_extension(self.file)
            validators.MaxVideoSizeValidator.validate_video_file_size(self.file)

        elif self.type == "PDF":
            validators.AllowedPDFFormatValidator.validate_file_extension(self.file)
            validators.MaxPDFSizeValidator.validate_file_size(self.file)

        elif self.type == "AUDIO":
            validators.AllowedAudioFormatValidator.validate_file_extension(self.file)
            validators.MaxAudioSizeValidator.validate_audio_file_size(self.file)

        elif self.type == "IMAGE":
            validators.AllowedImageFormatValidator.validate_file_extension(self.file)
            validators.MaxImageSizeValidator.validate_file_size(self.file)
