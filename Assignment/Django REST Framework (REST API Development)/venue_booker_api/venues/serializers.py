from rest_framework import serializers
from django.contrib.auth.models import User


class CitySerializer(serializers.Serializer):
    name = serializers.CharField()
    state = serializers.CharField()
    venue_count = serializers.IntegerField(min_value=0)


# First version: Plain Serializer
class OrganiserSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    username = serializers.CharField()


# Final version: ModelSerializer
class OrganiserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']