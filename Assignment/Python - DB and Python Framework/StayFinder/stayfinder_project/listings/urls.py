
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('pgs/', views.pg_list, name='pg_list'),
    path('pgs/<int:pk>/', views.pg_detail, name='pg_detail'),
    path('visit/', views.visit_request, name='visit_request'),
    path('pgs/add/', views.add_pg, name='add_pg'),
    path('localities/add/', views.add_locality, name='add_locality'),
    path('pgs/<int:pk>/edit/', views.edit_pg, name='edit_pg'),
    path('pgs/<int:pk>/delete/', views.delete_pg, name='delete_pg'),
    path('pgs/<int:pk>/beds/', views.update_beds, name='update_beds'),
    path('search/', views.pg_search, name='pg_search'),
    path('stats/', views.pg_stats, name='pg_stats'),
    path('localities/', views.locality_overview, name='locality_overview'),
]
