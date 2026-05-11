from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    prenom = models.CharField(max_length=100)
    nom = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    REQUIRED_FIELDS = ['prenom', 'nom', 'email']

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Car(models.Model):
    modele = models.CharField(max_length=100)
    matricule = models.CharField(max_length=50, unique=True)
    kilometrage = models.IntegerField(default=0)
    options = models.TextField(null=True, blank=True)
    annee = models.IntegerField()
    statut = models.CharField(max_length=30, default='disponible')
    image_url = models.CharField(max_length=255, null=True, blank=True)
    image = models.ImageField(upload_to='cars/', null=True, blank=True)
    prix_journalier = models.DecimalField(max_digits=10, decimal_places=2)
    offre_speciale = models.CharField(max_length=50, null=True, blank=True)
    en_vedette = models.BooleanField(default=False)
    carburant = models.CharField(max_length=30)
    categorie = models.CharField(max_length=30)
    transmission = models.CharField(max_length=30)

    def __str__(self):
        return self.modele

class Reservation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirmee', 'Confirmée'),
        ('annulee', 'Annulée'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='reservations')
    date_debut = models.DateField()
    date_fin = models.DateField()
    lieu_prise = models.CharField(max_length=100)
    lieu_retour = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    cin = models.CharField(max_length=20)
    document_img = models.ImageField(upload_to='reservations/', null=True, blank=True)
    prix_total = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(max_length=30, choices=STATUT_CHOICES, default='en_attente')
    created_at = models.DateTimeField(auto_now_add=True)

class Location(models.Model):
    nom_lieu = models.CharField(max_length=100)
    ville = models.CharField(max_length=100, null=True, blank=True)
    adresse = models.CharField(max_length=255, null=True, blank=True)
    actif = models.BooleanField(default=True)

    def __str__(self):
        return self.nom_lieu

class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    link = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"Notification for {self.user.username}: {self.message[:20]}"
