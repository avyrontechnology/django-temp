from django import forms
from .models import Blog

class BlogAdminForm(forms.ModelForm):
    blog_img_upload = forms.ImageField(required=False)
    banner_img_upload = forms.ImageField(required=False)

    class Meta:
        model = Blog
        exclude = ('blog_img_data', 'blog_img_content_type', 'banner_img_data', 'banner_img_content_type')

    def save(self, commit=True):
        instance = super().save(commit=False)

        blog_img = self.cleaned_data.get('blog_img_upload')
        if blog_img:
            instance.blog_img_data = blog_img.read()
            instance.blog_img_content_type = blog_img.content_type

        banner_img = self.cleaned_data.get('banner_img_upload')
        if banner_img:
            instance.banner_img_data = banner_img.read()
            instance.banner_img_content_type = banner_img.content_type

        if commit:
            instance.save()
        return instance