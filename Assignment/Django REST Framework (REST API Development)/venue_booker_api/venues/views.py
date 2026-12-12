
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Venue
from .serializers import CitySerializer, VenueSerializer


class CityListView(APIView):

    def get(self, request):
        cities = [
            {
                "name": "Ahmedabad",
                "state": "Gujarat",
                "venue_count": 12
            },
            {
                "name": "Mumbai",
                "state": "Maharashtra",
                "venue_count": 25
            },
            {
                "name": "Jaipur",
                "state": "Rajasthan",
                "venue_count": 8
            },
            {
                "name": "Delhi",
                "state": "Delhi",
                "venue_count": 30
            },
            {
                "name": "Bengaluru",
                "state": "Karnataka",
                "venue_count": 18
            },
            {
                "name": "Pune",
                "state": "Maharashtra",
                "venue_count": 15
            }
        ]

        serializer = CitySerializer(cities, many=True)
        return Response(serializer.data)


class VenueListCreateView(APIView):

    serializer_class = VenueSerializer

    def get_serializer(self, *args, **kwargs):
        return self.serializer_class(*args, **kwargs)

    def get(self, request):
        venues = Venue.objects.all()
        serializer = self.get_serializer(venues, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def post(self, request):
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class VenueDetailView(APIView):

    serializer_class = VenueSerializer

    def get_serializer(self, *args, **kwargs):
        return self.serializer_class(*args, **kwargs)

    def get(self, request, pk):
        venue = get_object_or_404(Venue, pk=pk)
        serializer = self.get_serializer(venue)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def put(self, request, pk):
        venue = get_object_or_404(Venue, pk=pk)
        serializer = self.get_serializer(
            venue,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):
        venue = get_object_or_404(Venue, pk=pk)
        serializer = self.get_serializer(
            venue,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        venue = get_object_or_404(Venue, pk=pk)
        venue.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
