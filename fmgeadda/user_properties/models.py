from django.contrib.auth import get_user_model
from django.db import models

from fmgeadda.models import TimeStampModel

User = get_user_model()


class UserProperty(TimeStampModel):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="properties",
        db_index=True,
    )
    key = models.CharField(max_length=256, null=False, db_index=True)
    value = models.CharField(max_length=1024, null=False, db_index=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="created_user_properties",
        null=True,
        blank=True,
        db_index=True,
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="updated_user_properties",
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["created_at"]
        verbose_name_plural = "user properties"

    def __str__(self):
        return f"Key: {self.key}, Value: {self.value}, User: {self.user}, ID: {self.id}"
