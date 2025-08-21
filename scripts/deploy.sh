#!/bin/bash

# RDV SaaS - Script de déploiement automatisé
# Usage: ./scripts/deploy.sh [environment]
# Environments: dev, staging, production

set -e

ENVIRONMENT=${1:-production}
PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "🚀 Déploiement RDV SaaS - Environnement: $ENVIRONMENT"

# Couleurs pour les logs
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() {
    echo -e "${BLUE}ℹ️  $1${NC}"
}

log_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

log_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

log_error() {
    echo -e "${RED}❌ $1${NC}"
}

# Vérifications préalables
check_requirements() {
    log_info "Vérification des prérequis..."
    
    if ! command -v docker &> /dev/null; then
        log_error "Docker n'est pas installé"
        exit 1
    fi
    
    if ! command -v docker-compose &> /dev/null; then
        log_error "Docker Compose n'est pas installé"
        exit 1
    fi
    
    log_success "Prérequis validés"
}

# Configuration de l'environnement
setup_environment() {
    log_info "Configuration de l'environnement $ENVIRONMENT..."
    
    cd "$PROJECT_ROOT"
    
    # Copier le fichier d'environnement approprié
    if [ "$ENVIRONMENT" = "production" ]; then
        if [ ! -f ".env" ]; then
            log_warning "Fichier .env manquant, copie depuis .env.production"
            cp .env.production .env
            log_warning "⚠️  IMPORTANT: Modifiez le fichier .env avec vos vraies valeurs de production!"
        fi
        COMPOSE_FILE="docker-compose.prod.yml"
    else
        COMPOSE_FILE="docker-compose.yml"
    fi
    
    log_success "Environnement configuré"
}

# Build et déploiement
deploy() {
    log_info "Démarrage du déploiement..."
    
    # Arrêter les services existants
    log_info "Arrêt des services existants..."
    docker-compose -f "$COMPOSE_FILE" down --remove-orphans
    
    # Build des images
    log_info "Construction des images Docker..."
    if [ "$ENVIRONMENT" = "production" ]; then
        docker-compose -f "$COMPOSE_FILE" build --no-cache
    else
        docker-compose -f "$COMPOSE_FILE" build
    fi
    
    # Démarrage des services
    log_info "Démarrage des services..."
    docker-compose -f "$COMPOSE_FILE" up -d
    
    # Attendre que les services soient prêts
    log_info "Attente du démarrage des services..."
    sleep 30
    
    # Vérification de la santé des services
    check_health
    
    log_success "Déploiement terminé avec succès!"
}

# Vérification de la santé des services
check_health() {
    log_info "Vérification de la santé des services..."
    
    # Vérifier la base de données
    if docker-compose -f "$COMPOSE_FILE" exec -T db pg_isready -U postgres > /dev/null 2>&1; then
        log_success "Base de données: OK"
    else
        log_error "Base de données: ERREUR"
        return 1
    fi
    
    # Vérifier le backend
    if curl -f http://localhost:8000/api/ > /dev/null 2>&1; then
        log_success "Backend API: OK"
    else
        log_warning "Backend API: En cours de démarrage..."
        sleep 10
        if curl -f http://localhost:8000/api/ > /dev/null 2>&1; then
            log_success "Backend API: OK"
        else
            log_error "Backend API: ERREUR"
            return 1
        fi
    fi
    
    # Vérifier le frontend
    if curl -f http://localhost:3000/ > /dev/null 2>&1; then
        log_success "Frontend: OK"
    else
        log_warning "Frontend: En cours de démarrage..."
        sleep 10
        if curl -f http://localhost:3000/ > /dev/null 2>&1; then
            log_success "Frontend: OK"
        else
            log_error "Frontend: ERREUR"
            return 1
        fi
    fi
}

# Affichage des informations post-déploiement
show_info() {
    log_success "🎉 Déploiement réussi!"
    echo ""
    echo "📋 Informations de connexion:"
    echo "   Frontend: http://localhost:3000"
    echo "   Backend API: http://localhost:8000/api/"
    echo "   Documentation API: http://localhost:8000/api/docs/"
    echo "   Admin Django: http://localhost:8000/admin/"
    echo ""
    echo "🔑 Identifiants de test:"
    echo "   Email: demo@artisan.com"
    echo "   Mot de passe: password123"
    echo ""
    echo "📊 Commandes utiles:"
    echo "   Logs: docker-compose -f $COMPOSE_FILE logs -f"
    echo "   Arrêt: docker-compose -f $COMPOSE_FILE down"
    echo "   Redémarrage: docker-compose -f $COMPOSE_FILE restart"
    echo ""
}

# Fonction principale
main() {
    check_requirements
    setup_environment
    deploy
    show_info
}

# Gestion des erreurs
trap 'log_error "Erreur lors du déploiement. Vérifiez les logs: docker-compose -f $COMPOSE_FILE logs"' ERR

# Exécution
main "$@"

