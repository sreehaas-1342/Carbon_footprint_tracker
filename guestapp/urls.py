from django.contrib import admin
from django.urls import path, include
from .import views

urlpatterns = [
        path('get_guestpage/', views.get_guestpage, name="get_guestpage")
]