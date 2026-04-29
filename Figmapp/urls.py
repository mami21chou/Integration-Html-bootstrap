from django.urls import path
from . import views

urlpatterns = [
    path('',views.entrepot, name='entrepot'),
    path('accueil/', views.accueil, name='accueil'),
    path('home/',views.home, name='home'),
    path('commande/', views.commande, name='commande'),
    path('formulaire/',views.formulaire, name='formulaire'),
    path('neworder/', views.neworder, name='neworder'),
    path('code/', views.code, name='code'),
]
