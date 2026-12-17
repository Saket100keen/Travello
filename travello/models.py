from django.db import models

# Create your models here.
class Package(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to="pics")
    desc = models.TextField()
    price = models.IntegerField()
    days = models.IntegerField()
    prs = models.IntegerField()
    offer = models.BooleanField(default=False)

class Destination(models.Model):
    name = models.CharField(max_length=100)
    img = models.ImageField(upload_to="pics")
    desc = models.TextField()
    price = models.IntegerField()
    region = models.CharField(max_length=100)