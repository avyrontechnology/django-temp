# , DynamicVariable, MediaConstant
from constants.models import Constant, DynamicVariable, MediaConstant
from django.contrib import admin
from django.utils import timezone
from fmgeadda_log.log import Log

logger = Log.get_default_logger()


@admin.register(Constant)
class ConstantAdmin(admin.ModelAdmin):
    list_display = ("id", "key_name", "key_value", "description", "created_at")
    readonly_fields = ("created_by", "updated_by", "created_at", "updated_at")
    search_fields = ("key_name", "description")
    empty_value_display = "-None-"

    def get_readonly_fields(self, request, obj=None):
        readonly_fields = super().get_readonly_fields(request, obj)
        if not request.user.is_superuser:
            readonly_fields += ("key_name",)
        return readonly_fields

    def has_delete_permission(self, request, obj=None):
        # Restrict deletion if the user is not a superuser
        return request.user.is_superuser

    def save_model(self, request, obj, form, change):
        logger.info("Trying to add data in Constant, with data : %s ", request.POST)
        if not obj.created_by:
            obj.created_by = request.user
        obj.updated_by = request.user
        obj.updated_at = timezone.now()
        if change:
            old_value = form.initial["key_value"]
            logger.info(
                f"Constant '{obj.key_name}': Value changed from '{old_value}' to '{obj.key_value}' by {request.user}."
            )
        else:
            logger.info(
                f"Constant '{obj.key_name}': Added with value '{obj.key_value}' by {request.user}."
            )
        super().save_model(request, obj, form, change)
        logger.info("Constant data saved, id: %s", obj.id)


@admin.register(DynamicVariable)
class DynamicVariableAdmin(admin.ModelAdmin):
    list_display = ("id", "key_name", "key_value", "description", "created_at")
    readonly_fields = ("created_by", "updated_by", "created_at", "updated_at")
    search_fields = ("key_name", "description")
    empty_value_display = "-None-"

    def get_readonly_fields(self, request, obj=None):
        readonly_fields = super().get_readonly_fields(request, obj)
        if not request.user.is_superuser:
            readonly_fields += ("key_name",)
        return readonly_fields

    def has_delete_permission(self, request, obj=None):
        # Restrict deletion if the user is not a superuser
        return request.user.is_superuser

    def save_model(self, request, obj, form, change):
        logger.info(
            "Trying to add data in Dynamic Variable, with data : %s ", request.POST
        )
        if not obj.created_by:
            obj.created_by = request.user
        obj.updated_by = request.user
        obj.updated_at = timezone.now()
        if change:
            old_value = form.initial["key_value"]
            logger.info(
                f"Constant '{obj.key_name}': Value changed from '{old_value}' to '{obj.key_value}' by {request.user}."
            )
        else:
            logger.info(
                f"Constant '{obj.key_name}': Added with value '{obj.key_value}' by {request.user}."
            )
        super().save_model(request, obj, form, change)
        logger.info("Dynamic variable data saved, id: %s", obj.id)


@admin.register(MediaConstant)
class MediaConstantAdmin(admin.ModelAdmin):
    list_display = ("id", "key_name", "media", "description", "created_at")
    readonly_fields = ("created_by", "updated_by", "created_at", "updated_at")
    search_fields = ("key_name", "description")
    empty_value_display = "-None-"

    def get_readonly_fields(self, request, obj=None):
        readonly_fields = super().get_readonly_fields(request, obj)
        if not request.user.is_superuser:
            readonly_fields += ("key_name",)
        return readonly_fields

    def has_delete_permission(self, request, obj=None):
        # Restrict deletion if the user is not a superuser
        return request.user.is_superuser

    def save_model(self, request, obj, form, change):
        logger.info(
            "Trying to add data in Media Conatant, with data : %s ", request.POST
        )
        if not obj.created_by:
            obj.created_by = request.user
        obj.updated_by = request.user
        obj.updated_at = timezone.now()
        if change:
            old_value = form.initial["media"]
            logger.info(
                f"Constant '{obj.key_name}': Media changed from '{old_value}' to '{obj.media}' by {request.user}."
            )
        else:
            logger.info(
                f"Constant '{obj.key_name}': Added with value '{obj.media}' by {request.user}."
            )
        super().save_model(request, obj, form, change)
        logger.info("Media constant data saved, id: %s", obj.id)
