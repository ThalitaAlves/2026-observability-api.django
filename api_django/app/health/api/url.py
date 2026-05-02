from django.urls import path
from .view import health_check

urlpatterns = [
    path('health/', health_check),
]