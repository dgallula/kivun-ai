// Configuration de l'API
const API_BASE_URL = 'http://127.0.0.1:8000/api/v1';

// Gestion des onglets
function showTab(tabName) {
    // Masquer tous les onglets
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Afficher l'onglet sélectionné
    document.getElementById(`${tabName}-tab`).classList.add('active');
    event.target.classList.add('active');
}

// Vérifier le statut de l'API
async function checkApiStatus() {
    const indicator = document.getElementById('api-status-indicator');
    const text = document.getElementById('api-status-text');
    
    try {
        const response = await fetch('http://127.0.0.1:8000/health');
        if (response.ok) {
            indicator.className = 'status-dot online';
            text.textContent = 'API en ligne';
        } else {
            throw new Error('API non disponible');
        }
    } catch (error) {
        indicator.className = 'status-dot offline';
        text.textContent = 'API hors ligne';
    }
}

// Afficher un message
function showMessage(elementId, message, type) {
    const element = document.getElementById(elementId);
    element.textContent = message;
    element.className = `message ${type}`;
    element.style.display = 'block';
    
    // Masquer après 5 secondes
    setTimeout(() => {
        element.style.display = 'none';
    }, 5000);
}

// Créer un compte
document.getElementById('register-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const email = document.getElementById('register-email').value;
    const password = document.getElementById('register-password').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/users`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ email, password }),
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showMessage('register-message', `✅ Compte créé avec succès! ID: ${data.id}`, 'success');
            document.getElementById('register-form').reset();
            // Basculer vers l'onglet login
            setTimeout(() => {
                showTab('login');
                document.querySelectorAll('.tab-btn')[1].classList.add('active');
            }, 2000);
        } else {
            showMessage('register-message', `❌ Erreur: ${data.detail || 'Erreur inconnue'}`, 'error');
        }
    } catch (error) {
        showMessage('register-message', `❌ Erreur de connexion: ${error.message}`, 'error');
    }
});

// Se connecter
document.getElementById('login-form').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const email = document.getElementById('login-email').value;
    const password = document.getElementById('login-password').value;
    
    try {
        const response = await fetch(`${API_BASE_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ email, password }),
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Sauvegarder le token
            localStorage.setItem('token', data.access_token);
            showMessage('login-message', '✅ Connexion réussie!', 'success');
            document.getElementById('login-form').reset();
            
            // Charger le profil
            setTimeout(() => {
                loadProfile();
                showTab('profile');
                document.querySelectorAll('.tab-btn')[2].classList.add('active');
            }, 1000);
        } else {
            showMessage('login-message', `❌ Erreur: ${data.detail || 'Email ou mot de passe incorrect'}`, 'error');
        }
    } catch (error) {
        showMessage('login-message', `❌ Erreur de connexion: ${error.message}`, 'error');
    }
});

// Charger le profil utilisateur
async function loadProfile() {
    const token = localStorage.getItem('token');
    const profileContent = document.getElementById('profile-content');
    const profileMessage = document.getElementById('profile-message');
    
    if (!token) {
        profileContent.innerHTML = '<p class="info-text">Connectez-vous pour voir votre profil</p>';
        return;
    }
    
    try {
        const response = await fetch(`${API_BASE_URL}/users/me`, {
            method: 'GET',
            headers: {
                'Authorization': `Bearer ${token}`,
            },
        });
        
        const data = await response.json();
        
        if (response.ok) {
            profileContent.innerHTML = `
                <div class="profile-info">
                    <p><strong>ID:</strong> ${data.id}</p>
                    <p><strong>Email:</strong> ${data.email}</p>
                </div>
                <button class="btn btn-primary" onclick="logout()" style="margin-top: 20px;">Se déconnecter</button>
            `;
            showMessage('profile-message', '✅ Profil chargé avec succès', 'success');
        } else {
            if (response.status === 401) {
                localStorage.removeItem('token');
                profileContent.innerHTML = '<p class="info-text">Session expirée. Veuillez vous reconnecter.</p>';
                showMessage('profile-message', '❌ Session expirée', 'error');
            } else {
                showMessage('profile-message', `❌ Erreur: ${data.detail || 'Erreur inconnue'}`, 'error');
            }
        }
    } catch (error) {
        showMessage('profile-message', `❌ Erreur de connexion: ${error.message}`, 'error');
    }
}

// Déconnexion
function logout() {
    localStorage.removeItem('token');
    document.getElementById('profile-content').innerHTML = '<p class="info-text">Connectez-vous pour voir votre profil</p>';
    showMessage('profile-message', '✅ Déconnexion réussie', 'success');
    showTab('login');
    document.querySelectorAll('.tab-btn')[1].classList.add('active');
}

// Vérifier le statut de l'API au chargement et toutes les 30 secondes
checkApiStatus();
setInterval(checkApiStatus, 30000);

// Charger le profil si un token existe
if (localStorage.getItem('token')) {
    loadProfile();
}

