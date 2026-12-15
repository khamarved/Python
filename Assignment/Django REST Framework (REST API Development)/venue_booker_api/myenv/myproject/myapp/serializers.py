from decimal import Decimal, ROUND_HALF_UP
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Venue


class CitySerializer(serializers.Serializer):
    name = serializers.CharField()
    state = serializers.CharField()
    venue_count = serializers.IntegerField(min_value=0)


class OrganiserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']


class VenueSerializer(serializers.ModelSerializer):
    price_per_guest = serializers.SerializerMethodField()

    class Meta:
        model = Venue
        fields = '__all__'
        read_only_fields = ['owner']

    def get_fields(self):
        fields = super().get_fields()

        request = self.context.get('request')

        if not request or request.version != 'v2':
            fields.pop('price_per_guest', None)

        return fields

    def get_price_per_guest(self, obj):
        if not obj.capacity:
            return Decimal('0.00')

        return (obj.price_per_day / obj.capacity).quantize(
            Decimal('0.01'),
            rounding=ROUND_HALF_UP
        )

    def validate_capacity(self, value):
        if value < 10:
            raise serializers.ValidationError(
                "Capacity must be at least 10."
            )
        return value

    def validate_price_per_day(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price per day must be greater than 0."
            )
        return value


class EnquirySerializer(serializers.Serializer):
    venue_id = serializers.IntegerField()
    name = serializers.CharField(max_length=100)
    email = serializers.EmailField()
    phone = serializers.CharField(max_length=15)
    event_date = serializers.DateField()

    def validate_venue_id(self, value):
        if not Venue.objects.filter(id=value).exists():
            raise serializers.ValidationError(
                "Venue does not exist."
            )
        return value
