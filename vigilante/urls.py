from django.urls import path
from . import views

urlpatterns = [
    path('', views.painel_vigilante, name='painel_vigilante'),
]