from rest_framework import serializers

from user_properties.models import UserProperty


class UserPopertySerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProperty
        fields = (
            "key",
            "value",
        )
