from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Car, Location, Reservation

class UserRegistrationForm(UserCreationForm):
    prenom = forms.CharField(max_length=100, label="Prénom", widget=forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Votre prénom'}))
    nom = forms.CharField(max_length=100, label="Nom", widget=forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Votre nom'}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Votre email'}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('prenom', 'nom', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.prenom = self.cleaned_data["prenom"]
        user.nom = self.cleaned_data["nom"]
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = '__all__'
        widgets = {
            'modele': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Modèle (ex: Porsche 911)'}),
            'matricule': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Matricule'}),
            'kilometrage': forms.NumberInput(attrs={'class': 'form-control bg-light'}),
            'options': forms.Textarea(attrs={'class': 'form-control bg-light', 'rows': 3}),
            'annee': forms.NumberInput(attrs={'class': 'form-control bg-light'}),
            'statut': forms.Select(choices=[('disponible', 'Disponible'), ('loue', 'Loué'), ('maintenance', 'Maintenance')], attrs={'class': 'form-select bg-light'}),
            'image_url': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'URL de l\'image'}),
            'image': forms.FileInput(attrs={'class': 'form-control bg-light'}),
            'prix_journalier': forms.NumberInput(attrs={'class': 'form-control bg-light'}),
            'offre_speciale': forms.TextInput(attrs={'class': 'form-control bg-light'}),
            'en_vedette': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'carburant': forms.TextInput(attrs={'class': 'form-control bg-light'}),
            'categorie': forms.TextInput(attrs={'class': 'form-control bg-light'}),
            'transmission': forms.TextInput(attrs={'class': 'form-control bg-light'}),
        }

class LocationForm(forms.ModelForm):
    # ... (existing code)
    class Meta:
        model = Location
        fields = '__all__'
        widgets = {
            'nom_lieu': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Nom du lieu'}),
            'ville': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Ville'}),
            'adresse': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Adresse'}),
            'actif': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

MOROCCO_LOCATIONS = [
    ('', 'Sélectionnez un lieu'),
    ('Casablanca - Aéroport Mohammed V (CMN)', 'Casablanca - Aéroport Mohammed V (CMN)'),
    ('Casablanca - Centre Ville', 'Casablanca - Centre Ville'),
    ('Rabat - Aéroport Salé (RBA)', 'Rabat - Aéroport Salé (RBA)'),
    ('Rabat - Centre Ville', 'Rabat - Centre Ville'),
    ('Marrakech - Aéroport Ménara (RAK)', 'Marrakech - Aéroport Ménara (RAK)'),
    ('Marrakech - Guéliz', 'Marrakech - Guéliz'),
    ('Tanger - Aéroport Ibn Battouta (TNG)', 'Tanger - Aéroport Ibn Battouta (TNG)'),
    ('Tanger - Port Ville', 'Tanger - Port Ville'),
    ('Agadir - Aéroport Al Massira (AGA)', 'Agadir - Aéroport Al Massira (AGA)'),
    ('Agadir - Centre Ville', 'Agadir - Centre Ville'),
    ('Fès - Aéroport Saïss (FEZ)', 'Fès - Aéroport Saïss (FEZ)'),
    ('Fès - Centre Ville', 'Fès - Centre Ville'),
]

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['date_debut', 'date_fin', 'lieu_prise', 'lieu_retour', 'telephone', 'cin']
        widgets = {
            'date_debut': forms.DateInput(attrs={'class': 'form-control bg-light', 'type': 'date'}),
            'date_fin': forms.DateInput(attrs={'class': 'form-control bg-light', 'type': 'date'}),
            'lieu_prise': forms.Select(choices=MOROCCO_LOCATIONS, attrs={'class': 'form-select bg-light'}),
            'lieu_retour': forms.Select(choices=MOROCCO_LOCATIONS, attrs={'class': 'form-select bg-light'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': '+212 ...'}),
            'cin': forms.TextInput(attrs={'class': 'form-control bg-light', 'placeholder': 'Votre CIN'}),
        }
