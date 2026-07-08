from django.db import models
from django.contrib.auth.models import User
from .category import Category
from django.utils.text import slugify

class Product(models.Model):

    def __str__(self):
        return self.name

    name = models.CharField(max_length=100)
    price = models.IntegerField()
    discounted_price = models.IntegerField(null=True, blank=True)
    is_discounted = models.BooleanField(default=False)
    count = models.IntegerField()
    is_in_stock = models.BooleanField(default=True)
    salesman = models.CharField(max_length=100, default='')
    code = models.CharField(max_length=100, default='')
    description = models.TextField(default='')
    specifications = models.TextField(default='')
    rating = models.FloatField(default=0.0)
    number_of_comments = models.IntegerField()
    is_free_smart_delivery = models.BooleanField(default=False)
    is_promotional_merchandise = models.BooleanField(default=False)
    image = models.ImageField(upload_to='products/', null=True, blank=True)
    category_id = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')

    slug = models.SlugField(max_length=200, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
