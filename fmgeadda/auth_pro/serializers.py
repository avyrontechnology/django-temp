from django.contrib.auth import get_user_model
from phonenumber_field.serializerfields import PhoneNumberField
from rest_framework import serializers

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
    phone_number = PhoneNumberField(required=True)

    class Meta:
        model = User
        fields = (
            "name",
            "phone_number",
            "email",
        )
        extra_kwargs = {
            "name": {"required": True},
        }

    def create(self, data):
        name = data.get("name")
        phone_number = data.get("phone_number")
        email = data.get("email")
        user = User.objects.create(
            phone_number=phone_number,
            name=name,
        )
        if email:
            user.email = email.lower()
        user.created_by = user
        user.save()
        return user
