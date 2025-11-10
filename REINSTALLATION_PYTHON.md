# Guide de réinstallation Python

## 📥 Étape 1 : Télécharger Python 3.12

1. Allez sur : https://www.python.org/downloads/
2. Téléchargez **Python 3.12.x** (la dernière version 3.12 stable)
   - ⚠️ **NE PAS** télécharger Python 3.14 (alpha) ou 3.13 (beta)
   - Choisissez la version **Windows installer (64-bit)**

## 🔧 Étape 2 : Installer Python 3.12

1. Lancez l'installateur téléchargé
2. ⚠️ **IMPORTANT** : Cochez **"Add Python to PATH"** en bas de la fenêtre
3. Cliquez sur **"Install Now"**
4. Attendez la fin de l'installation

## ✅ Étape 3 : Vérifier l'installation

Ouvrez un **nouveau terminal PowerShell** et testez :

```powershell
python --version
# Devrait afficher : Python 3.12.x

py --version
# Devrait afficher : Python 3.12.x
```

## 📦 Étape 4 : Réinstaller les dépendances

Dans le dossier du projet :

```powershell
# Aller dans le dossier du projet
cd "C:\Users\דוד גלולה\Desktop\kivun ai"

# Installer toutes les dépendances
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

## 🚀 Étape 5 : Vérifier que tout fonctionne

```powershell
# Tester les imports
py -c "import pydantic; import fastapi; import sqlalchemy; print('✅ Tout fonctionne!')"

# Lancer l'application
py -m uvicorn app.main:app --reload
```

## 🎯 Résultat attendu

Après ces étapes, vous devriez avoir :
- ✅ Python 3.12 installé et fonctionnel
- ✅ Toutes les dépendances installées sans erreur
- ✅ Application qui démarre correctement

## ⚠️ Note importante

Si vous avez plusieurs versions de Python installées, `py` utilisera la dernière version installée. Si vous voulez forcer Python 3.12 :

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m uvicorn app.main:app --reload
```



