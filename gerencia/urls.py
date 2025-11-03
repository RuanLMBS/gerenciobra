from django.urls import path
from . import views

urlpatterns = [
    path('gerencia/', views.gerencia , name='gerencia'),
]