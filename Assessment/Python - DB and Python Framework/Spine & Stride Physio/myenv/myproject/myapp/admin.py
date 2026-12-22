
from django.contrib import admin
from .models import ServiceType, Service, Booking


@admin.register(ServiceType)
class ServiceTypeAdmin(admin.ModelAdmin):
    list_display = ('type_no', 'name', 'max_quantity')
    search_fields = ('name',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'service_type')
    search_fields = ('name', 'code')
    list_filter = ('service_type',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'phone', 'service', 'date',
        'quantity', 'home_visit', 'amount', 'status', 'created'
    )
    search_fields = ('name', 'phone', 'service__name')
    list_filter = ('status', 'service__service_type')
    ordering = ('-created',)
