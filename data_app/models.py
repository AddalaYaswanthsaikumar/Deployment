from django.db import models

# Create your models here.

class coders(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField(null=True,blank=True)

