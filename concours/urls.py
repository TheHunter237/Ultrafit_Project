from django.urls import path

from . import views

app_name = 'concours'

urlpatterns = [
    path('', views.home, name='home'),
    path('inscription/', views.inscription, name='inscription'),
    path('inscription/merci/', views.inscription_succes, name='inscription_succes'),

    path('espace-admin/login/', views.admin_login, name='admin_login'),
    path('espace-admin/logout/', views.admin_logout, name='admin_logout'),
    path('espace-admin/', views.admin_dashboard, name='admin_dashboard'),
    path('espace-admin/participant/<int:pk>/modifier/', views.participant_modifier, name='participant_modifier'),
    path('espace-admin/participant/<int:pk>/supprimer/', views.participant_supprimer, name='participant_supprimer'),
    path('espace-admin/export/csv/', views.export_csv, name='export_csv'),
]
