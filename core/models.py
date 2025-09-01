from django.db import models
import uuid
from django_ckeditor_5.fields import CKEditor5Field 
from django.contrib.auth.models import User


# Create your models here.

class Category(models.Model):
    title = models.CharField(max_length = 255)
    slug = models.SlugField(unique = True)
    
    def __str__(self):
        return self.title


class Post(models.Model):
    title = models.CharField(max_length = 255)
    slug = models.SlugField(unique = True)
    post_id = models.UUIDField(default = uuid.uuid4)
    image = models.ImageField(upload_to = 'images/', default = 'deafult.jpg')
    body = CKEditor5Field('Text')
    created_at = models.DateTimeField(auto_now_add = True)
    modified_at = models.DateTimeField(auto_now = True)
    created_by = models.ForeignKey(User, on_delete = models.CASCADE, blank = True, null = True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
   
    def __str__(self):
        return self.title     

