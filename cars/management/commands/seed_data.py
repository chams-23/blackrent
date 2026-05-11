from django.core.management.base import BaseCommand
from cars.models import Car, User
from django.contrib.auth.hashers import make_password

class Command(BaseCommand):
    help = 'Seeds the database with sample cars and real images'

    def handle(self, *args, **kwargs):
        # Create a demo user
        if not User.objects.filter(username='user').exists():
            User.objects.create(
                username='user',
                email='user@example.com',
                password=make_password('password123'),
                prenom='Demo',
                nom='User'
            )
            self.stdout.write(self.style.SUCCESS('Successfully created demo user'))

        cars_data = [
            {
                'modele': 'Dacia Logan',
                'matricule': '12345-A-6',
                'annee': 2022,
                'prix_journalier': 250.00,
                'carburant': 'Diesel',
                'categorie': 'Berline',
                'transmission': 'Manuelle',
                'en_vedette': True,
                'statut': 'disponible',
                'image_url': 'https://images.unsplash.com/photo-1541899481282-d53bffe3c35d?auto=format&fit=crop&w=800&q=80',
                'offre_speciale': 'Promo -10%'
            },
            {
                'modele': 'Renault Clio',
                'matricule': '67890-B-7',
                'annee': 2023,
                'prix_journalier': 300.00,
                'carburant': 'Essence',
                'categorie': 'Citadine',
                'transmission': 'Manuelle',
                'en_vedette': True,
                'statut': 'disponible',
                'image_url': 'https://images.unsplash.com/photo-1542282088-fe8426682b8f?auto=format&fit=crop&w=800&q=80'
            },
            {
                'modele': 'Hyundai Tucson',
                'matricule': '11223-C-8',
                'annee': 2021,
                'prix_journalier': 600.00,
                'carburant': 'Diesel',
                'categorie': 'SUV',
                'transmission': 'Automatique',
                'en_vedette': True,
                'statut': 'disponible',
                'image_url': 'https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?auto=format&fit=crop&w=800&q=80'
            },
            {
                'modele': 'Volkswagen Golf 8',
                'matricule': '44556-D-9',
                'annee': 2023,
                'prix_journalier': 500.00,
                'carburant': 'Diesel',
                'categorie': 'Berline',
                'transmission': 'Automatique',
                'en_vedette': False,
                'statut': 'disponible',
                'image_url': 'https://images.unsplash.com/photo-1568605117036-5fe5e7bab0b7?auto=format&fit=crop&w=800&q=80'
            },
            {
                'modele': 'Range Rover Evoque',
                'matricule': '99887-E-10',
                'annee': 2024,
                'prix_journalier': 1200.00,
                'carburant': 'Diesel',
                'categorie': 'Luxe',
                'transmission': 'Automatique',
                'en_vedette': True,
                'statut': 'disponible',
                'image_url': 'https://images.unsplash.com/photo-1563720223185-11003d516935?auto=format&fit=crop&w=800&q=80',
                'offre_speciale': 'Premium'
            }
        ]

        for data in cars_data:
            car, created = Car.objects.update_or_create(
                matricule=data['matricule'], 
                defaults=data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created car {car.modele}'))
            else:
                self.stdout.write(self.style.SUCCESS(f'Successfully updated car {car.modele}'))
