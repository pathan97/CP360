from django.db import models
from .config import *
from django.contrib.auth.models import AbstractUser, Permission

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=200,null=False,blank=False)

    class Meta:
        verbose_name_plural = 'Category'

    def __str__(self):
        return self.name

class Product(models.Model):
    category_id = models.ForeignKey(Category, on_delete=models.CASCADE)
    name = models.CharField(max_length=200,null=False,blank=False)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(choices=PRODUCT_STATUS, max_length=15, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'Product'

    def __str__(self):
        return self.name

class User(AbstractUser):
    role = models.CharField(choices=USER_ROLE, max_length=20, default='end_user')
    user_permissions = models.ManyToManyField(Permission,
            verbose_name='user permissions',
            blank=True,
            help_text='',
            related_name='cp360bazar_user_set',
            related_query_name='cp360bazar_user',
        )
    groups = models.ManyToManyField(
            'auth.Group',
            verbose_name='groups',
            blank=True,
            help_text='',
            related_name='cp360bazar_users',
            related_query_name='cp360bazar_user',
        )