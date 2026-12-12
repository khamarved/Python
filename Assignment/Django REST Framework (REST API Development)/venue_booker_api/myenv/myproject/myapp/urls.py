
from django.urls import path, include
from rest_framework.routers import DefaultRouter, SimpleRouter

from .views import (
    CityListView,
    VenueViewSet,
    VenueFeedViewSet
)

router = DefaultRouter()
router.register('venues', VenueViewSet, basename='venue')

feed_router = SimpleRouter()
feed_router.register('feed', VenueFeedViewSet, basename='venue-feed')

urlpatterns = [
    path('cities/', CityListView.as_view(), name='city-list'),
    path('', include(router.urls)),
    path('', include(feed_router.urls)),
]
