from django.urls import path
from . import views
from django.contrib.auth.views import (LoginView,LogoutView)

app_name = "events"

urlpatterns = [
    path("",views.accueil, name="accueil"),

    path("evenements/",views.event_list, name="event_list"),
    
    path("inscription/", views.Inscription, name="inscription"),
    path("connexion/", LoginView.as_view(template_name="authentification/connexion.html"), name="connexion"),
    path("deconnexion/", LogoutView.as_view(), name="deconnexion"),
]