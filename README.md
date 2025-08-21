# RDV SaaS - Plateforme de Réservation pour Artisans

Une application complète de réservation de services pour artisans (coiffeurs, plombiers, garages, esthéticiennes, etc.) avec un site public et un dashboard privé.

## 🚀 Fonctionnalités

### Site Public
- **Page d'accueil** avec carrousel hero et recherche d'artisans
- **Listing par catégories** avec filtres (ville, note, prix)
- **Profils d'artisans** avec calendrier de disponibilités
- **Formulaire de réservation** avec confirmation WhatsApp
- **Design responsive** mobile-first avec animations

### Dashboard Artisan
- **Gestion du profil** (informations, métiers, photo)
- **Gestion des créneaux** de disponibilité
- **Suivi des réservations** avec statuts
- **Tableau de bord** avec KPIs et graphiques
- **Gestion de l'abonnement** (Gratuit/Pro)

### API Backend
- **API REST complète** avec Django REST Framework
- **Authentification JWT** sécurisée
- **Documentation OpenAPI** automatique (Swagger/Redoc)
- **Intégrations** WhatsApp et Google Calendar
- **Base de données PostgreSQL**

## 🛠 Stack Technique

### Frontend
- **Next.js 14** (App Router) + TypeScript
- **Tailwind CSS** + shadcn/ui
- **React Hook Form** + Zod pour la validation
- **TanStack Query** pour la gestion d'état
- **Axios** pour les appels API
- **Sonner** pour les notifications

### Backend
- **Django 5** + Django REST Framework
- **PostgreSQL** comme base de données
- **JWT** pour l'authentification
- **drf-spectacular** pour la documentation API
- **CORS** configuré pour le frontend

### DevOps
- **Docker** + Docker Compose
- **Makefile** pour les commandes de développement
- Prêt pour le déploiement (Railway/Render/Heroku)

## 📦 Installation

### Prérequis
- Docker et Docker Compose
- Git

### Installation rapide
```bash
# Cloner le projet
git clone <repository-url>
cd rdv-saas

# Installation et configuration automatique
make install

# Démarrer l'application
make dev
```

L'application sera accessible sur :
- **Frontend** : http://localhost:3000
- **Backend API** : http://localhost:8000
- **Documentation API** : http://localhost:8000/api/docs/
- **Admin Django** : http://localhost:8000/admin/

### Configuration manuelle

1. **Copier le fichier d'environnement**
```bash
cp .env.example .env
```

2. **Modifier les variables d'environnement** dans `.env`
```env
# Backend
SECRET_KEY=your_django_secret_key_here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000

# Base de données
POSTGRES_DB=rdv
POSTGRES_USER=user
POSTGRES_PASSWORD=pass

# WhatsApp API (optionnel)
WHATSAPP_API_BASE=https://api.ultramsg.com/instanceXXX
WHATSAPP_API_TOKEN=your_token_here

# Google Calendar (optionnel)
GOOGLE_CALENDAR_ENABLED=false
```

3. **Construire et démarrer les services**
```bash
docker-compose build
docker-compose up -d
```

4. **Exécuter les migrations**
```bash
make migrate
```

5. **Charger les données de test**
```bash
make seed
```

## 🎯 Utilisation

### Comptes de test
Après avoir exécuté `make seed`, vous pouvez utiliser :

**Artisan de démonstration :**
- Email : `demo@artisan.com`
- Mot de passe : `password123`

### Commandes utiles

```bash
# Démarrer l'environnement de développement
make dev

# Voir les logs
make logs

# Créer un superutilisateur Django
make superuser

# Exécuter les tests
make test

# Nettoyer l'environnement
make clean

# Voir toutes les commandes disponibles
make help
```

## 📚 Documentation API

La documentation complète de l'API est disponible à :
- **Swagger UI** : http://localhost:8000/api/docs/
- **ReDoc** : http://localhost:8000/api/redoc/
- **Schema JSON** : http://localhost:8000/api/schema/

