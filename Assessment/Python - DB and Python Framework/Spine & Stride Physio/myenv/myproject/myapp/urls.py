
from django.urls import path
from myapp import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('index/', views.index, name='index'),
    path('department_details', views.department_details, name='department_details'),
    path('faq', views.faq, name='faq'),
    path('gallery', views.gallery, name='gallery'),
    path('privacy', views.privacy, name='privacy'),
    path('service_details', views.service_details, name='service_details'),
    path('services', views.services, name='services'),
    path('starter_page', views.starter_page, name='starter_page'),
    path('terms', views.terms, name='terms'),
    path('book/', views.book, name='book'),
    path('', views.index, name='home'),
    path('search/', views.search, name='search'),
    path('stats/', views.stats, name='stats'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('services/add/', views.service_add, name='service_add'),
    path('services/<int:pk>/edit/', views.service_edit, name='service_edit'),
    path('services/<int:pk>/delete/', views.service_delete, name='service_delete'),
    path('staff/', views.staff, name='staff'),
    path('staff/<int:pk>/status/', views.update_booking_status, name='update_booking_status'),
    path('signup/', views.user_signup, name='signup'),
]
