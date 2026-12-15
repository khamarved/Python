
from django.conf import settings
from django.core.mail import send_mail
from twilio.rest import Client
from django.shortcuts import get_object_or_404
import requests

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import viewsets, filters
from rest_framework.pagination import CursorPagination, LimitOffsetPagination
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .permissions import IsOwnerOrReadOnly
from .models import Venue
from .serializers import CitySerializer, VenueSerializer, EnquirySerializer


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


# Weather API
@api_view(['GET'])
def venue_weather(request, venue_id):
    venue = get_object_or_404(Venue, id=venue_id)

    try:
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={
                "q": venue.city,
                "appid": settings.OPENWEATHER_API_KEY,
                "units": "metric"
            },
            timeout=5
        )

        if response.status_code == 404:
            return Response({"detail": "City not found"}, status=404)

        if response.status_code != 200:
            return Response(
                {"detail": "Weather service unavailable"},
                status=503
            )

        data = response.json()
        condition = data["weather"][0]["main"]
        temp_c = data["main"]["temp"]

        outdoor_ok = not (
            venue.is_outdoor and
            condition in ["Rain", "Drizzle", "Thunderstorm"]
        )

        return Response({
            "venue": venue.name,
            "city": venue.city,
            "temp_c": temp_c,
            "condition": condition,
            "outdoor_ok": outdoor_ok
        })

    except requests.exceptions.RequestException:
        return Response(
            {"detail": "Weather service unavailable"},
            status=503
        )


# GitHub API
@api_view(['GET'])
def github_user(request, username):
    try:
        response = requests.get(
            f"https://api.github.com/users/{username}",
            timeout=5
        )

        if response.status_code == 404:
            return Response(
                {"detail": "GitHub user not found"},
                status=404
            )

        if response.status_code != 200:
            return Response(
                {"detail": "GitHub service unavailable"},
                status=503
            )

        data = response.json()

        return Response({
            "login": data["login"],
            "public_repos": data["public_repos"],
            "followers": data["followers"]
        })

    except requests.exceptions.RequestException:
        return Response(
            {"detail": "GitHub service unavailable"},
            status=503
        )


# Price Hint API
@api_view(['GET'])
def price_hint(request, venue_id):
    venue = get_object_or_404(Venue, id=venue_id)

    try:
        response = requests.post(
            "http://127.0.0.1:8001/price-hint",
            json={
                "capacity": venue.capacity,
                "is_outdoor": venue.is_outdoor
            },
            timeout=5
        )

        response.raise_for_status()
        suggested_price = response.json()["suggested_price"]

    except (requests.exceptions.RequestException, ValueError, KeyError):
        return Response(
            {"detail": "Price service unavailable"},
            status=503
        )

    current_price = float(venue.price_per_day)

    return Response({
        "venue": venue.name,
        "current_price": current_price,
        "suggested_price": suggested_price,
        "difference": round(suggested_price - current_price, 2)
    })


# Enquiry API - Module 6
@api_view(['POST'])
@permission_classes([AllowAny])
def create_enquiry(request, version):
    serializer = EnquirySerializer(data=request.data)

    if serializer.is_valid():
        data = serializer.validated_data
        venue = get_object_or_404(Venue, id=data['venue_id'])

        # Send confirmation email
        send_mail(
            subject='Venue Enquiry Confirmation',
            message=f"Your enquiry for {venue.name} has been received.",
            from_email=None,
            recipient_list=[data['email']],
        )

        # Send SMS using Twilio
        try:
            client = Client(
                settings.TWILIO_ACCOUNT_SID,
                settings.TWILIO_AUTH_TOKEN
            )

            client.messages.create(
                body=f"Your enquiry for {venue.name} has been received.",
                from_=settings.TWILIO_PHONE_NUMBER,
                to=data['phone']
            )

        except Exception as e:
            print(f"Twilio SMS failed: {e}")

        return Response(
            {
                "success": True,
                "message": "Enquiry received"
            },
            status=201
        )

    return Response(serializer.errors, status=400)
