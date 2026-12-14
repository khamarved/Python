
from .permissions import IsOwnerOrReadOnly
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets, filters
from rest_framework.pagination import CursorPagination, LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .models import Venue
from .serializers import CitySerializer, VenueSerializer


class CityListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        cities = [
            {"name": "Ahmedabad", "state": "Gujarat", "venue_count": 12},
            {"name": "Mumbai", "state": "Maharashtra", "venue_count": 25},
            {"name": "Jaipur", "state": "Rajasthan", "venue_count": 8},
            {"name": "Delhi", "state": "Delhi", "venue_count": 30},
            {"name": "Bengaluru", "state": "Karnataka", "venue_count": 18},
            {"name": "Pune", "state": "Maharashtra", "venue_count": 15}
        ]

        serializer = CitySerializer(cities, many=True)
        return Response(serializer.data)


class VenueLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 5
    max_limit = 20


class VenueViewSet(viewsets.ModelViewSet):
    queryset = Venue.objects.all().order_by('id')
    serializer_class = VenueSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'city']
    ordering_fields = ['price_per_day', 'capacity', 'name']

    pagination_class = VenueLimitOffsetPagination

    def get_permissions(self):
        if self.action == 'destroy':
            return [IsAdminUser()]
        return [IsAuthenticated(), IsOwnerOrReadOnly()]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class VenueCursorPagination(CursorPagination):
    page_size = 4
    ordering = '-created_at'


class VenueFeedViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Venue.objects.all()
    serializer_class = VenueSerializer
    pagination_class = VenueCursorPagination
