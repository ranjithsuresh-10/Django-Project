from django.db import models

# Create your models here.
class Products(models.Model):
    title=models.CharField(max_length=100)
    brand=models.CharField(max_length=100)
    Modelno=models.CharField(max_length=100)
    price=models.IntegerField()
    description=models.TextField(max_length=100)
    image=models.ImageField(upload_to="image")


