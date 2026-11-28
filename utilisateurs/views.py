from django.shortcuts import render, redirect, get_object_or_404
from .models import Utilisateur
from .forms import UtilisateurForm

def accueil(request):
    utilisateurs = Utilisateur.objects.order_by("nom")
    return render(request, "utilisateurs/accueil.html", {"utilisateurs": utilisateurs})

def detail(request, pk):
    u = get_object_or_404(Utilisateur, pk=pk)
    return render(request, "utilisateurs/detail.html", {"u": u})

def ajouter(request):
    if request.method == "POST":
        form = UtilisateurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("accueil")
    else:
            form = UtilisateurForm()
    return render(request, "utilisateurs/formulaire.html", {"form": form, "titre": "Ajouter"})

def modifier(request, pk):
    u = get_object_or_404(Utilisateur, pk=pk)
    if request.method == "POST":
        form = UtilisateurForm(request.POST, instance=u)
        if form.is_valid():
            form.save()
            return redirect("accueil")
    else:
        form = UtilisateurForm(instance=u)
    return render(request, "utilisateurs/formulaire.html", {"form": form, "titre": "Modifier"})

def supprimer(request, pk):
    u = get_object_or_404(Utilisateur, pk=pk)
    if request.method == "POST":
        u.delete()
        return redirect("accueil")
    return render(request, "utilisateurs/supprimer.html", {"u": u})