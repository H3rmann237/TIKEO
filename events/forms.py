from django import forms
from .models import Event
from django.contrib.auth.models import AbstractUser

class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = ["titre","description","categorie","date_debut","duree","lieu","capacite"]
