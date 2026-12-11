from django.shortcuts import render, redirect, get_object_or_404
from .models import Event,Inscription
from django.contrib import messages
from .forms import EventForm,InscriptionForm
from django.contrib.auth import login
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import transaction
from django.views.decorators.http import require_POST
import qrcode
import io
from django.http import HttpResponse

def inscription(request):
    if request.method == "POST":
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("events:event_list")
    else:
        form = InscriptionForm()
    return render(request,"authentification/inscription.html", {"form":form})

def accueil(request):
    prochains = (
        Event.objects.filter(date_debut__gte=timezone.now())
        .order_by("date_debut")[:4]
    )
    return render(request, "pages/accueil.html",{"prochain":prochains})

def event_list(request):
    events = Event.objects.all()
    context = {"events" : events}
    return render(
        request,
        "events/events_list.html",
        context
    )

@login_required
def event_create(request):
    if request.user.role != "organisateur":
        raise PermissionDenied
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organisateur = request.user
            event.save()
            messages.success(request,"Evenement créé.")
            return redirect("events:event_detail",pk=event.pk)
    else:
        form = EventForm()
    return render(request, "events/event_form.html", {"form": form, "mode": "create"})

@login_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk, organisateur = request.user)
    if request.method == "POST":
        event.delete()
        messages.success(request, "Evénement supprimé.")
        return redirect("events:my_events")
    return render(request,"events/event_confirm_delete.html",{"event": event},)

@login_required
def event_update(request, pk):
    event = get_object_or_404(Event, pk=pk, organisateur=request.user)
    if request.method == "POST":
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request,"Evenement modifié.")
            return redirect("events:event_detail", pk=event.pk)
    else:
        form = EventForm(instance=event)
    return render(request, "events/event_form.html", {"form": form, "mode": "update"})
    

@login_required
def mes_events(request):
    events = (
        Event.objects.filter(organisateur=request.user)
        .order_by("date_debut")
    )
    return render(request, "events/my_events.html", {"events": events}) 

def event_detail(request,pk):
    event = get_object_or_404(Event, pk=pk)
    deja_inscrit = (
        request.user.is_authenticated and event.inscriptions.filter(participant=request.user).exists()
    )
    return render(request, "events/event_detail.html",{"event": event, "deja_inscrit":deja_inscrit})

@login_required
def ticket_qr(request, matricule):
    inscription = get_object_or_404(Inscription, matricule=matricule, participant=request.user)
    img = qrcode.make(str(inscription.matricule))
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return HttpResponse(buffer.getvalue(), content_type="image/png")

@login_required
def my_tickets(request):
    inscriptions = (
        Inscription.objects.filter(participant=request.user).select_related("event").order_by("event__date_debut")
    )
    return render(request, "events/my_tickets.html",{"inscriptions":inscriptions})

@login_required
def ticket_detail(request,matricule):
    inscriptions = get_object_or_404(
        Inscription.objects.select_related("event","participant"),
        matricule = matricule,
        participant =request.user,
    )
    return render(request, "events/ticket_detail.html",{"inscription":inscriptions})

@login_required
@require_POST
def event_register(request,pk):
    if request.user.role != "participant":
        raise PermissionDenied
    with transaction.atomic():
        event = get_object_or_404(Event.objects.select_for_update(), pk=pk)
        if Inscription.objects.filter(participant=request.user, event=event).exists():
            messages.error(request,"Vous êtes déja inscrit à cet événement")
        elif event.places_restantes <= 0:
            messages.error(request,"Cet événement est complet")
        else:
            Inscription.objects.create(participant=request.user, event=event)
            messages.success(request,"Inscription terminé")
    return redirect("events:event_detail",pk=event.pk)