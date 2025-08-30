# Cashmir-stack-full-emma

Stack complète **React + Vite + Tailwind** (frontend) et **Django + DRF** (backend), prête pour **Nginx** et **Docker Compose**, optimisée pour **GitHub Codespaces**.

**Domaine cible** : `cashmir.scs.cd`  
**Objectif** : Implémenter le cahier des charges CASHMIR/KOLON (gestion des notes, workflow, versionning, rôles, délais d’escalade, annexes, etc.).

## Aperçu rapide
- Frontend : React + Vite + Tailwind (UI Dashboard : Écrire, Modifier, Lire(x), Upload, Déverrouiller, Déconnexion).
- Backend : Django 5 + Django REST Framework, PostgreSQL, Redis (file queues), Celery (tâches planifiées pour l’escalade 48h/96h).
- Auth : JWT (djangorestframework-simplejwt) + hooks LDAP (optionnel via `django-auth-ldap`) + 2FA (optionnel via `django-otp`).
- Fichiers : MinIO (S3 compatible) comme **File Server** dédié (upload, liens présignés).
- Nginx : reverse proxy + TLS (Let's Encrypt exemplar), build React statique servi par Nginx, API Django via Gunicorn.
- Réseau : variables pour sous-réseau VPN et **adresses IP fixes** (placeholders) à renseigner dans `deploy/network.env` et `deploy/nginx/cashmir.conf`.
- Workflow : modèles **Menace → Dossier → Note + Pièces**, états de traitement (Accepté, Renvoyé, Sans Base, Rejeté, Suspendu), circuits multiples.
- Codespaces : `.devcontainer/devcontainer.json` et tâches `postCreateCommand`.

> Remplacez les valeurs d'exemple dans `.env` et `deploy/network.env` avant le déploiement.

## Démarrage en Codespaces (dev)
```bash
# dans Codespaces ou local avec Docker
cp .env.example .env
cp deploy/network.env.example deploy/network.env
docker compose up -d --build
# Accès dev :
# Front : http://localhost:5173 (vite dev) | Nginx (prod-like) : http://localhost:8080
# API : http://localhost:8000
```

## Build de production
```bash
# 1) Construire le front
docker compose run --rm frontend npm run build
# 2) Appliquer migrations et collectstatic
docker compose run --rm backend python manage.py migrate
docker compose run --rm backend python manage.py collectstatic --noinput
# 3) Démarrer l'ensemble derrière Nginx
docker compose up -d --build nginx
```

## Déploiement Nginx (VM bare-metal)
- Voir `deploy/nginx/cashmir.conf` (inclut TLS Let's Encrypt en exemple) et `deploy/nginx/ssl/README.md`.
- Fixer les IP internes (VPN) dans `deploy/network.env` et dans les upstreams Nginx.
- Autoriser **uniquement** le sous-réseau VPN (exemple `10.8.0.0/24`).

## Arborescence
```
cashmir-stack-full-emma/
  backend/
  frontend/
  deploy/
  .devcontainer/
  .github/workflows/
  docker-compose.yml
  .env.example
```

---

© 2025 Cashmir-stack-full-emma (scaffold). Remplacez les secrets avant prod.
