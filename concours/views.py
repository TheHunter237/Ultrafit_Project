import csv

from django.contrib import messages
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AdminLoginForm, ParticipantForm
from .models import CATEGORIES_POIDS, REGIONS, Participant


# ---------------------------------------------------------------------------
# Page d'accueil
# ---------------------------------------------------------------------------

def home(request):
    total_inscrits = Participant.objects.count()
    nb_categories = Participant.objects.values('categorie_poids').distinct().count()
    nb_regions = Participant.objects.values('region').distinct().count()

    context = {
        'total_inscrits': total_inscrits,
        'nb_categories': nb_categories,
        'nb_regions': nb_regions,
    }
    return render(request, 'concours/home.html', context)


# ---------------------------------------------------------------------------
# Inscription
# ---------------------------------------------------------------------------

def inscription(request):
    if request.method == 'POST':
        form = ParticipantForm(request.POST, request.FILES)
        if form.is_valid():
            participant = form.save()
            messages.success(
                request,
                f"Merci {participant.prenom} {participant.nom}, votre inscription a bien été enregistrée !",
            )
            return redirect('concours:inscription_succes')
    else:
        form = ParticipantForm()
    return render(request, 'concours/inscription.html', {'form': form})


def inscription_succes(request):
    return render(request, 'concours/inscription_success.html')


# ---------------------------------------------------------------------------
# Espace admin (un seul administrateur)
# ---------------------------------------------------------------------------

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('concours:admin_dashboard')

    if request.method == 'POST':
        form = AdminLoginForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('concours:admin_dashboard')
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe incorrect.")
    else:
        form = AdminLoginForm(request)
    return render(request, 'concours/admin_login.html', {'form': form})


@login_required(login_url='concours:admin_login')
def admin_logout(request):
    auth_logout(request)
    messages.info(request, "Vous avez été déconnecté de l'espace admin.")
    return redirect('concours:home')


@login_required(login_url='concours:admin_login')
def admin_dashboard(request):
    participants = Participant.objects.all()

    recherche = request.GET.get('q', '').strip()
    region_filtre = request.GET.get('region', '')
    categorie_filtre = request.GET.get('categorie', '')

    if recherche:
        from django.db.models import Q
        participants = participants.filter(
            Q(nom__icontains=recherche) | Q(prenom__icontains=recherche) | Q(ville__icontains=recherche)
        )
    if region_filtre:
        participants = participants.filter(region=region_filtre)
    if categorie_filtre:
        participants = participants.filter(categorie_poids=categorie_filtre)

    context = {
        'participants': participants,
        'total': participants.count(),
        'regions': REGIONS,
        'categories': CATEGORIES_POIDS,
        'recherche': recherche,
        'region_filtre': region_filtre,
        'categorie_filtre': categorie_filtre,
    }
    return render(request, 'concours/admin_dashboard.html', context)


@login_required(login_url='concours:admin_login')
def participant_modifier(request, pk):
    participant = get_object_or_404(Participant, pk=pk)
    if request.method == 'POST':
        form = ParticipantForm(request.POST, request.FILES, instance=participant)
        if form.is_valid():
            form.save()
            messages.success(request, "Fiche du participant mise à jour avec succès.")
            return redirect('concours:admin_dashboard')
    else:
        form = ParticipantForm(instance=participant)
    return render(request, 'concours/participant_modifier.html', {'form': form, 'participant': participant})


@login_required(login_url='concours:admin_login')
def participant_supprimer(request, pk):
    participant = get_object_or_404(Participant, pk=pk)
    if request.method == 'POST':
        participant.delete()
        messages.success(request, "Participant supprimé.")
        return redirect('concours:admin_dashboard')
    return render(request, 'concours/participant_confirmer_suppression.html', {'participant': participant})


@login_required(login_url='concours:admin_login')
def export_csv(request):
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="inscriptions_ultrafit.csv"'
    response.write('\ufeff')  # BOM pour un bon affichage des accents dans Excel

    writer = csv.writer(response)
    writer.writerow([
        'Nom', 'Prénom', 'Date de naissance', 'Lieu de naissance', 'Téléphone',
        'Catégorie de poids', 'Région', 'Ville', 'Club',
        'Règlement accepté', 'Certificat aptitude', 'Consentement données',
        'Date inscription',
    ])
    for p in Participant.objects.all():
        writer.writerow([
            p.nom, p.prenom, p.date_naissance, p.lieu_naissance, p.telephone,
            p.get_categorie_poids_display(), p.get_region_display(), p.ville, p.club,
            'Oui' if p.accepte_reglement else 'Non',
            'Oui' if p.certifie_apte else 'Non',
            'Oui' if p.accepte_donnees else 'Non',
            p.date_inscription.strftime('%d/%m/%Y %H:%M'),
        ])
    return response
