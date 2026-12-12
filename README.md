# To-Do List

Application de gestion de tâches construite avec Django.

## Fonctionnalités

- Ajouter, terminer, rouvrir et supprimer des tâches
- Filtrer par statut (toutes, en cours, terminées)
- Interface d'administration

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- Application : http://127.0.0.1:8000/
- Administration : http://127.0.0.1:8000/admin/

