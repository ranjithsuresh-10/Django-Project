from django.db import models
from django.forms import IntegerField, CharField, EmailField


# Create your models here.
class Empdetails(models.Model):
    emp_id=models.IntegerField()
    emp_name=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)
    phone_number=models.IntegerField()
    designation=models.CharField(max_length=50)
    salary=models.IntegerField()
    image = models.ImageField(upload_to='employee_images')

