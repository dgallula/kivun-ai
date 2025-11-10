# 🚀 Solution Rapide - Docker (Recommandé)

## Pourquoi Docker ?

- ✅ Utilise Python 3.12 automatiquement
- ✅ Pas besoin de réinstaller Python
- ✅ Fonctionne sur n'importe quel Windows
- ✅ Inclut PostgreSQL automatiquement

## 📦 Installation Docker

1. **Télécharger Docker Desktop** :
   - https://www.docker.com/products/docker-desktop/
   - Installez et redémarrez

2. **Vérifier l'installation** :
   ```powershell
   docker --version
   docker-compose --version
   ```

## 🚀 Lancer l'application

Une fois Docker installé :

```powershell
# Dans le dossier du projet
cd "C:\Users\דוד גלולה\Desktop\kivun ai"

# Lancer avec Docker Compose (inclut PostgreSQL)
docker-compose up --build
```

L'application sera accessible sur : **http://localhost:8000**

## 📝 Commandes utiles

```powershell
# Arrêter l'application
docker-compose down

# Voir les logs
docker-compose logs -f

# Reconstruire après modifications
docker-compose up --build
```

## 🎯 Avantages

- ✅ Pas besoin de Python 3.12 sur votre machine
- ✅ PostgreSQL inclus automatiquement
- ✅ Environnement isolé et propre
- ✅ Fonctionne immédiatement

---

# 🔧 Solution Alternative : Visual C++ Redistributables

Si vous préférez ne pas utiliser Docker :

1. **Télécharger** : https://aka.ms/vs/17/release/vc_redist.x64.exe
2. **Installer**
3. **Redémarrer** le terminal
4. **Réessayer** :
   ```powershell
   py -m pip install --force-reinstall pydantic
   py -m uvicorn app.main:app --reload
   ```


