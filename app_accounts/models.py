from PIL import Image
from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    avatar = models.ImageField(default='default.png', upload_to='profile_images')
    birthday = models.DateField(null=True, blank=True)
    phone = models.CharField(max_length=11, null=True, blank=True)
    city = models.CharField(max_length=30, null=True, blank=True)
    region = models.PositiveIntegerField(null=True, blank=True)
    bio = models.TextField()

    # resizing images
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        img = Image.open(self.avatar.path)

        if img.height > 100 or img.width > 100:
            new_img = (100, 100)
            img.thumbnail(new_img)
            img.save(self.avatar.path)

    def __str__(self):
        return self.user.username
