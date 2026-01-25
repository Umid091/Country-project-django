from django.db import models

from django.contrib.auth.models import AbstractUser

class Users(AbstractUser):
    adress=models.CharField(max_length=100, null=True , blank=True)
    phone=models.CharField(max_length=13, null=True, blank=True)

    def __str__(self):
        return self.username

