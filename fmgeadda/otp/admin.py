from django.contrib import admin

from otp.models import Otp
from fmgeadda_log.log import Log

logger = Log.get_default_logger()


@admin.register(Otp)
class OtpAdmin(admin.ModelAdmin):
    readonly_fields = [
        "created_at",
        "updated_at",
        "otp",
        "user_id",
        "email",
        "phone",
    ]
    list_filter = ["user_id"]
    actions = []
    exclude = []
    list_display = [
        "id",
        "email",
        "phone",
        "otp",
        "user_id",
        "is_used",
        "created_at",
        "updated_at",
    ]
    empty_value_display = "-None-"
    search_fields = ["phone", "email", "user_id"]
