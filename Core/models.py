from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    published_date = models.DateField(null=True, blank=True)
    isbn = models.CharField(max_length=13, unique=True)
    pages = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} by {self.author}"


class items(models.Model):
    item_code =  models.IntegerField(null=True, blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    qty = models.IntegerField(null=True, blank=True)
    sub_total = models.IntegerField(null=True, blank=True)
    total = models.IntegerField(null=True, blank=True)
    image = models.ImageField(upload_to='inventory_perfumes/', blank=True, null=True)
    
class home_items(models.Model):
    item_code =  models.IntegerField(null=True, blank=True)
    name = models.CharField(max_length=100)
    description = models.TextField()
    qty = models.IntegerField(null=True, blank=True)
    sub_total = models.IntegerField(null=True, blank=True)
    total = models.IntegerField(null=True, blank=True)
    image = models.ImageField(upload_to='available_perfume/', blank=True, null=True)
    
