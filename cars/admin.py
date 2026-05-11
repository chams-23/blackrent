from django.contrib import admin
from .models import User, Car, Reservation, Location

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'prenom', 'nom', 'is_staff')
    search_fields = ('username', 'email', 'prenom', 'nom')

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('modele', 'matricule', 'annee', 'statut', 'prix_journalier', 'en_vedette')
    list_filter = ('statut', 'en_vedette', 'carburant', 'categorie', 'transmission')
    search_fields = ('modele', 'matricule')

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('user', 'car', 'date_debut', 'date_fin', 'statut', 'prix_total')
    list_filter = ('statut', 'date_debut')
    search_fields = ('user__username', 'car__modele', 'cin')

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('nom_lieu', 'ville', 'actif')
    list_filter = ('actif', 'ville')
    search_fields = ('nom_lieu', 'ville')
