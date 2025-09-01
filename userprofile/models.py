from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete = models.CASCADE)
    first_name = models.CharField(max_length = 255, blank = True, null = True)
    last_name = models.CharField(max_length = 255, blank = True, null = True)
    username = models.CharField(max_length = 255, blank = True, null = True)
    role= models.CharField(max_length = 255, blank = True, null = True)
    dob = models.DateField(blank = True, null = True)
    location = models.CharField(blank = True, null = True)
    mobile = models.IntegerField(blank = True, null = True)
    profile_image = models.ImageField(default = 'userprofile/media/default.jpg', upload_to = 'userprofile/media/', blank = True, null = True)
    
    def __str__(self):
        return self.first_name
    
    