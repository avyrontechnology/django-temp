from datetime import datetime, timezone

from django.conf import settings
from django.db import models
from django.utils import timezone
from phonenumber_field.modelfields import PhoneNumberField

from fmgeadda.models import TimeStampModel
from fmgeadda_log.log import Log

logger = Log.get_default_logger()


class Otp(TimeStampModel):
    user_id = models.PositiveIntegerField(null=True, blank=True, db_index=True)
    email = models.EmailField(null=True, blank=True, db_index=True)
    phone = PhoneNumberField(null=True, blank=True, db_index=True)
    otp = models.CharField(max_length=6, null=False, db_index=True)
    is_used = models.BooleanField(default=False)

    def __str__(self):
        return f"{str(self.phone)} {self.otp}"

    @property
    def is_valid(self) -> bool:
        """10 mins OTP validation"""
        lifespan_in_seconds = float(settings.OTP_EXPIRE_TIME * 60)
        now = timezone.now()
        time_diff = now - self.created_at
        time_diff = time_diff.total_seconds()
        if time_diff >= lifespan_in_seconds:
            return False
        return True

    def save(self, *args, **kwargs):
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)
