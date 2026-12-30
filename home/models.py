from django.db import models
from accounts.models import *
# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name


class Property(models.Model):
    title = models.CharField(max_length=50)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=250)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    area = models.DecimalField(max_digits=10, decimal_places=2)
    rooms = models.PositiveIntegerField()
    photo = models.ImageField(upload_to="properties/", blank=True)
    is_sold = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title



class Order(models.Model):
    TYPE = [
        ('pending', 'Pending'),
        ('accepted', "Accepted"),
        ('rejected', "Rejected"),
        ('completed', 'Completed')
    ]
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    propert = models.ForeignKey(Property, on_delete=models.CASCADE)
    phone = models.CharField(max_length=13)
    message = models.TextField(blank=True)
    status = models.CharField(choices=TYPE, max_length=20, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user} - {self.propert}"
