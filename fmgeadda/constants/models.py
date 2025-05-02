from django.contrib.auth import get_user_model
from django.db import models

from fmgeadda.models import TimeStampModel
from media.helper import MediaHelper

User = get_user_model()


class Constant(TimeStampModel):
    key_name = models.CharField(max_length=50, unique=True, blank=False)
    key_value = models.TextField(blank=True)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_constant",
        null=True,
        blank=True,
        db_index=True,
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="updated_constant",
        null=True,
        blank=True,
    )


class DynamicVariable(TimeStampModel):
    key_name = models.CharField(max_length=525, unique=True, blank=False)
    key_value = models.TextField(blank=True)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_dynamic_variable",
        null=True,
        blank=True,
        db_index=True,
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="updated_dynamic_variable",
        null=True,
        blank=True,
    )


class MediaConstant(TimeStampModel):
    key_name = models.CharField(max_length=50, unique=True, blank=False)
    media = models.FileField(
        upload_to=MediaHelper.get_filename,
        help_text="uploaded media should be image/video/pdf",
        blank=True,
        null=True,
    )
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_media_constant",
        null=True,
        blank=True,
        db_index=True,
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="updated_media_constant",
        null=True,
        blank=True,
    )
