
from django.db import models


class ServiceType(models.Model):
    type_no = models.PositiveIntegerField(unique=True)
    name = models.CharField(max_length=100)
    max_quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.name


class Service(models.Model):
    code = models.PositiveIntegerField(unique=True)
    name = models.CharField(max_length=150)
    service_type = models.ForeignKey(
        ServiceType,
        on_delete=models.PROTECT,
        related_name="services"
    )

    def __str__(self):
        return f"{self.code} - {self.name}"


class Booking(models.Model):

    STATUS_CHOICES = [('Booked', 'Booked'),('Done', 'Done'),('Cancelled', 'Cancelled'),]

    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=10)
    service = models.ForeignKey(Service,on_delete=models.PROTECT,related_name="bookings")
    date = models.DateField()
    quantity = models.PositiveIntegerField()
    home_visit = models.BooleanField(default=False)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='Booked')
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.service.name}"
