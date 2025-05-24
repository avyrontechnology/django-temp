from django import forms
from .models import Author

class AuthorAdminForm(forms.ModelForm):
    image_upload = forms.ImageField(required=False)

    class Meta:
        model = Author
        exclude = ('image_data', 'image_content_type')

    def save(self, commit=True):
        instance = super().save(commit=False)
        image = self.cleaned_data.get('image_upload')
        if image:
            instance.image_data = image.read()
            instance.image_content_type = image.content_type
        if commit:
            instance.save()
        return instance