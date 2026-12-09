from django.db import models


class Slot(models.Model):
    title = models.CharField(max_length=100)
    type = models.IntegerField(choices=[
        (1, 'Flu'),
        (2, 'Child'),
        (3, 'Travel'),
    ])
    date = models.DateField()
    seats = models.PositiveIntegerField()

    def __str__(self):
        return self.title


class Booking(models.Model):
    slot = models.ForeignKey(
        Slot,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    qty = models.PositiveIntegerField()
    home = models.BooleanField(default=False)
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    status = models.CharField(
        max_length=10,
        choices=[
            ('booked', 'Booked'),
            ('cancelled', 'Cancelled'),
        ],
        default='booked'
    )
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
