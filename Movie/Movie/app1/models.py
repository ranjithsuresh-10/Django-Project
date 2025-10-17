from django.db import models

# Create your models here.

class Moivedetails(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    language=models.CharField(max_length=100)
    year=models.IntegerField()
    director=models.CharField(max_length=100)
    image=models.ImageField(upload_to="images")

