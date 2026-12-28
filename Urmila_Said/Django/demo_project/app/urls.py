
from django.urls import path

from . import views

urlpatterns = [
    path('display_message/',views.display_message),
    path('Home/',views.Home),
    
    
]