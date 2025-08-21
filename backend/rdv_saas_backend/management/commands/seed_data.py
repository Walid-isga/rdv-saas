from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from artisans.models import Artisan, Category
from slots.models import Slot
from reservations.models import Reservation
from datetime import datetime, timedelta
import random

class Command(BaseCommand):
    help = 'Seed the database with initial data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting data seeding...'))

        # Create categories
        categories_data = [
            {'name': 'Coiffeur', 'slug': 'coiffeur', 'icon': 'scissors'},
            {'name': 'Plombier', 'slug': 'plombier', 'icon': 'wrench'},
            {'name': 'Garage', 'slug': 'garage', 'icon': 'car'},
            {'name': 'Esthéticienne', 'slug': 'estheticienne', 'icon': 'sparkles'},
            {'name': 'Électricien', 'slug': 'electricien', 'icon': 'zap'},
            {'name': 'Menuisier', 'slug': 'menuisier', 'icon': 'hammer'},
        ]

        categories = []
        for cat_data in categories_data:
            category, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories.append(category)
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create demo artisan user
        demo_user, created = User.objects.get_or_create(
            username='demo@artisan.com',
            email='demo@artisan.com',
            defaults={'password': 'pbkdf2_sha256$600000$demo$password123'}
        )
        if created:
            demo_user.set_password('password123')
            demo_user.save()
            self.stdout.write('Created demo user')

        # Create demo artisan
        demo_artisan, created = Artisan.objects.get_or_create(
            user=demo_user,
            defaults={
                'display_name': 'Jean Dupont',
                'slug': 'jean-dupont',
                'ville': 'Rabat',
                'adresse': '123 Rue Mohammed V, Rabat',
                'whatsapp_number': '+212600000001',
                'bio': 'Coiffeur professionnel avec 10 ans d\'expérience.',
                'rating_avg': 4.5,
                'rating_count': 25,
            }
        )
        if created:
            demo_artisan.metiers.add(categories[0])  # Coiffeur
            self.stdout.write('Created demo artisan')

        # Create additional artisans
        artisans_data = [
            {
                'email': 'marie@plombier.com',
                'display_name': 'Marie Martin',
                'slug': 'marie-martin',
                'ville': 'Casablanca',
                'whatsapp_number': '+212600000002',
                'bio': 'Plombière experte en réparations d\'urgence.',
                'category_index': 1,  # Plombier
            },
            {
                'email': 'ahmed@garage.com',
                'display_name': 'Ahmed Benali',
                'slug': 'ahmed-benali',
                'ville': 'Marrakech',
                'whatsapp_number': '+212600000003',
                'bio': 'Mécanicien automobile spécialisé en réparations.',
                'category_index': 2,  # Garage
            },
            {
                'email': 'fatima@esthetique.com',
                'display_name': 'Fatima Alaoui',
                'slug': 'fatima-alaoui',
                'ville': 'Fès',
                'whatsapp_number': '+212600000004',
                'bio': 'Esthéticienne professionnelle, soins du visage et du corps.',
                'category_index': 3,  # Esthéticienne
            },
        ]

        artisans = [demo_artisan]
        for artisan_data in artisans_data:
            user, created = User.objects.get_or_create(
                username=artisan_data['email'],
                email=artisan_data['email'],
                defaults={'password': 'pbkdf2_sha256$600000$demo$password123'}
            )
            if created:
                user.set_password('password123')
                user.save()

            artisan, created = Artisan.objects.get_or_create(
                user=user,
                defaults={
                    'display_name': artisan_data['display_name'],
                    'slug': artisan_data['slug'],
                    'ville': artisan_data['ville'],
                    'whatsapp_number': artisan_data['whatsapp_number'],
                    'bio': artisan_data['bio'],
                    'rating_avg': round(random.uniform(3.5, 5.0), 1),
                    'rating_count': random.randint(5, 50),
                }
            )
            if created:
                artisan.metiers.add(categories[artisan_data['category_index']])
                artisans.append(artisan)
                self.stdout.write(f'Created artisan: {artisan.display_name}')

        # Create slots for artisans
        for artisan in artisans:
            # Create slots for weekdays (Monday to Friday)
            for weekday in range(5):  # 0-4 (Monday to Friday)
                # Morning slots
                Slot.objects.get_or_create(
                    artisan=artisan,
                    weekday=weekday,
                    start_time='09:00',
                    end_time='12:00',
                    defaults={'is_closed': False}
                )
                # Afternoon slots
                Slot.objects.get_or_create(
                    artisan=artisan,
                    weekday=weekday,
                    start_time='14:00',
                    end_time='18:00',
                    defaults={'is_closed': False}
                )
            self.stdout.write(f'Created slots for {artisan.display_name}')

        # Create sample reservations
        today = datetime.now().date()
        for i in range(20):
            artisan = random.choice(artisans)
            reservation_date = today + timedelta(days=random.randint(-10, 30))
            start_time = random.choice(['09:00', '10:00', '11:00', '14:00', '15:00', '16:00', '17:00'])
            
            Reservation.objects.get_or_create(
                artisan=artisan,
                client_name=f'Client {i+1}',
                client_phone=f'+21260000{i+10:04d}',
                date=reservation_date,
                start_time=start_time,
                defaults={
                    'status': random.choice(['pending', 'confirmed', 'canceled']),
                    'notes': f'Réservation de test #{i+1}',
                }
            )

        self.stdout.write(self.style.SUCCESS('Data seeding completed successfully!'))
        self.stdout.write(self.style.SUCCESS('Demo credentials: demo@artisan.com / password123'))

