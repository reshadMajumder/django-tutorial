from django.db import models
# import user
from django.contrib.auth.models import User
# Create your models here.




class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    quantity = models.IntegerField(default=0)
    
   
    # class Meta:
    #     verbose_name = 'Course'
    #     verbose_name_plural = 'Courses'


    def __str__(self):
        return self.name
