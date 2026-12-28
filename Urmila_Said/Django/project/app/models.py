from django.db import models

# Create your models here.

class Student(models.Model):
    Srno = models.IntegerField(primary_key=0)
    name = models.CharField(max_length=20)
    Email = models.EmailField()


def __str__(self):
    return self.name  

class meta:
    db_table = Student
