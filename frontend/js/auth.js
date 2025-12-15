// Tab switching
const authTabs = document.querySelectorAll('.auth-tab');
const authForms = document.querySelectorAll('.auth-form');

authTabs.forEach(tab => {
    tab.addEventListener('click', () => {
        const tabName = tab.dataset.tab;
        
        authTabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        
        authForms.forEach(form => {
            form.classList.remove('active');
            if (form.id === `${tabName}-form`) {
                form.classList.add('active');
            }
        });
        
        document.querySelectorAll('.error-message').forEach(el => {
            el.classList.add('hidden');
        });
    });
});

// Login form
const loginForm = document.getElementById('login-form');
const loginError = document.getElementById('login-error');

loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    loginError.classList.add('hidden');
    
    const username = document.getElementById('login-username').value;
    const password = document.getElementById('login-password').value;
    
    const submitBtn = loginForm.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    submitBtn.disabled = true;
    submitBtn.textContent = 'Logging in...';
    
    try {
        console.log('🔐 Attempting login for:', username);
        
        const response = await fetch('http://localhost:8000/api/auth/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ username, password })
        });
        
        console.log('📡 Response status:', response.status);
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Login failed');
        }
        
        const data = await response.json();
        console.log('✅ Login successful:', data);
        
        // Store data
        localStorage.setItem('access_token', data.access_token);
        localStorage.setItem('user', JSON.stringify(data.user));
        
        console.log('✅ Credentials stored');
        console.log('Token exists:', !!localStorage.getItem('access_token'));
        console.log('User exists:', !!localStorage.getItem('user'));
        
        // Redirect
        console.log('🔄 Redirecting to index.html');
        window.location.href = 'index.html';
        
    } catch (error) {
        console.error('❌ Login error:', error);
        loginError.textContent = error.message;
        loginError.classList.remove('hidden');
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
    }
});

// Register form
const registerForm = document.getElementById('register-form');
const registerError = document.getElementById('register-error');

registerForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    registerError.classList.add('hidden');
    
    const email = document.getElementById('register-email').value;
    const username = document.getElementById('register-username').value;
    const password = document.getElementById('register-password').value;
    const full_name = document.getElementById('register-fullname').value;
    
    const submitBtn = registerForm.querySelector('button[type="submit"]');
    const originalText = submitBtn.textContent;
    submitBtn.disabled = true;
    submitBtn.textContent = 'Creating account...';
    
    try {
        console.log('📝 Attempting registration for:', username);
        
        const response = await fetch('http://localhost:8000/api/auth/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email, username, password, full_name })
        });
        
        console.log('📡 Response status:', response.status);
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Registration failed');
        }
        
        const data = await response.json();
        console.log('✅ Registration successful:', data);
        
        // Store data
        localStorage.setItem('access_token', data.access_token);
        localStorage.setItem('user', JSON.stringify(data.user));
        
        console.log('✅ Credentials stored');
        console.log('Token exists:', !!localStorage.getItem('access_token'));
        console.log('User exists:', !!localStorage.getItem('user'));
        
        // Redirect
        console.log('🔄 Redirecting to index.html');
        window.location.href = 'index.html';
        
    } catch (error) {
        console.error('❌ Registration error:', error);
        registerError.textContent = error.message;
        registerError.classList.remove('hidden');
        submitBtn.disabled = false;
        submitBtn.textContent = originalText;
    }
});

console.log('✅ Auth.js loaded successfully');