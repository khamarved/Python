
from django.shortcuts import render
from django.db.models import Sum, Count

from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAdminUser
from rest_framework.filters import OrderingFilter
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Slot, Booking
from .serializers import SlotSerializer, BookingSerializer
from .pagination import SlotPagination


class SlotViewSet(viewsets.ModelViewSet):

    serializer_class = SlotSerializer
    pagination_class = SlotPagination
    filter_backends = [OrderingFilter]
    ordering_fields = ['seats', 'date']
    ordering = ['date', 'id']

    def get_queryset(self):
        queryset = Slot.objects.all().order_by('date', 'id')

        slot_type = self.request.query_params.get('type')

        if slot_type:
            queryset = queryset.filter(type=slot_type)

        return queryset

    def get_permissions(self):

        if self.action in ['list', 'retrieve']:
            return [AllowAny()]

        return [IsAdminUser()]


class BookingViewSet(viewsets.ModelViewSet):

    queryset = Booking.objects.all().order_by('id')
    serializer_class = BookingSerializer

    def get_permissions(self):

        if self.action == 'create':
            return [AllowAny()]

        return [IsAdminUser()]


class SummaryAPIView(APIView):

    permission_classes = [IsAdminUser]

    def get(self, request):

        total_data = Booking.objects.filter(
            status='booked'
        ).aggregate(
            total=Sum('amount')
        )

        total = total_data['total'] or 0

        by_type = []

        for vaccine_type in [1, 2, 3]:

            data = Booking.objects.filter(
                status='booked',
                slot__type=vaccine_type
            ).aggregate(
                bookings=Count('id'),
                revenue=Sum('amount')
            )

            by_type.append({
                'type': vaccine_type,
                'bookings': data['bookings'],
                'revenue': data['revenue'] or 0
            })

        return Response({
            'total': total,
            'by_type': by_type
        })
