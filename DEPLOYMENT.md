# 🚀 Guide de Déploiement - RDV SaaS

Ce guide détaille les différentes options de déploiement pour l'application RDV SaaS.

## 📋 Prérequis

- Compte sur une plateforme cloud (Railway, Render, Heroku, DigitalOcean, etc.)
- Base de données PostgreSQL
- Nom de domaine (optionnel mais recommandé)

## 🎯 Options de Déploiement

### 1. Déploiement Rapide avec Script Automatisé

```bash
# Déploiement local en mode production
./scripts/deploy.sh production

# Vérification de santé
curl http://localhost/health
```

### 2. Déploiement sur Railway (Recommandé)

#### Backend Django

1. **Créer un nouveau projet Railway**
```bash
# Installer Railway CLI
npm install -g @railway/cli

# Login
railway login

# Créer un projet
railway new rdv-saas-backend
```

2. **Configurer les variables d'environnement**
```env
SECRET_KEY=your-super-secret-production-key
DEBUG=False
ALLOWED_HOSTS=rdv-saas-backend.railway.app
CORS_ALLOWED_ORIGINS=https://rdv-saas-frontend.vercel.app
DATABASE_URL=postgresql://user:pass@host:port/db
DJANGO_SETTINGS_MODULE=rdv_saas_backend.settings
```

3. **Déployer le backend**
```bash
cd backend
railway deploy
```

#### Frontend Next.js

1. **Déployer sur Vercel**
```bash
# Installer Vercel CLI
npm install -g vercel

cd frontend
vercel --prod
```

2. **Variables d'environnement Vercel**
```env
NEXT_PUBLIC_API_URL=https://rdv-saas-backend.railway.app
```

### 3. Déploiement sur Render

#### Backend

1. **Créer un Web Service sur Render**
   - Repository: Votre repo GitHub
   - Root Directory: `backend`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn rdv_saas_backend.wsgi:application`

2. **Variables d'environnement**
```env
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=rdv-saas-backend.onrender.com
DATABASE_URL=postgresql://user:pass@host:port/db
PYTHON_VERSION=3.11.0
```

#### Frontend

1. **Créer un Static Site sur Render**
   - Repository: Votre repo GitHub
   - Root Directory: `frontend`
   - Build Command: `npm install && npm run build`
   - Publish Directory: `out` (si export statique)

### 4. Déploiement Docker Complet

#### Serveur VPS (DigitalOcean, Linode, etc.)

1. **Préparer le serveur**
```bash
# Installer Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Installer Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

2. **Cloner et configurer**
```bash
git clone <your-repo-url>
cd rdv-saas

# Copier et modifier la configuration
cp .env.production .env
nano .env
```

3. **Déployer avec Nginx**
```bash
# Utiliser la configuration production
docker-compose -f docker-compose.prod.yml up -d --build

# Vérifier les services
docker-compose -f docker-compose.prod.yml ps
```

## 🔧 Configuration Nginx (Serveur VPS)

### Configuration SSL avec Let's Encrypt

1. **Installer Certbot**
```bash
sudo apt install certbot python3-certbot-nginx
```

2. **Obtenir le certificat SSL**
```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

3. **Configuration Nginx avec SSL**
```nginx
server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;
    
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
    
    # Configuration SSL moderne
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers ECDHE-RSA-AES256-GCM-SHA512:DHE-RSA-AES256-GCM-SHA512;
    ssl_prefer_server_ciphers off;
    
    # Headers de sécurité
    add_header Strict-Transport-Security "max-age=63072000" always;
    add_header X-Frame-Options DENY always;
    add_header X-Content-Type-Options nosniff always;
    
    # Proxy vers l'application
    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}

# Redirection HTTP vers HTTPS
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}
```

## 🗄️ Configuration Base de Données

### PostgreSQL sur Railway
```bash
# Ajouter PostgreSQL à votre projet Railway
railway add postgresql

# Récupérer l'URL de connexion
railway variables
```

### PostgreSQL sur Render
1. Créer une base de données PostgreSQL
2. Copier l'URL de connexion interne
3. L'ajouter dans les variables d'environnement

### Migrations et données initiales
```bash
# Exécuter les migrations
python manage.py migrate

