from django import forms
from django.utils import timezone

from auth_pro.models import User


class CustomUserChangeForm(forms.ModelForm):
    class Meta:
        model = User
        fields = "__all__"

    def save(self, commit=True):
        user = super().save(commit=False)
        changed_data = self.changed_data

        if "password" in changed_data:
            user.set_password(self.cleaned_data["password"])
            user.password_updated_on = timezone.now()

        return user