### Endpoints principaux

#### Authentification
- `POST /api/auth/register/` - Inscription artisan
- `POST /api/auth/login/` - Connexion
- `POST /api/auth/refresh/` - Renouvellement token
- `GET /api/auth/me/` - Profil artisan connecté

#### Artisans
- `GET /api/artisans/` - Liste des artisans (avec filtres)
- `GET /api/artisans/{id}/` - Détail d'un artisan
- `PUT /api/artisans/{id}/` - Mise à jour profil (propriétaire)

#### Créneaux
- `GET /api/slots/` - Créneaux de l'artisan connecté
- `POST /api/slots/` - Créer des créneaux (bulk)
- `PUT /api/slots/{id}/` - Modifier un créneau
- `DELETE /api/slots/{id}/` - Supprimer un créneau

#### Réservations
- `POST /api/reservations/public/` - Créer une réservation (public)
- `GET /api/reservations/` - Réservations de l'artisan connecté
- `PUT /api/reservations/{id}/` - Modifier le statut d'une réservation

## 🎨 Design et UX

### Palette de couleurs
- **Primaire** : #0A84FF (Bleu)
- **Sombre** : #111827 (Gris foncé)
- **Clair** : #FFFFFF (Blanc)
- **Neutres** : Gamme de gris

### Fonctionnalités UX
- **Responsive design** mobile-first
- **Animations fluides** avec Tailwind transitions
- **Skeleton loaders** pendant le chargement
- **Toasts** pour les notifications
- **Modals** de confirmation
- **Empty states** illustrés
- **Accessibilité** (ARIA, focus, contrastes)

## 🔧 Développement

### Structure du projet
```
rdv-saas/
├── frontend/          # Application Next.js
│   ├── src/
│   │   ├── app/       # Pages (App Router)
│   │   ├── components/ # Composants réutilisables
│   │   └── lib/       # Utilitaires et configuration
├── backend/           # API Django
│   ├── rdv_saas_backend/ # Configuration Django
│   ├── artisans/      # App artisans
│   ├── slots/         # App créneaux
│   ├── reservations/  # App réservations
│   └── management/    # Commandes personnalisées
├── docker-compose.yml # Configuration Docker
├── Makefile          # Commandes de développement
└── README.md         # Documentation
```

### Ajout de nouvelles fonctionnalités

1. **Backend** : Créer une nouvelle app Django
```bash
docker-compose exec backend python manage.py startapp nouvelle_app
```

2. **Frontend** : Ajouter des composants dans `src/components/`

3. **Base de données** : Créer et appliquer les migrations
```bash
make makemigrations
make migrate
```

### Tests

```bash
# Tests backend
make test

# Tests frontend (à implémenter)
cd frontend && npm test
```

## 🚀 Déploiement

### Backend (Railway/Render/Heroku)
1. Configurer les variables d'environnement
2. Connecter la base de données PostgreSQL
3. Déployer depuis le dossier `backend/`

### Frontend (Vercel/Netlify)
1. Configurer `NEXT_PUBLIC_BACKEND_URL`
2. Déployer depuis le dossier `frontend/`

### Variables d'environnement de production
```env
SECRET_KEY=your_production_secret_key
DEBUG=False
ALLOWED_HOSTS=your-backend-domain.com
CORS_ALLOWED_ORIGINS=https://your-frontend-domain.com
DATABASE_URL=postgresql://user:pass@host:port/db
```

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/nouvelle-fonctionnalite`)
3. Commit les changements (`git commit -am 'Ajout nouvelle fonctionnalité'`)
4. Push vers la branche (`git push origin feature/nouvelle-fonctionnalite`)
5. Créer une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📞 Support

Pour toute question ou problème :
- Créer une issue sur GitHub
- Consulter la documentation API
- Vérifier les logs avec `make logs`

---

**Développé avec ❤️ par WALID FATH**

