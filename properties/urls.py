
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('properties/', views.listings, name='listings'),
    path('properties/<int:pk>/', views.property_detail, name='property_detail'),
    path('locations/', views.locations, name='locations'),
    path('about/', views.about, name='about'),
    path('gallery/', views.gallery, name='gallery'),
    path('contact/', views.contact, name='contact'),
]
