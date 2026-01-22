from django.db import models


class Country1(models.Model):
    name=models.CharField(max_length=200)
    capital=models.CharField(max_length=200)
    population=models.PositiveIntegerField()
    area=models.FloatField()
    created_at =models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.name}'