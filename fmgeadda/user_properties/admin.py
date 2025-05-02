from django.contrib import admin
from django.utils import timezone

from fmgeadda_log.log import Log
from user_properties.models import UserProperty

logger = Log().get_default_logger()


@admin.register(UserProperty)
class UserPropertiesAdmin(admin.ModelAdmin):
    readonly_fields = (
        # "created_by",
        # "updated_by",
        # "created_at",
        # "updated_at",
    )
    list_filter = ("key",)
    actions = []
    exclude = ()
    list_display = (
        "id",
        # "user",
        "key",
        "value",
        # "created_by",
    )
    empty_value_display = "-None-"
    search_fields = [
        "user__phone_number",
    ]

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("user")

    def save_model(self, request, obj, form, change):
        logger.info("Trying to add in user properties, with data : %s ", request.POST)
        if not obj.created_by:
            obj.created_by = request.user
        obj.updated_by = request.user
        obj.updated_at = timezone.now()
        super().save_model(request, obj, form, change)
        logger.info("User properties data saved, id: %s", obj.id)

    def delete_model(self, request, obj):
        obj.is_active = False
        obj.save()
        logger.info("User marked as inactive, id: %s", obj.id)
