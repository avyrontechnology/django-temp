from django import forms
from .models import Navbar

class NavbarAdminForm(forms.ModelForm):
    logo_upload = forms.ImageField(required=False)
    fav_icon_upload = forms.ImageField(required=False)

    class Meta:
        model = Navbar
        exclude = ('logo_data', 'logo_content_type', 'fav_icon_data', 'fav_icon_content_type')

    def save(self, commit=True):
        instance = super().save(commit=False)

        logo = self.cleaned_data.get('logo_upload')
        if logo:
            instance.logo_data = logo.read()
            instance.logo_content_type = logo.content_type

        fav_icon = self.cleaned_data.get('fav_icon_upload')
        if fav_icon:
            instance.fav_icon_data = fav_icon.read()
            instance.fav_icon_content_type = fav_icon.content_type

        if commit:
            instance.save()
        return instance
