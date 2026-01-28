from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class todo(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,
    null=True,
    blank=True)
    tname=models.CharField(max_length=50)
    description=models.CharField(max_length=100)
    eventDate = models.DateField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.tname