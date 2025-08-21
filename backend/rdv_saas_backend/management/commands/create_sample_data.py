from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from artisans.models import Artisan, Category
from slots.models import Slot
from reservations.models import Reservation
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Créer des données d\'exemple pour la démonstration'

    def add_arguments(self, parser):
        parser.add_argument(
            '--clear',
            action='store_true',
            help='Supprimer toutes les données existantes avant de créer les nouvelles',
        )

    def handle(self, *args, **options):
        if options['clear']:
            self.stdout.write('Suppression des données existantes...')
            Reservation.objects.all().delete()
            Slot.objects.all().delete()
            Artisan.objects.all().delete()
            User.objects.filter(is_superuser=False).delete()
            Category.objects.all().delete()

        self.stdout.write('Création des catégories...')
        categories_data = [
            {'name': 'Coiffure', 'slug': 'coiffure', 'description': 'Services de coiffure et coupe'},
            {'name': 'Plomberie', 'slug': 'plomberie', 'description': 'Réparation et installation plomberie'},
            {'name': 'Électricité', 'slug': 'electricite', 'description': 'Installation et réparation électrique'},
            {'name': 'Menuiserie', 'slug': 'menuiserie', 'description': 'Travaux de menuiserie et ébénisterie'},
            {'name': 'Peinture', 'slug': 'peinture', 'description': 'Peinture intérieure et extérieure'},
            {'name': 'Jardinage', 'slug': 'jardinage', 'description': 'Entretien et aménagement de jardins'},
            {'name': 'Mécanique', 'slug': 'mecanique', 'description': 'Réparation automobile et moto'},
            {'name': 'Nettoyage', 'slug': 'nettoyage', 'description': 'Services de nettoyage et ménage'},
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults={
                    'name': cat_data['name'],
                    'description': cat_data['description']
                }
            )
            categories[cat_data['slug']] = category
            if created:
                self.stdout.write(f'  ✓ Catégorie créée: {category.name}')

        self.stdout.write('Création des artisans...')
        artisans_data = [
            {
                'name': 'Jean Dupont',
                'email': 'demo@artisan.com',
                'password': 'password123',
                'ville': 'Rabat',
                'phone': '+212600000001',
                'metiers': ['coiffure'],
                'bio': 'Coiffeur professionnel avec 10 ans d\'expérience.',
                'rating': 4.50,
                'reviews_count': 25
            },
            {
                'name': 'Ahmed Benali',
                'email': 'ahmed@plombier.ma',
                'password': 'password123',
                'ville': 'Casablanca',
                'phone': '+212600000002',
                'metiers': ['plomberie'],
                'bio': 'Plombier expert en réparations d\'urgence et installations.',
                'rating': 4.80,
                'reviews_count': 42
            },
            {
                'name': 'Fatima Zahra',
                'email': 'fatima@electricien.ma',
                'password': 'password123',
                'ville': 'Marrakech',
                'phone': '+212600000003',
                'metiers': ['electricite'],
                'bio': 'Électricienne certifiée, spécialisée en domotique.',
                'rating': 4.70,
                'reviews_count': 38
            },
            {
                'name': 'Mohamed Alami',
                'email': 'mohamed@menuisier.ma',
                'password': 'password123',
                'ville': 'Fès',
                'phone': '+212600000004',
                'metiers': ['menuiserie'],
                'bio': 'Menuisier traditionnel et moderne, meubles sur mesure.',
                'rating': 4.90,
                'reviews_count': 56
            },
            {
                'name': 'Aicha Tazi',
                'email': 'aicha@peintre.ma',
                'password': 'password123',
                'ville': 'Rabat',
                'phone': '+212600000005',
                'metiers': ['peinture'],
                'bio': 'Peintre décoratrice, spécialisée en techniques modernes.',
                'rating': 4.60,
                'reviews_count': 31
            },
            {
                'name': 'Youssef Berrada',
                'email': 'youssef@jardinier.ma',
                'password': 'password123',
                'ville': 'Casablanca',
                'phone': '+212600000006',
                'metiers': ['jardinage'],
                'bio': 'Paysagiste et jardinier, création d\'espaces verts.',
                'rating': 4.40,
                'reviews_count': 28
            },
            {
                'name': 'Khadija Amrani',
                'email': 'khadija@coiffure.ma',
                'password': 'password123',
                'ville': 'Marrakech',
                'phone': '+212600000007',
                'metiers': ['coiffure'],
                'bio': 'Coiffeuse styliste, spécialisée en coiffures de mariage.',
                'rating': 4.85,
                'reviews_count': 67
            },
            {
                'name': 'Omar Fassi',
                'email': 'omar@mecanicien.ma',
                'password': 'password123',
                'ville': 'Tanger',
                'phone': '+212600000008',
                'metiers': ['mecanique'],
                'bio': 'Mécanicien automobile, diagnostic et réparation.',
                'rating': 4.75,
                'reviews_count': 45
            }
        ]

        for artisan_data in artisans_data:
            # Créer l'utilisateur
            user, created = User.objects.get_or_create(
                email=artisan_data['email'],
                defaults={
                    'username': artisan_data['email'],
                    'first_name': artisan_data['name'].split()[0],
                    'last_name': ' '.join(artisan_data['name'].split()[1:]),
                }
            )
            if created:
                user.set_password(artisan_data['password'])
                user.save()

            # Créer l'artisan
            artisan, created = Artisan.objects.get_or_create(
                user=user,
                defaults={
                    'display_name': artisan_data['name'],
                    'ville': artisan_data['ville'],
                    'phone': artisan_data['phone'],
                    'bio': artisan_data['bio'],
                    'rating_avg': artisan_data['rating'],
                    'reviews_count': artisan_data['reviews_count'],
                    'is_active': True
                }
            )

            if created:
                # Ajouter les métiers
                for metier_slug in artisan_data['metiers']:
                    if metier_slug in categories:
                        artisan.metiers.add(categories[metier_slug])

                self.stdout.write(f'  ✓ Artisan créé: {artisan.display_name}')

                # Créer des créneaux de disponibilité
                self.create_slots_for_artisan(artisan)

        self.stdout.write('Création de quelques réservations d\'exemple...')
        self.create_sample_reservations()

        self.stdout.write(
            self.style.SUCCESS('✅ Données d\'exemple créées avec succès!')
        )

    def create_slots_for_artisan(self, artisan):
        """Créer des créneaux de disponibilité pour un artisan"""
        today = datetime.now().date()
        
        # Créer des créneaux pour les 30 prochains jours
        for i in range(30):
            date = today + timedelta(days=i)
            
            # Skip weekends pour certains artisans
            if date.weekday() >= 5 and random.choice([True, False]):
                continue
                
            # Créneaux du matin (9h-12h)
            morning_slots = ['09:00', '09:30', '10:00', '10:30', '11:00', '11:30']
            for time_str in morning_slots:
                if random.choice([True, True, False]):  # 66% de chance
                    Slot.objects.get_or_create(
                        artisan=artisan,
                        date=date,
                        start_time=time_str,
                        defaults={
                            'duration_minutes': 60,
                            'is_available': True
                        }
                    )
            
            # Créneaux de l'après-midi (14h-18h)
            afternoon_slots = ['14:00', '14:30', '15:00', '15:30', '16:00', '16:30', '17:00', '17:30']
            for time_str in afternoon_slots:
                if random.choice([True, True, False]):  # 66% de chance
                    Slot.objects.get_or_create(
                        artisan=artisan,
                        date=date,
                        start_time=time_str,
                        defaults={
                            'duration_minutes': 60,
                            'is_available': True
                        }
                    )

    def create_sample_reservations(self):
        """Créer quelques réservations d'exemple"""
        artisans = Artisan.objects.all()[:3]  # Prendre les 3 premiers artisans
        
        sample_clients = [
            {'name': 'Marie Martin', 'phone': '+212600123456'},
            {'name': 'Pierre Dubois', 'phone': '+212600123457'},
            {'name': 'Sophie Laurent', 'phone': '+212600123458'},
            {'name': 'Ahmed Bennani', 'phone': '+212600123459'},
            {'name': 'Laila Benjelloun', 'phone': '+212600123460'},
        ]
        
        for artisan in artisans:
            # Créer 2-3 réservations par artisan
            available_slots = Slot.objects.filter(
                artisan=artisan,
                is_available=True,
                date__gte=datetime.now().date()
            )[:3]
            
            for i, slot in enumerate(available_slots):
                if i < len(sample_clients):
                    client = sample_clients[i]
                    reservation = Reservation.objects.create(
                        artisan=artisan,
                        slot=slot,
                        client_name=client['name'],
                        client_phone=client['phone'],
                        notes=f'Réservation d\'exemple pour {client["name"]}',
                        status='confirmed' if random.choice([True, False]) else 'pending'
                    )
                    
                    # Marquer le créneau comme non disponible
                    slot.is_available = False
                    slot.save()
                    
                    self.stdout.write(f'  ✓ Réservation créée: {client["name"]} -> {artisan.display_name}')

