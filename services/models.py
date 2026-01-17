
from django.db import models
from branches.models import Branch

class Service(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
