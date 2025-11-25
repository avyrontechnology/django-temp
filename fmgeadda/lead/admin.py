from django.contrib import admin
from .models import Lead
from django.contrib.admin.filters import DateFieldListFilter
from datetime import date, timedelta

class YesterdayDateFieldListFilter(DateFieldListFilter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        today = date.today()
        yesterday = today - timedelta(days=1)

        links = list(self.links)

        links.insert(1, (
            "Yesterday",
            {
                f"{self.field_path}__date": yesterday,  # THIS is the key
            }
        ))

        self.links = tuple(links)


@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "phone_number", "created_at")
    search_fields = ("full_name", "email", "phone_number")
    # list_filter = ("created_at",)
    list_filter = (("created_at", YesterdayDateFieldListFilter),)

