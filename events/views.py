from django.shortcuts import render, redirect
from .models import Event
from django.contrib import messages
from .forms import EventForm,InscriptionForm
from django.contrib.auth import login
from django.utils import timezone
# from django.contrib.auth.forms import EventForm, InscriptionForm


def Inscription(request):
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

def event_create(request):
    if request.method == "POST":
        form = EventForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Evenement créee.")
            return redirect("events:event_list")
    else:
        form = EventForm()
    return render(request, "events/event_form.html", {"form": form, "mode": "create"})

def event_list(request):
    events = Event.objects.all()
    context = {"events" : events}
    return render(
        request,
        "events/events_list.html",
        context
    )
