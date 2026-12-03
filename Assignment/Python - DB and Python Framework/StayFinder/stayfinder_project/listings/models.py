from django.db import models
from django.contrib.auth.models import User

class Locality(models.Model):
    name = models.CharField(max_length=60)
    city = models.CharField(max_length=40)

    def __str__(self):
        return f"{self.name}, {self.city}"


class PG(models.Model):

    GENDER_CHOICES = [
        ('Boys', 'Boys'),
        ('Girls', 'Girls'),
        ('Any', 'Any'),
    ]

    name = models.CharField(max_length=80)
    locality = models.ForeignKey(
        Locality,
        on_delete=models.CASCADE
    )
    
    monthly_rent = models.PositiveIntegerField()
    gender_type = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )
    
    available_beds = models.PositiveSmallIntegerField()
    photo = models.ImageField(
    upload_to='pg_photos/',
    blank=True
    )
    
    owner = models.ForeignKey(
    User,
    null=True,
    blank=True,
    on_delete=models.SET_NULL
    )
    
    def __str__(self):
        return self.name

