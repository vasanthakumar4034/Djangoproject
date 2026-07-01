from django.db import models

# Create your models here.
class student(models.Model):
    name = models.CharField(max_length=30)
    fathername = models.CharField(max_length=30)
    contact = models.CharField(max_length=10)
    location = models.CharField(max_length=30)