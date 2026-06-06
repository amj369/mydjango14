
from django.urls import path, include
from . import views
app_name = "biya"
urlpatterns = [
    path('', views.we, name='list'),
    path('<slug:slug>',views.we1, name='rtr'),
  
]