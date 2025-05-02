from datetime import datetime

from django.contrib import admin, messages
from django.contrib.auth.models import Permission
from django.utils import timezone

from auth_pro.forms import CustomUserChangeForm
from auth_pro.models import User
from fmgeadda_log.log import Log

logger = Log.get_default_logger()

# permissions added to admin
admin.site.register(Permission)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    form = CustomUserChangeForm
    readonly_fields = [
        "is_active",
        "is_deleted",
        "deleted_by",
        "created_by",
        "updated_by",
        "deleted_at",
        "created_at",
        "updated_at",
        "password_updated_on",
        "last_login",
        "is_superuser",
        "is_blacklist",
    ]
    list_filter = ["is_active", "is_phone_verified", "is_staff", "is_superuser"]
    actions = [
        "mark_inactive",
        "mark_activestaff",
        "mark_deleted",
        "mark_blacklist_user_active",
    ]
    exclude = []
    list_display = [
        "id",
        "name",
        "email",
        "phone_number",
        "created_at",
        "is_active",
        "is_phone_verified",
        "is_staff",
        "is_superuser",
    ]
    empty_value_display = "-None-"
    search_fields = [
        "name",
        "phone_number",
    ]

    @admin.action
    def mark_deleted(self, request, queryset):
        id_list = list(queryset.values_list("id", flat=True))
        queryset.update(
            is_deleted=True,
            is_active=False,
            deleted_by=request.user,
            deleted_at=timezone.now(),
        )
        logger.info("User marked as deleted, id: %s", ", ".join(map(str, id_list)))

    def mark_inactive(self, request, queryset):
        id_list = list(queryset.values_list("id", flat=True))
        queryset.update(is_active=False)
        logger.info("User marked as inactive, id: %s", ", ".join(map(str, id_list)))

        # Add a success message
        message = f"Successfully marked user with IDs: {', '.join(map(str, id_list))} as inactive."
        self.message_user(request, message, messages.SUCCESS)

    def mark_activestaff(self, request, dataset):
        updated = dataset.update(is_staff=True)
        logger.info("User marked as instaff, id: %s", updated)

    def mark_blacklist_user_active(self, request, queryset):
        id_list = list(queryset.values_list("id", flat=True))
        queryset.update(is_active=True, is_blacklist=False)
        logger.info("User marked as inactive, id: %s", ", ".join(map(str, id_list)))
        message = f"Successfully marked user with IDs: {', '.join(map(str, id_list))} as active."
        self.message_user(request, message, messages.SUCCESS)

    def has_mark_inactive_permission(self, request):
        opts = self.opts
        codename = "has_permission_inactive_user"
        return request.user.has_perm("%s.%s" % (opts.app_label, codename))

    def save_model(self, request, obj, form, change):
        logger.info("Trying to add in User, with data : %s ", request.POST)
        if obj.email:
            obj.email = obj.email.lower()
        if not obj.created_by:
            obj.created_by = request.user
        obj.updated_by = request.user
        obj.updated_at = datetime.utcnow()
        super().save_model(request, obj, form, change)
        logger.info("User data saved, id: %s", obj.id)

    def delete_model(self, request, obj):
        obj.is_active = False
        obj.is_staff = False
        obj.is_deleted = True
        obj.deleted_at = timezone.now()
        obj.deleted_by = request.user
        obj.save()
        logger.info("User marked as inactive, id: %s", obj.id)
