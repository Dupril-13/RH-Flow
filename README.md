# RH-Flow

**RH-Flow** est une plateforme de gestion des ressources humaines (SIRH) moderne, fluide et intuitive. Elle est conçue pour simplifier les processus administratifs au sein des entreprises en utilisant les dernières technologies web.

## 🚀 Technologies

- **Backend :** [Django 5.x](https://docs.djangoproject.com/en/5.0/) (Python 3.10+)
- **Frontend :** [Tailwind CSS](https://tailwindcss.com/) pour un design réactif et épuré.
- **Interactivité :** JavaScript Vanilla (sans framework lourd).
- **Base de données :** SQLite (développement) / PostgreSQL (production recommandée).

## ✨ Fonctionnalités (Prévues ou Implémentées)

- **Tableau de bord :** Vue d'ensemble des effectifs, des absences et des alertes.
- **Gestion des Employés :** Dossier collaborateur complet (données personnelles, contrats, documents).
- **Gestion des Absences :** Système de demande de congés avec workflow d'approbation.
- **Suivi du Temps :** Pointage et suivi des heures travaillées.
- **Paie :** Génération et archivage des bulletins de salaire (simplifié).
- **Recrutement :** Suivi des candidatures et des entretiens.

## 🛠️ Installation

### 1. Clonage du projet
```bash
git clone <url-du-depot>
cd RH-Flow
```

### 2. Création de l'environnement virtuel
```bash
python -m venv venv

# Windows
source venv/Scripts/activate
# Linux/macOS
source venv/bin/activate
```

### 3. Installation des dépendances
```bash
pip install -r requirements.txt
```

### 4. Configuration de la base de données
```bash
python manage.py migrate
```

### 5. Création d'un super-utilisateur (Admin)
```bash
python manage.py createsuperuser
```

### 6. Lancement du serveur
```bash
python manage.py runserver
```
Accédez à l'application via `http://127.0.0.1:8000/`.

## 🎨 Intégration Tailwind CSS

Le projet utilise Tailwind CSS. Pour compiler les styles (si vous utilisez `django-tailwind` ou un build process externe) :

```bash
# Exemple avec django-tailwind
python manage.py tailwind start
```

## 📂 Structure du Projet

- `rh_flow/` : Dossier principal de configuration du projet.
- `apps/` : Contient les différentes applications Django (employees, leave, core, etc.).
- `static/` : Fichiers CSS, images et scripts JS.
- `templates/` : Fichiers HTML utilisant le moteur de template Django.

## 📝 Licence

Ce projet est sous licence MIT.

---
*Développé avec amour par Dupril.*
