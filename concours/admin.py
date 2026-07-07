from django.contrib import admin

from .models import Participant


@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'categorie_poids', 'region', 'ville', 'date_inscription')
    list_filter = ('region', 'categorie_poids')
    search_fields = ('nom', 'prenom', 'ville', 'club')
