from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import AbstractUser
from django.conf import settings
import uuid

# Create your models here.
class Utilisateur(AbstractUser):
    class Role(models.TextChoices):
        participant = "participant","Participant"
        organisateur = "organisateur","Organisateur"

    role = models.CharField(max_length=15,choices=Role.choices, default=Role.participant)
    bio = models.TextField(blank=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.username

class Event(models.Model):
    class Categorie(models.TextChoices):
        sport = "sport","sport"
        agriculture = "agriculture","agriculture"
        bussiness = "bussiness","bussiness"
        technologie = "technologie","technologie"

    organisateur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="events",
    )

    titre = models.CharField(max_length=200)
    description = models.TextField()

    categorie = models.CharField(max_length=20, choices=Categorie.choices, default=Categorie.sport)

    date_debut = models.DateTimeField()
    duree = models.PositiveIntegerField(help_text="Durée en jours")
    lieu = models.CharField(max_length=100)
    capacite = models.IntegerField(validators=[MinValueValidator(1)])


    class Meta:
        ordering = ["-date_debut"]

    def __str__(self):
        return self.titre

    @property
    def places_restantes(self):
        return self.capacite - self.inscriptions.count()

class Inscription(models.Model):
    participant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="inscriptions"
    )

    event = models.ForeignKey(
        Event,
        on_delete=models.CASCADE,
        related_name="inscriptions"
    )

    matricule = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    date_inscription = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["participant","event"], name="une_inscription_par_event")
        ]

    def __str__(self):
        return f"{self.participant} - {self.event}"