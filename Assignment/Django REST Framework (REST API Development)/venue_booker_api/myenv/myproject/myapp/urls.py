
from django.urls import path, include
from rest_framework.routers import DefaultRouter, SimpleRouter

from .views import (
    CityListView,
    VenueViewSet,
    VenueFeedViewSet,
    venue_weather,
    github_user,
    price_hint,
    create_enquiry,
)

router = DefaultRouter()
router.register('venues', VenueViewSet, basename='venue')

feed_router = SimpleRouter()
feed_router.register('feed', VenueFeedViewSet, basename='venue-feed')

urlpatterns = [
    path('cities/', CityListView.as_view(), name='city-list'),
    path('<str:version>/enquiries/', create_enquiry, name='create-enquiry'),
    path('<str:version>/', include(router.urls)),
    path('', include(feed_router.urls)),
    path('venue-weather/<int:venue_id>/', venue_weather, name='venue-weather'),
    path('github/<str:username>/', github_user, name='github-user'),
    path('price-hint/<int:venue_id>/', price_hint, name='price-hint'),
]
