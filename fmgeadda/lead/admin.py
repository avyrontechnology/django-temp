from django.contrib import admin
from .models import Lead

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "email", "phone_number", "created_at")
    search_fields = ("full_name", "email", "phone_number")
    list_filter = ("created_at",)
