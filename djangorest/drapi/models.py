from django.db import models

# Create your models here.
class course(models.Model):
    
    course_id=models.IntegerField(primary_key=True)
    course_name=models.CharField(max_length=100)
    teacher_name=models.CharField(max_length=100)
    course_duration=models.IntegerField()
    course_fee=models.IntegerField()
    seats=models.IntegerField()
    
  