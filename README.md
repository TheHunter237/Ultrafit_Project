# ULTRAFIT CAMEROUN — Site d'inscription au Championnat Régional de Power Lifting

Site web responsive développé avec **Django**, pour la gestion des inscriptions
au championnat régional « Elite Continentale ».

## Fonctionnalités

- **Page d'accueil** : nom de l'organisation, slogan, logo, bouton d'inscription,
  bouton Espace Admin, statistiques en direct (nombre d'inscrits, catégories,
  régions), pied de page avec les contacts.
- **Page d'inscription** (4 sections) :
  1. Informations personnelles (nom, prénom, date/lieu de naissance, téléphone,
     catégorie de poids Hommes/Femmes)
  2. Région & lieu de résidence (les 10 régions du Cameroun, ville, club)
  3. Dossier médical (upload PDF, 5 Mo maximum, validé côté serveur)
  4. Consentement et validation (3 cases à cocher obligatoires)
- **Espace Admin** (un seul administrateur) :
  - Connexion par nom d'utilisateur / mot de passe
  - Liste des inscriptions avec recherche et filtres (région, catégorie)
  - Modification et suppression d'une fiche participant
  - Export de la liste au format CSV (compatible Excel)

Le site est **responsive** (Bootstrap 5) et s'adapte aux mobiles, tablettes et ordinateurs.

## Installation

```bash
# 1. Créer et activer un environnement virtuel
python -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Appliquer les migrations (création de la base de données)
python manage.py migrate

# 4. Créer le compte administrateur unique
python manage.py createsuperuser

# 5. Lancer le serveur de développement
python manage.py runserver
```

Le site est ensuite accessible sur : http://127.0.0.1:8000/

- Page d'accueil : `/`
- Formulaire d'inscription : `/inscription/`
- Connexion Espace Admin : `/espace-admin/login/`
- Tableau de bord Admin : `/espace-admin/`
- Export CSV : `/espace-admin/export/csv/`

L'interface d'administration technique native de Django reste disponible sur
`/django-admin/` avec le même compte, si besoin d'une gestion avancée.

## Structure du projet

```
ultrafit_project/
├── manage.py
├── requirements.txt
├── ultrafit_project/        # Réglages et routage global du projet
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py / asgi.py
└── concours/                 # Application principale
    ├── models.py             # Modèle Participant
    ├── forms.py               # Formulaire d'inscription + connexion admin
    ├── views.py                # Logique des pages
    ├── urls.py
    ├── admin.py
    ├── migrations/
    ├── templates/concours/    # Gabarits HTML (Bootstrap 5, responsive)
    └── static/concours/       # CSS personnalisé (branding ULTRAFIT)
```

## Notes techniques

- Base de données par défaut : **SQLite** (aucune configuration requise).
  Pour la production, remplacez `DATABASES` dans `settings.py` par
  PostgreSQL/MySQL.
- Les dossiers médicaux sont stockés dans `media/dossiers_medicaux/`.
- Avant une mise en production réelle : changez `SECRET_KEY`, passez
  `DEBUG = False`, renseignez `ALLOWED_HOSTS`, et configurez un serveur de
  fichiers statiques/médias (ex. WhiteNoise, Nginx, S3).
- Le numéro de téléphone est stocké en texte (et non en nombre) afin de
  préserver les zéros initiaux (ex. 6XXXXXXXX), conformément aux bonnes
  pratiques Django.
