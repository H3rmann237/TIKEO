from django import forms
from .models import Event
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["titre","description","categorie","date_debut","duree","lieu","capacite"]
        widgets = {
            "date_debut": forms.DateTimeInput(
                format = "%Y-%m-%dT%H:%M",
                attrs={"type": "datetime-local"},
            ),
            "description" : forms.Textarea(attrs={"rows":4})
        }
        labels = {"titre": "Titre de l'événement"}

class InscriptionForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields =UserCreationForm.Meta.fields + ("email","role")
