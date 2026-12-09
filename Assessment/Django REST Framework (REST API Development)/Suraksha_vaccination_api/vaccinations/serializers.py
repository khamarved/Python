
import re
from rest_framework import serializers
from .models import Slot, Booking
from .pricing import calculate_amount


class SlotSerializer(serializers.ModelSerializer):

    seats_left = serializers.SerializerMethodField()

    class Meta:
        model = Slot
        fields = ['id', 'title', 'type', 'date', 'seats', 'seats_left']

    def get_seats_left(self, obj):
        booked_seats = sum(
            booking.qty
            for booking in obj.bookings.filter(status='booked')
        )

        return obj.seats - booked_seats


class BookingSerializer(serializers.ModelSerializer):

    amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    seats_left = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = [
            'id',
            'slot',
            'name',
            'phone',
            'qty',
            'home',
            'amount',
            'status',
            'created',
            'seats_left'
        ]
        read_only_fields = ['amount', 'created', 'seats_left']
        
    def get_seats_left(self, obj):
        booked_seats = sum(
            booking.qty
            for booking in obj.slot.bookings.filter(status='booked')
        )

        return obj.slot.seats - booked_seats

    def validate_phone(self, value):
        if not re.fullmatch(r'\d{10}', value):
            raise serializers.ValidationError(
                "Enter a 10-digit mobile number."
            )

        return value

    def validate_qty(self, value):
        if value < 1:
            raise serializers.ValidationError(
                "Quantity must be at least 1."
            )

        return value

    def validate(self, data):

        if self.instance is None:

            qty = data.get('qty')
            slot = data.get('slot')

            if qty > 4:
                raise serializers.ValidationError(
                    "At most 4 people per booking."
                )

            booked_seats = sum(
                booking.qty
                for booking in slot.bookings.filter(status='booked')
            )

            seats_left = slot.seats - booked_seats

            if qty > seats_left:
                raise serializers.ValidationError(
                    f"Only {seats_left} seats left."
                )

        return data

    def create(self, validated_data):

        slot = validated_data['slot']
        qty = validated_data['qty']
        home = validated_data['home']

        amount = calculate_amount(
            slot.type,
            qty,
            home
        )

        booking = Booking.objects.create(
            amount=amount,
            **validated_data
        )

        return booking