# Créer des données de test
python manage.py create_sample_data

# Créer un superutilisateur
python manage.py createsuperuser
```

## 🔐 Variables d'Environnement de Production

### Backend Django
```env
# Sécurité
SECRET_KEY=your-super-secret-production-key-min-50-chars
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com,backend.yourdomain.com

# Base de données
DATABASE_URL=postgresql://user:password@host:port/database

# CORS
CORS_ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# Email (optionnel)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password

# WhatsApp API (optionnel)
WHATSAPP_API_BASE=https://api.ultramsg.com/instanceXXX
WHATSAPP_API_TOKEN=your-whatsapp-token

# Google Calendar (optionnel)
GOOGLE_CALENDAR_ENABLED=True
GOOGLE_CALENDAR_API_KEY=your-google-api-key
```

### Frontend Next.js
```env
# API Backend
NEXT_PUBLIC_API_URL=https://backend.yourdomain.com

# Analytics (optionnel)
NEXT_PUBLIC_GA_ID=G-XXXXXXXXXX

# Environnement
NODE_ENV=production
NEXT_TELEMETRY_DISABLED=1
```

## 📊 Monitoring et Logs

### Health Checks
```bash
# Vérifier la santé de l'application
curl https://yourdomain.com/health
curl https://backend.yourdomain.com/api/health/

# Monitoring avec Docker
docker-compose -f docker-compose.prod.yml ps
docker-compose -f docker-compose.prod.yml logs -f
```

### Logs de Production
```bash
# Logs en temps réel
docker-compose -f docker-compose.prod.yml logs -f backend
docker-compose -f docker-compose.prod.yml logs -f frontend

# Logs avec rotation
docker-compose -f docker-compose.prod.yml logs --tail=100 backend
```

## 🔄 Mise à Jour en Production

### Déploiement continu avec Git
```bash
# Script de mise à jour
#!/bin/bash
cd /path/to/rdv-saas
git pull origin main
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml up -d
docker-compose -f docker-compose.prod.yml exec backend python manage.py migrate
```

### Sauvegarde de la Base de Données
```bash
# Sauvegarde
docker-compose -f docker-compose.prod.yml exec db pg_dump -U postgres rdv_saas > backup.sql

# Restauration
docker-compose -f docker-compose.prod.yml exec -T db psql -U postgres rdv_saas < backup.sql
```

## 🚨 Dépannage

### Problèmes Courants

1. **Erreur CORS**
   - Vérifier `CORS_ALLOWED_ORIGINS` dans le backend
   - S'assurer que l'URL frontend est correcte

2. **Erreur de base de données**
   - Vérifier `DATABASE_URL`
   - Exécuter les migrations : `python manage.py migrate`

3. **Erreur 502 Bad Gateway**
   - Vérifier que les services sont démarrés
   - Vérifier les logs : `docker-compose logs`

4. **Problème de certificat SSL**
   - Renouveler le certificat : `sudo certbot renew`
   - Vérifier la configuration Nginx

### Commandes de Debug
```bash
# Vérifier les services
docker-compose -f docker-compose.prod.yml ps

# Accéder aux containers
docker-compose -f docker-compose.prod.yml exec backend bash
docker-compose -f docker-compose.prod.yml exec frontend sh

# Vérifier les variables d'environnement
docker-compose -f docker-compose.prod.yml exec backend env

# Tester la connectivité
curl -I https://yourdomain.com
curl -I https://backend.yourdomain.com/api/
```

## 📈 Optimisations de Performance

### Backend Django
- Utiliser un CDN pour les fichiers statiques
- Configurer le cache Redis (optionnel)
- Optimiser les requêtes SQL
- Utiliser Gunicorn avec plusieurs workers

### Frontend Next.js
- Optimiser les images avec Next.js Image
- Utiliser le cache du navigateur
- Minifier et compresser les assets
- Lazy loading des composants

### Base de Données
- Indexer les colonnes fréquemment utilisées
- Optimiser les requêtes lentes
- Configurer la sauvegarde automatique
- Monitoring des performances

---

**Pour toute question sur le déploiement, consultez les logs ou créez une issue GitHub.**

