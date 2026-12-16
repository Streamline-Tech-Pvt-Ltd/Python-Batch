from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('message/', views.display_message, name='message'),
    path('date/', views.date_view, name='date'),
    path('calculator/', views.calculator, name='calculator'),
    path('ifdemo/', views.if_demo, name='ifdemo'),
    path('fordemo/', views.for_demo, name='fordemo'),
    path('api-users/', views.call_rest_api, name='api-users'),
    path('userdata/', views.user_data, name='userdata'),
    path('api2/', views.call_rest_api2, name='api2'),
    path('loaduser/', views.load_user, name='loaduser'),
]