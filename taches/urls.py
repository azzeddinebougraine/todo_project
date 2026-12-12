from django.urls import path

from . import views

urlpatterns = [
    path("", views.liste_taches, name="liste_taches"),
    path("<int:pk>/basculer/", views.basculer_tache, name="basculer_tache"),
    path("<int:pk>/supprimer/", views.supprimer_tache, name="supprimer_tache"),
]
