from django.urls import path

from . import views


urlpatterns = [
    path('display_message/',views.display_message),
    path('Home/',views.Home),
    path('date/',views.date),
    path('calculator/',views.calculator),
    path('ifdemo/',views.ifdemo),
    path('fordemo/',views.fordemo),
    path('user_Data/',views.user_Data),
    path('user_data1/',views.user_data1),
    path('Load_users/',views.Load_users),

]

