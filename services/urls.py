from django.urls import path
from .views import services_list

urlpatterns = [
    path('services/', services_list, name='services'),
]
