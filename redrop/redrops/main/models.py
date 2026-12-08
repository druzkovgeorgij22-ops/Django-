from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products')
    text = models.TextField()
    quantity = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name

class Contacts(models.Model):
    name_telegram = models.CharField(max_length=100)
    name_phone = models.CharField(max_length=100)
    name_mail = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name_phone} ({self.name_telegram}) {self.name_mail}"