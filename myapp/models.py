from django.db import models

# Create your models here.
class teacher(models.Model):
    Firstname = models.CharField(max_length = 50)
    Lastname = models.CharField(max_length = 50)
    Email = models.CharField(max_length = 50)
    Contact = models.CharField(max_length = 50)
