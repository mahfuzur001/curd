from django.db import models

# Create your models here.
class Student(models.Model):
    name=models.CharField(max_length=200)
    roll=models.IntegerField()
    department=models.CharField(max_length=200)
    address=models.CharField(max_length=200)
    img=models.ImageField(upload_to='pic/',null=True)
    
    def __str__(self):
        return self.name