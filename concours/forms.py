from django import forms
from django.contrib.auth.forms import AuthenticationForm

from .models import Participant


class ParticipantForm(forms.ModelForm):
    accepte_reglement = forms.BooleanField(
        label=Participant._meta.get_field('accepte_reglement').verbose_name,
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        error_messages={'required': "Vous devez accepter le règlement pour vous inscrire."},
    )
    certifie_apte = forms.BooleanField(
        label=Participant._meta.get_field('certifie_apte').verbose_name,
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        error_messages={'required': "Vous devez certifier être apte médicalement."},
    )
    accepte_donnees = forms.BooleanField(
        label=Participant._meta.get_field('accepte_donnees').verbose_name,
        required=True,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        error_messages={'required': "Vous devez accepter l'utilisation de vos données."},
    )

    class Meta:
        model = Participant
        fields = [
            'nom', 'prenom', 'date_naissance', 'lieu_naissance', 'telephone',
            'categorie_poids',
            'region', 'ville', 'club',
            'dossier_medical',
            'accepte_reglement', 'certifie_apte', 'accepte_donnees',
        ]
        widgets = {
            'date_naissance': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenom': forms.TextInput(attrs={'class': 'form-control'}),
            'lieu_naissance': forms.TextInput(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: 6XXXXXXXX'}),
            'categorie_poids': forms.Select(attrs={'class': 'form-select'}),
            'region': forms.Select(attrs={'class': 'form-select'}),
            'ville': forms.TextInput(attrs={'class': 'form-control'}),
            'club': forms.TextInput(attrs={'class': 'form-control'}),
            'dossier_medical': forms.ClearableFileInput(attrs={'class': 'form-control', 'accept': 'application/pdf'}),
        }

    def clean_dossier_medical(self):
        fichier = self.cleaned_data.get('dossier_medical')
        if fichier:
            if not fichier.name.lower().endswith('.pdf'):
                raise forms.ValidationError("Le dossier médical doit être un fichier PDF.")
            if fichier.size > 5 * 1024 * 1024:
                raise forms.ValidationError("Le dossier médical ne doit pas dépasser 5 Mo.")
        return fichier


class AdminLoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Nom d'utilisateur",
        widget=forms.TextInput(attrs={'class': 'form-control', 'autofocus': True}),
    )
    password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
    )
