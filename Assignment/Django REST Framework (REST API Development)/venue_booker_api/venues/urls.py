
from django.urls import path
from .views import (
    CityListView,
    VenueListCreateView,
    VenueDetailView
)

urlpatterns = [
    path('cities/', CityListView.as_view(), name='city-list'),
    path('venues/', VenueListCreateView.as_view(), name='venue-list'),
    path('venues/<int:pk>/', VenueDetailView.as_view(), name='venue-detail'),
]
