from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Event,Utilisateur,Inscription

# Register your models here.

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("titre","description","organisateur","categorie","date_debut",)
    list_filter = ("categorie","date_debut",)
    search_fields = ("title","lieu",)
    
@admin.register(Utilisateur)
class UtilisateurAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Détails du compte",{"fields":("role","bio")}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("Détails du compte",{"fields":("email","role","bio")}),)
    list_display = ("username","email","role","is_active",)
    list_filter = ("role","is_active",)

@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ("participant","event","matricule","date_inscription",)
    list_filter = ("event",)
