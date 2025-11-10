# Guide de démarrage rapide

## 🚀 Démarrage en 4 étapes

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 2. Configurer l'environnement
Créez un fichier `.env` à partir de `env.example` :
```bash
# Sur Windows PowerShell:
Copy-Item env.example .env

# Sur Linux/Mac:
cp env.example .env
```

Puis éditez `.env` avec vos identifiants de base de données PostgreSQL.

### 3. Initialiser la base de données
```bash
# Créer la migration initiale
alembic revision --autogenerate -m "Initial migration"

# Appliquer les migrations
alembic upgrade head
```

### 4. Lancer l'application
```bash
uvicorn app.main:app --reload
```

L'API sera accessible sur : **http://localhost:8000**

## 📚 Documentation interactive

Une fois l'application lancée, accédez à :
- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

## 🧪 Tester l'API

### Créer un utilisateur
```bash
curl -X POST "http://localhost:8000/api/v1/users" \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "secure123"}'
```

### Se connecter
```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "secure123"}'
```

### Accéder à son profil (avec token JWT)
```bash
curl -X GET "http://localhost:8000/api/v1/users/me" \
  -H "Authorization: Bearer VOTRE_TOKEN_JWT"
```

## ✅ Vérification

Testez le health check :
```bash
curl http://localhost:8000/health
```

## 🐛 Dépannage

**Erreur de connexion à la base de données** :
- Vérifiez que PostgreSQL est démarré
- Vérifiez les identifiants dans `.env`
- Vérifiez que la base de données existe

**Erreur d'import** :
- Assurez-vous d'avoir installé toutes les dépendances : `pip install -r requirements.txt`

