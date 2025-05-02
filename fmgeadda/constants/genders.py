from django.db import models
from django.utils.translation import gettext_lazy as _


class GenderChoices(models.TextChoices):
    MALE = "1", _("Male")
    FEMALE = "2", _("Female")
    OTHER = "3", _("Other")
    PREFER_NOT_TO_SAY = "4", _("Prefer not to say")
