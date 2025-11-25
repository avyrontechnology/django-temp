from django.contrib import admin
from .models import Lead
from django.contrib.admin.filters import DateFieldListFilter
from datetime import date, timedelta

from django.contrib.admin.filters import DateFieldListFilter
from datetime import date, timedelta

class CustomDateFieldListFilter(DateFieldListFilter):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        yesterday = date.today() - timedelta(days=1)

        # Convert tuple to list so we can insert
        links = list(self.links)

        # Insert Yesterday just after Today (index 1)
        links.insert(1, (
            "Yesterday",
            {
                self.field_generic: yesterday.strftime("%Y-%m-%d"),
                f"{self.field_generic}__gte": yesterday.strftime("%Y-%m-%d"),
                f"{self.field_generic}__lt": date.today().strftime("%Y-%m-%d"),
            },
        ))

        # Assign back as tuple
        self.links = tuple(links)

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "phone_number", "created_at")
    search_fields = ("full_name", "email", "phone_number")
    # list_filter = ("created_at",)
    list_filter = (("created_at", CustomDateFieldListFilter),)
