from datetime import timedelta
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models

class authorwork(models.Model):
    title = models.EmailField(unique=True, max_length=255)
    content = models.CharField(unique=True, max_length=150, blank=True, null=True)
    author = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return str(self.title)
    
    class Meta:
        db_table = "authorwork"
    
