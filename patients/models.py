
from django.db import models

class Patient(models.Model):
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    birth_date = models.DateField()

    def __str__(self):
        return self.full_name

