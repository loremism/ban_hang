from django.db import models

# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='static/images/')

class Blog(models.Model):
    name = models.CharField(max_length=255, unique = True)
    description = models.TextField(unique = True)
    image = models.ImageField(upload_to='static/img/')
    def __str__(self):
        return self.name
class Sell(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='static/img/')
    def __str__(self):
        return self.name

class About(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    def __str__(self):
        return self.title