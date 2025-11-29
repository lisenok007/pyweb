from django.urls import path
from site_pro_file import views

urlpatterns = [
    path('siteprofile2/', views.pro_file, name = 'pro_file'),
]