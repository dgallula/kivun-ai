# ✅ Commandes Correctes pour Windows PowerShell

## ⚠️ Important : Utiliser `py` au lieu de `python`

Sur Windows, utilisez **TOUJOURS** `py` au lieu de `python` :

```powershell
# ❌ NE FONCTIONNE PAS :
python --version
python -m pip install
python -m uvicorn

# ✅ UTILISEZ À LA PLACE :
py --version
py -m pip install
py -m uvicorn
```

## 📋 Commandes Essentielles

### Vérifier Python
```powershell
py --version
```

### Installer les dépendances
```powershell
py -m pip install -r requirements.txt
```

### Lancer l'application
```powershell
py -m uvicorn app.main:app --reload
```

### Tester les imports
```powershell
py -c "import sqlalchemy; print('OK')"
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

## 🔧 Pourquoi `python` ne fonctionne pas ?

Windows n'ajoute pas toujours `python.exe` au PATH. Le launcher `py.exe` est installé par défaut et trouve automatiquement toutes les versions de Python installées.

## 💡 Astuce

Si vous voulez que `python` fonctionne, vous devez :
1. Réinstaller Python
2. Cocher **"Add Python to PATH"** lors de l'installation
3. OU ajouter manuellement Python au PATH système

Mais `py` fonctionne toujours et c'est la méthode recommandée sur Windows !



