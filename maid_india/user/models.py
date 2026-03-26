from django.db import models
from django.contrib.auth.models import User
from myadmin.models import *

# Create your models here.

class Profile(models.Model):
    gender = models.CharField(max_length=50)
    contact = models.BigIntegerField()
    address = models.TextField()
    dob = models.DateField()
    password =models.CharField(max_length=10,default='')
    state = models.ForeignKey(States,on_delete=models.CASCADE)
    city = models.ForeignKey(Cities,on_delete=models.CASCADE)
    area = models.ForeignKey(Area,on_delete=models.CASCADE)
    user  = models.OneToOneField(User,on_delete=models.CASCADE)

    class Meta:
        db_table = 'profile'