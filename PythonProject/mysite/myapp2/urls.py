from django.urls import path
from myapp2 import views

urlpatterns = [
    path('home/', views.home_page, name = 'home_page'),
    path('store/', views.store_page, name = 'store_page'),
    path('user/<str:username>/', views.user_profile, name = 'user_profile'),
    path('math/<int:number1>/<int:number2>/', views.calculate_sum, name = 'calculate_sum'),
    path('hello/<str:username>/<str:city>/', views.hello_text, name = 'hello_text'),
    path('number/<int:number>/', views.what_number, name = 'what_number'),
    path('height/<str:text>/', views.height_text, name = 'height_text'),
    path('profile/<str:username>/', views.profile, name = 'profile'),
    path('file/', views.numbers, name = 'numbers'),
    path('file_username/', views.username, name = 'username'),
    path('list/', views.list, name = 'list'),
    path('inout/', views.link, name = 'link'),
    path('whichx/', views.x, name = 'x'),
    path('thermometer_online/', views.thermometer, name = 'thermometer'),
]