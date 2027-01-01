from django.db import models

# Create your models here.

class Student(models.Model):
    srno = models.IntegerField(primary_key=0)
    name = models.CharField(max_length=20)
    email = models.EmailField()
    department = models.CharField(max_length=20)
    mobile_no = models.IntegerField()

def __str__(self):
    return self.name  

class Meta:
    db_table = 'Student'


class Intern(models.Model):
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=20)
    Email = models.EmailField()


def __str__(self):
    return self.name  

class Meta:
    db_table = 'Intern'


    