from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('vehicules/', views.liste_vehicules, name='liste_vehicules'),
    path('ajouter/', views.ajouter_vehicule, name='ajouter_vehicule'),
    path('supprimer/<int:id>/', views.supprimer_vehicule, name='supprimer_vehicule'),
]
