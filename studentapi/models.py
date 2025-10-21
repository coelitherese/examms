from django.db import models

# Create your models here.

# Define 'Student' Model
class Student(models.Model):
    student_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=300)
    course = models.CharField(max_length=150)
    year_level = models.IntegerField()


    def __str__(self):
        return self.full_name