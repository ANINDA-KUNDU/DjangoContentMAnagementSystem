from django import forms
from django.forms import ModelForm
from .models import Post
from django_ckeditor_5.widgets import CKEditor5Widget

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ('slug','post_id','created_by')
        widgets = {
            'title': forms.TextInput(attrs = {'class': 'bread', 'placeholder': 'Title'}),
            'image': forms.ClearableFileInput(attrs={'class': 'custom-image-input', 'style': 'border:2px solid #333; padding:8px;'}),
        }
    