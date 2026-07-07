from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator, RegexValidator
from django.db import models

# ---------------------------------------------------------------------------
# Listes de choix (Cameroun)
# ---------------------------------------------------------------------------

REGIONS = [
    ('ADAMAOUA', 'Adamaoua'),
    ('CENTRE', 'Centre'),
    ('EST', 'Est'),
    ('EXTREME_NORD', 'Extrême-Nord'),
    ('LITTORAL', 'Littoral'),
    ('NORD', 'Nord'),
    ('NORD_OUEST', 'Nord-Ouest'),
    ('OUEST', 'Ouest'),
    ('SUD', 'Sud'),
    ('SUD_OUEST', 'Sud-Ouest'),
]

CATEGORIES_POIDS = [
    ('H_59', '-59 Kg (Hommes)'),
    ('H_66', '-66 Kg (Hommes)'),
    ('H_74', '-74 Kg (Hommes)'),
    ('H_83', '-83 Kg (Hommes)'),
    ('H_93', '-93 Kg (Hommes)'),
    ('H_105', '-105 Kg (Hommes)'),
    ('H_105P', '+105 Kg (Hommes)'),
    ('F_47', '-47 Kg (Femmes)'),
    ('F_52', '-52 Kg (Femmes)'),
    ('F_57', '-57 Kg (Femmes)'),
    ('F_63', '-63 Kg (Femmes)'),
    ('F_72', '-72 Kg (Femmes)'),
    ('F_84', '-84 Kg (Femmes)'),
    ('F_84P', '+84 Kg (Femmes)'),
]

MAX_TAILLE_DOSSIER_MEDICAL = 5 * 1024 * 1024  # 5 Mo

telephone_validator = RegexValidator(
    regex=r'^\+?\d{8,15}$',
    message="Entrez un numéro de téléphone valide (8 à 15 chiffres, indicatif optionnel).",
)


def valider_taille_fichier(fichier):
    if fichier.size > MAX_TAILLE_DOSSIER_MEDICAL:
        raise ValidationError("Le dossier médical ne doit pas dépasser 5 Mo.")


class Participant(models.Model):
    # --- Section 1 : Informations personnelles ---
    nom = models.CharField("Nom", max_length=100)
    prenom = models.CharField("Prénom", max_length=100)
    date_naissance = models.DateField("Date de naissance")
    lieu_naissance = models.CharField("Lieu de naissance", max_length=150)
    telephone = models.CharField(
        "Numéro de téléphone", max_length=20, validators=[telephone_validator]
    )
    categorie_poids = models.CharField(
        "Catégorie de poids", max_length=10, choices=CATEGORIES_POIDS
    )

    # --- Section 2 : Région & lieu de résidence ---
    region = models.CharField("Région", max_length=20, choices=REGIONS)
    ville = models.CharField("Ville / Lieu de résidence", max_length=150)
    club = models.CharField("Club / Salle d'entraînement", max_length=150, blank=True)

    # --- Section 3 : Dossier médical ---
    dossier_medical = models.FileField(
        "Dossier médical (PDF, < 5 Mo)",
        upload_to='dossiers_medicaux/%Y/%m/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf']), valider_taille_fichier],
    )

    # --- Section 4 : Consentement et validation ---
    accepte_reglement = models.BooleanField(
        "J'ai lu et j'accepte le règlement du Championnat Régional Elite Continentale",
        default=False,
    )
    certifie_apte = models.BooleanField(
        "Je certifie être apte médicalement à participer", default=False
    )
    accepte_donnees = models.BooleanField(
        "J'accepte l'utilisation de mes données personnelles pour cette compétition",
        default=False,
    )

    date_inscription = models.DateTimeField("Inscrit le", auto_now_add=True)

    class Meta:
        verbose_name = "Participant"
        verbose_name_plural = "Participants"
        ordering = ['-date_inscription']

    def __str__(self):
        return f"{self.prenom} {self.nom} ({self.get_categorie_poids_display()})"

    @property
    def genre(self):
        return "Hommes" if self.categorie_poids.startswith('H_') else "Femmes"
