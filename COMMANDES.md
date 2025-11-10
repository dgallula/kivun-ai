# Commandes utiles

## ⚠️ Important : Utiliser `py -m pip` au lieu de `pip`

Sur Windows, utilisez toujours :
```powershell
py -m pip <commande>
```

Au lieu de :
```powershell
pip <commande>  # ❌ Ne fonctionne pas
```

## 📦 Installation des dépendances

```powershell
py -m pip install -r requirements.txt
```

## 🚀 Lancer l'application

```powershell
py -m uvicorn app.main:app --reload
```

## 🛑 Arrêter l'application

```powershell
Get-Process python | Stop-Process -Force
```

## 🔍 Vérifier que l'application fonctionne

```powershell
Invoke-WebRequest -Uri http://localhost:8000/health -UseBasicParsing
```

## 📚 Autres commandes utiles

### Mettre à jour pip
```powershell
py -m pip install --upgrade pip
```

### Installer un package
```powershell
py -m pip install nom-du-package
```

### Lister les packages installés
```powershell
py -m pip list
```

### Migrations Alembic
```powershell
py -m alembic revision --autogenerate -m "Initial migration"
py -m alembic upgrade head
```

### Lancer les tests
```powershell
py -m pytest tests/
```

