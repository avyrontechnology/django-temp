from media.models import Files, Images, Images_2
from rest_framework import serializers


class ImagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Images
        fields = (
            "name",
            "image",
        )


class Images2Serializer(serializers.ModelSerializer):
    class Meta:
        model = Images_2
        fields = (
            "name",
            "image",
        )


class FilesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Files
        fields = (
            "name",
            "file",
        )
