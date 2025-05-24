from django.contrib import admin
from django.utils.html import format_html
import base64
from .models import Author
from .forms import AuthorAdminForm

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    form = AuthorAdminForm
    list_display = ('name', 'twitter', 'linkedin', 'image_preview')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image_data and obj.image_content_type:
            b64 = base64.b64encode(obj.image_data).decode('ascii')
            return format_html('<img src="data:{};base64,{}" style="height: 60px;" />', obj.image_content_type, b64)
        return "-"
    image_preview.short_description = "Image"