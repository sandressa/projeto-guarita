
from django.urls import path
from . import views

urlpatterns = [
    path('historico/', views.historico_acesso, name='historico_acesso'),
]
