from django.db import models

# Create your models here.
class Club(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='club/')

    def __str__(self):
        return self.name

class Player(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    position = models.CharField(max_length=100)
    club = models.ForeignKey(Club, on_delete=models.CASCADE)
    goals = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='players/')

    def __str__(self):
        return self.name

