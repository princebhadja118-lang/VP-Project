from django.db import models

# Create your models here.

class States(models.Model):
    state_name=models.CharField(max_length=50)

    class Meta:
        db_table="states"

    def __str__(self):
        return self.state_name


class Cities(models.Model):
    city_name=models.CharField(max_length=50)
    state=models.ForeignKey(States,on_delete=models.CASCADE)

    class Meta:
        db_table="cities"

    def __str__(self):
        return self.city_name
    
class Area(models.Model):
    area_name=models.CharField(max_length=150)
    city=models.ForeignKey(Cities,on_delete=models.CASCADE)

    class Meta:
        db_table="area"