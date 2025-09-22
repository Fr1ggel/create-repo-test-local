from django.db import models

# Create your models here.
class student(models.Model):
    student_name = models.CharField(max_length=50)
    student_matrikel = models.IntegerField()
    student_class = models.CharField(max_length=50)
    student_comments = models.TextField()
    student_active = models.BooleanField()