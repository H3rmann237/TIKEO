from django.urls import path
from . import views
from django.contrib.auth.views import (LoginView,LogoutView)

app_name = "events"

urlpatterns = [
    path("",views.accueil, name="accueil"),

    path("evenements/",views.event_list, name="event_list"),
    
    path("inscription/", views.inscription, name="inscription"),
    path("connexion/", LoginView.as_view(template_name="authentification/connexion.html"), name="connexion"),
    path("deconnexion/", LogoutView.as_view(), name="deconnexion"),

    path("<int:pk>/",views.event_detail, name="event_detail"),
    path("nouvelle/",views.event_create, name="event_create"),
    path("<int:pk>/modifier/",views.event_update, name="event_update"),
    path("<int:pk>/supprimer/",views.event_delete, name="event_delete"),
    path("mes-evenements/",views.mes_events, name="my_events"),

    path("<int:pk>/inscription/",views.event_register, name="event_register"),

    path("billets/",views.my_tickets, name="my_tickets"),
    path("billets/<uuid:matricule>/",views.ticket_detail, name="ticket_detail"),
    path("billets/<uuid:matricule>/qr.png",views.ticket_qr, name="ticket_qr"),

]