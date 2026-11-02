from django.urls import path, include
from home import views

urlpatterns = [
    path('home/', views.home, name='home'),
    
    #path('command/',views.command, name='command'),
]