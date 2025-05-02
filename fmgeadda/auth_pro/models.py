from django.contrib.auth.models import (
    AbstractBaseUser,
    Group,
    Permission,
    PermissionsMixin,
    UserManager,
)
from django.db import models
from django.utils import timezone
from phonenumber_field.modelfields import PhoneNumberField

from constants.country import Country
from constants.genders import GenderChoices
from constants.state import IndiaState
from fmgeadda.models import TimeStampModel
from fmgeadda_log.log import Log

logger = Log.get_default_logger()


class CustomUserManager(UserManager):
    def create_user(self, email, password=None, **extra_fields):
        """
        Create and save a user with the given email and password.
        """
        if not email:
            raise ValueError("The Email must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        if password:
            user.set_password(password)
        user.save()
        return user

    def create_superuser(self, email, password, **extra_fields):
        """
        Create and save a SuperUser with the given email and password.
        """
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin, TimeStampModel):
    name = models.CharField(max_length=150, blank=True)
    phone_number = PhoneNumberField(
        unique=True,
        null=False,
        help_text="phone number with country code +91",
        db_index=True,
    )
    whatsapp_number = PhoneNumberField(
        blank=True,
        help_text="whatsapp number with country code +91",
        db_index=True,
    )
    email = models.EmailField(blank=True, null=True, unique=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    is_blacklist = models.BooleanField(default=False, null=True, blank=True)
    is_superuser = models.BooleanField(default=False)
    is_phone_verified = models.BooleanField(default=False)
    is_email_verified = models.BooleanField(default=False)
    is_whatsapp_verified = models.BooleanField(default=False)
    whatsapp_enabled = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    password_updated_on = models.DateTimeField(default=None, blank=True, null=True)
    groups = models.ManyToManyField(Group, related_name="users", blank=True)
    user_permissions = models.ManyToManyField(
        Permission, related_name="users", blank=True
    )
    dob = models.DateField(blank=True, null=True)
    state = models.CharField(
        max_length=100,
        choices=[(state.value, state.name) for state in IndiaState],
        blank=True,
        null=True,
    )
    country = models.CharField(
        max_length=100,
        choices=[(country.value, country.name) for country in Country],
        blank=True,
    )
    gender = models.CharField(
        max_length=10,
        choices=GenderChoices.choices,
        blank=True,
    )
    deleted_at = models.DateTimeField(null=True, blank=False)
    deleted_by = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        related_name="user_deleted",
        null=True,
        blank=True,
    )
    created_by = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        related_name="created_users",
        null=True,
        blank=True,
    )
    updated_by = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        related_name="created_existing_user",
        null=True,
        blank=True,
    )
    additional_info = models.JSONField(
        blank=True, default=dict, help_text="for storing additional infromations"
    )
    objects = CustomUserManager()

    EMAIL_FIELD = "email"
    USERNAME_FIELD = "phone_number"
    REQUIRED_FIELDS = ["email"]

    class Meta:
        verbose_name_plural = "User"

    def __str__(self):
        return f"ID:{str(self.id)}-NAME:{self.name}"

    def clean(self):
        super().clean()
        # for null in database
        if self.email:
            self.email = self.__class__.objects.normalize_email(self.email)

    def get_full_name(self):
        return self.name

    def save(self, update_fields=None, *args, **kwargs):
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)

    @property
    def is_verified(self) -> bool:
        """check if user is verified.

        Returns:
            bool: returns True if phone_no/email verified else False.
        """
        return self.is_email_verified or self.is_phone_verified
