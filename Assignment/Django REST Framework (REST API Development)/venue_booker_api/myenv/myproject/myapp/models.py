from django.db import models


class Venue(models.Model):

    VENUE_TYPES = [
        ('HALL', 'Hall'),
        ('LAWN', 'Lawn'),
        ('TERRACE', 'Terrace'),
    ]

    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    venue_type = models.CharField(
        max_length=10,
        choices=VENUE_TYPES
    )
    capacity = models.PositiveIntegerField()
    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    is_outdoor = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
