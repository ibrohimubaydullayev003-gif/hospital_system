from django.urls import path
from .views import home, services

urlpatterns = [
    path('', home),
    path('info/', services),
]