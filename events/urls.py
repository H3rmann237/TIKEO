from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = "events"

urlpatterns = [
    path("",views.event_list, name="event_list"),
    path("inscription/", views.Inscription, name="inscription"),
    path("connexion/", auth_views.LoginView.as_view(template_name="events/connexion.html"), name="connexion"),
    path("deconnexion/", auth_views.LogoutView.as_view(), name="deconnexion"),
]