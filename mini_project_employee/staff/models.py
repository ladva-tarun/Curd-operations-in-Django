from django.db import models

# Create your models here.

class Employee(models.Model):
    Name=models.CharField(max_length=50) 
    Age=models.IntegerField()
    Email=models.EmailField()
    Department=models.CharField(max_length=40)
    Salary=models.IntegerField()
    
