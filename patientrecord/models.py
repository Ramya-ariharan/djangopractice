from django.db import models

# Create your models here.

class Patients(models.Model):
     choise=[('Male','Male'),('Female','Female'),('others','others')]
     
     name=models.CharField(max_length=15)
     age=models.PositiveIntegerField()
     gender=models.CharField(max_length=10,choices=choise,default='Male')
     phone=models.CharField(max_length=10)
     email=models.EmailField(unique=True)
     admission_date=models.DateField()
     disease=models.CharField(max_length=40)
     is_discharged=models.BooleanField(default=False)
     
     def __str__(self):
          return f"{self.name} {self.age} {self.disease}"


