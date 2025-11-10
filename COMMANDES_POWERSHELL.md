# Commandes PowerShell - Alternatives

## 🔍 Vérifier Python installé

Si `python --version` ne fonctionne pas, essayez :

```powershell
# Option 1 : Utiliser py
py --version

# Option 2 : Chemin complet
& "C:\Users\דוד גלולה\AppData\Local\Programs\Python\Python314\python.exe" --version

# Option 3 : Trouver Python
Get-Command python -ErrorAction SilentlyContinue
Get-Command py -ErrorAction SilentlyContinue
```

## 📦 Installer les dépendances

```powershell
# Utiliser py (recommandé)
py -m pip install -r requirements.txt

# Si py ne fonctionne pas, chemin complet
& "C:\Users\דוד גלולה\AppData\Local\Programs\Python\Python314\python.exe" -m pip install -r requirements.txt
```

## 🚀 Lancer l'application

```powershell
# Option 1
py -m uvicorn app.main:app --reload

# Option 2 : Chemin complet
& "C:\Users\דוד גלולה\AppData\Local\Programs\Python\Python314\python.exe" -m uvicorn app.main:app --reload
```

## 🔧 Ajouter Python au PATH (si nécessaire)

```powershell
# Vérifier le PATH actuel
$env:PATH -split ';' | Select-String -Pattern "Python"

# Ajouter temporairement (pour cette session)
$env:PATH += ";C:\Users\דוד גלולה\AppData\Local\Programs\Python\Python314;C:\Users\דוד גלולה\AppData\Local\Programs\Python\Python314\Scripts"

# Pour ajouter définitivement, utilisez l'interface graphique :
# Paramètres Windows > Variables d'environnement > PATH
```

## ✅ Tester les imports

```powershell
# Avec py
py -c "import sqlalchemy; print('SQLAlchemy OK')"

# Avec chemin complet
& "C:\Users\דוד גלולה\AppData\Local\Programs\Python\Python314\python.exe" -c "import sqlalchemy; print('OK')"
```

## 📝 Commandes utiles

```powershell
# Lister les versions Python installées
Get-ChildItem "C:\Users\דוד גלולה\AppData\Local\Programs\Python\" -Directory

# Vérifier où pip installe les packages
py -m pip show sqlalchemy

# Lister tous les packages installés
py -m pip list
```



