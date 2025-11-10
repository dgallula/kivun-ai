# Frontend - Interface Utilisateur

Interface web simple et moderne pour interagir avec l'API REST.

## 🚀 Utilisation

### Option 1 : Ouvrir directement dans le navigateur

1. Assurez-vous que l'API est lancée :
   ```powershell
   py -m uvicorn app.main:app --reload
   ```

2. Ouvrez `frontend/index.html` dans votre navigateur (double-clic)

### Option 2 : Utiliser un serveur local (recommandé)

Pour éviter les problèmes CORS, utilisez un serveur local :

```powershell
# Avec Python
cd frontend
py -m http.server 8080

# Puis ouvrez : http://localhost:8080
```

## 📋 Fonctionnalités

- ✅ **Créer un compte** : Inscription d'un nouvel utilisateur
- ✅ **Se connecter** : Authentification et obtention du token JWT
- ✅ **Voir le profil** : Affichage des informations de l'utilisateur connecté
- ✅ **Statut API** : Indicateur visuel de l'état de l'API

## 🎨 Interface

Interface moderne avec :
- Design responsive
- Animations fluides
- Messages d'erreur/succès
- Indicateur de statut API en temps réel

## 🔧 Configuration

Si votre API tourne sur un autre port, modifiez dans `app.js` :

```javascript
const API_BASE_URL = 'http://127.0.0.1:8000/api/v1';
```

