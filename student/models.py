from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=30,null=True)
    email=models.CharField(max_length=30,null=True)
    username=models.CharField(max_length=30,unique=True,null=True)
    password=models.CharField(max_length=30,unique=True,null=True)
    college=models.CharField(max_length=30,null=True)
    city=models.CharField(max_length=30,null=True)
    jdate=models.CharField(max_length=30,null=True)
    tfee=models.CharField(max_length=30,null=True)
    pfee=models.CharField(max_length=30,null=True)
    lfee=models.CharField(max_length=30,null=True)
    phone=models.CharField(max_length=30,null=True)
    technology=models.CharField(max_length=30,null=True)
    img=models.FileField(max_length=30,null=True)

class Feedback(models.Model):
    name=models.CharField(max_length=30,null=True)
    email=models.CharField(max_length=30,null=True)
    messege=models.CharField(max_length=30,null=True)
    
    
    
    
    

