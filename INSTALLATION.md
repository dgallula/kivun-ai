# Guide d'installation

## Étape 1 : Installer Python

1. **Télécharger Python** :
   - Allez sur https://www.python.org/downloads/
   - Téléchargez Python 3.11 ou 3.12
   - ⚠️ **IMPORTANT** : Cochez "Add Python to PATH" lors de l'installation

2. **Vérifier l'installation** :
   ```powershell
   python --version
   ```

## Étape 2 : Installer les dépendances

Une fois Python installé, dans le terminal PowerShell :

```powershell
# Installer toutes les dépendances
python -m pip install -r requirements.txt
```

## Étape 3 : Créer le fichier .env

```powershell
Copy-Item env.example .env
```

Puis éditez `.env` avec vos identifiants PostgreSQL.

## Étape 4 : Lancer l'application

```powershell
python -m uvicorn app.main:app --reload
```

## Alternative : Utiliser py (si disponible)

Si vous avez `py` disponible :

```powershell
py -m pip install -r requirements.txt
py -m uvicorn app.main:app --reload
```

