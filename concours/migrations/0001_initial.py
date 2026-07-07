import django.core.validators
import concours.models
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Participant',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('nom', models.CharField(max_length=100, verbose_name='Nom')),
                ('prenom', models.CharField(max_length=100, verbose_name='Prénom')),
                ('date_naissance', models.DateField(verbose_name='Date de naissance')),
                ('lieu_naissance', models.CharField(max_length=150, verbose_name='Lieu de naissance')),
                ('telephone', models.CharField(
                    max_length=20,
                    validators=[concours.models.telephone_validator],
                    verbose_name='Numéro de téléphone',
                )),
                ('categorie_poids', models.CharField(
                    choices=[
                        ('H_59', '-59 Kg (Hommes)'), ('H_66', '-66 Kg (Hommes)'),
                        ('H_74', '-74 Kg (Hommes)'), ('H_83', '-83 Kg (Hommes)'),
                        ('H_93', '-93 Kg (Hommes)'), ('H_105', '-105 Kg (Hommes)'),
                        ('H_105P', '+105 Kg (Hommes)'), ('F_47', '-47 Kg (Femmes)'),
                        ('F_52', '-52 Kg (Femmes)'), ('F_57', '-57 Kg (Femmes)'),
                        ('F_63', '-63 Kg (Femmes)'), ('F_72', '-72 Kg (Femmes)'),
                        ('F_84', '-84 Kg (Femmes)'), ('F_84P', '+84 Kg (Femmes)'),
                    ],
                    max_length=10, verbose_name='Catégorie de poids',
                )),
                ('region', models.CharField(
                    choices=[
                        ('ADAMAOUA', 'Adamaoua'), ('CENTRE', 'Centre'), ('EST', 'Est'),
                        ('EXTREME_NORD', 'Extrême-Nord'), ('LITTORAL', 'Littoral'),
                        ('NORD', 'Nord'), ('NORD_OUEST', 'Nord-Ouest'), ('OUEST', 'Ouest'),
                        ('SUD', 'Sud'), ('SUD_OUEST', 'Sud-Ouest'),
                    ],
                    max_length=20, verbose_name='Région',
                )),
                ('ville', models.CharField(max_length=150, verbose_name='Ville / Lieu de résidence')),
                ('club', models.CharField(blank=True, max_length=150, verbose_name="Club / Salle d'entraînement")),
                ('dossier_medical', models.FileField(
                    upload_to='dossiers_medicaux/%Y/%m/',
                    validators=[
                        django.core.validators.FileExtensionValidator(allowed_extensions=['pdf']),
                        concours.models.valider_taille_fichier,
                    ],
                    verbose_name='Dossier médical (PDF, < 5 Mo)',
                )),
                ('accepte_reglement', models.BooleanField(
                    default=False,
                    verbose_name="J'ai lu et j'accepte le règlement du Championnat Régional Elite Continentale",
                )),
                ('certifie_apte', models.BooleanField(
                    default=False,
                    verbose_name='Je certifie être apte médicalement à participer',
                )),
                ('accepte_donnees', models.BooleanField(
                    default=False,
                    verbose_name="J'accepte l'utilisation de mes données personnelles pour cette compétition",
                )),
                ('date_inscription', models.DateTimeField(auto_now_add=True, verbose_name='Inscrit le')),
            ],
            options={
                'verbose_name': 'Participant',
                'verbose_name_plural': 'Participants',
                'ordering': ['-date_inscription'],
            },
        ),
    ]
