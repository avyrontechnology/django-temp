from rest_framework import serializers
from django.urls import reverse
from .models import Author

class AuthorSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Author
        fields = ['id', 'name', 'image_url', 'image_alt_text', 'bio', 'twitter', 'linkedin', 'facebook', 'instagram']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image_data and obj.image_content_type and obj.image_alt_text:
            return request.build_absolute_uri(reverse('serve_author_image_by_name', args=[obj.image_alt_text]))
        return None