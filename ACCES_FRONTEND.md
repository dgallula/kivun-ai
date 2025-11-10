# 🌐 Accès au Frontend

## ✅ Frontend créé et connecté !

Un frontend moderne a été créé et est maintenant accessible.

## 🚀 Accès rapide

Une fois l'API lancée, ouvrez votre navigateur et allez sur :

**http://127.0.0.1:8000**

Le frontend sera automatiquement servi par FastAPI !

## 📋 Fonctionnalités disponibles

### 1. Créer un compte
- Entrez un email et un mot de passe
- Le compte sera créé dans la base de données
- Vous recevrez un message de confirmation

### 2. Se connecter
- Utilisez l'email et le mot de passe créés
- Un token JWT sera généré et stocké
- Vous serez automatiquement redirigé vers votre profil

### 3. Voir le profil
- Affiche vos informations utilisateur
- Nécessite d'être connecté (token JWT)
- Bouton de déconnexion disponible

## 🎨 Interface

- Design moderne avec dégradé violet
- Animations fluides
- Messages de succès/erreur
- Indicateur de statut API en temps réel
- Responsive (fonctionne sur mobile)

## 🔧 Si le frontend ne s'affiche pas

1. **Vérifiez que l'API est lancée** :
   ```powershell
   py -m uvicorn app.main:app --reload
   ```

2. **Accédez directement aux fichiers** :
   - Ouvrez `frontend/index.html` dans votre navigateur
   - Ou utilisez un serveur local :
     ```powershell
     cd frontend
     py -m http.server 8080
     ```
   Puis allez sur : http://localhost:8080

## 📝 Structure des fichiers

```
frontend/
├── index.html    # Page principale
├── style.css     # Styles CSS
├── app.js        # Logique JavaScript
└── README.md     # Documentation
```

## 🎯 Test rapide

1. Ouvrez http://127.0.0.1:8000
2. Créez un compte avec un email et mot de passe
3. Connectez-vous avec ces identifiants
4. Consultez votre profil

Tout est prêt ! 🎉

