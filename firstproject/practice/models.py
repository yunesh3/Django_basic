from django.db import models

# Create your models here.

class Student(models.Model):
    sname=models.CharField(max_length=200)
    phno=models.IntegerField()
    salary=models.IntegerField(default=0)

