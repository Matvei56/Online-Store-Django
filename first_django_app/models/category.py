from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):

    def __str__(self):
        return self.name

    name = models.CharField(max_length=100)

