
// Auto-redirect if not authenticated
(function() {
    const token = localStorage.getItem('access_token');
    const user = localStorage.getItem('user');
    
    if (!token || !user) {
        console.log('❌ No auth, redirecting to login');
        window.location.replace('auth.html');
        return;
    }
})();


// const hasToken = localStorage.getItem('access_token');
// const hasUser = localStorage.getItem('user');

// console.log('🔍 [Home] Auth check - Token:', !!hasToken, 'User:', !!hasUser);

// if (!hasToken || !hasUser) {
//     console.log('❌ [Home] Redirecting to auth');
//     window.location.href = 'auth.html';
// }

// // If we get here, we're authenticated
// console.log('✅ [Home] Authenticated');

// Parse user
try {
    const user = JSON.parse(localStorage.getItem('user'));
    const userNameEl = document.getElementById('user-name');
    if (userNameEl) {
        userNameEl.textContent = user.full_name || user.username;
    }
} catch (e) {
    console.error('Failed to parse user:', e);
}

// Rest of home.js - all the event listeners
const tabs = document.querySelectorAll('.tab');
const tabContents = document.querySelectorAll('.tab-content');

tabs.forEach(tab => {
    tab.addEventListener('click', () => {
        const tabName = tab.dataset.tab;
        tabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        tabContents.forEach(content => {
            content.classList.remove('active');
            if (content.id === `${tabName}-tab`) {
                content.classList.add('active');
            }
        });
    });
});

const fileInput = document.getElementById('file-input');
const uploadZone = document.getElementById('upload-zone');
const loadingState = document.getElementById('loading-state');
const statusText = document.getElementById('status-text');

fileInput.addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    
    try {
        uploadZone.style.display = 'none';
        loadingState.classList.remove('hidden');
        statusText.textContent = 'Uploading file...';
        
        console.log('📤 Uploading:', file.name);
        const uploadResult = await API.uploadFile(file);
        console.log('✅ Upload result:', uploadResult);
        
        if (!uploadResult || !uploadResult.lecture_id) {
            throw new Error('No lecture ID returned');
        }
        
        statusText.textContent = 'Transcribing...';
        const transcribeResult = await API.transcribeFile(uploadResult.lecture_id);
        console.log('✅ Transcribe result:', transcribeResult);
        
        statusText.textContent = `Done! Title: "${transcribeResult.title}"`;
        
        setTimeout(() => {
            window.location.href = `lecture.html?id=${uploadResult.lecture_id}`;
        }, 1500);
        
    } catch (error) {
        console.error('❌ Error:', error);
        alert('Error: ' + error.message);
        uploadZone.style.display = 'block';
        loadingState.classList.add('hidden');
        fileInput.value = '';
    }
});

const youtubeForm = document.getElementById('youtube-form');
const youtubeUrl = document.getElementById('youtube-url');

youtubeForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const url = youtubeUrl.value.trim();
    if (!url) return;
    
    try {
        youtubeForm.style.display = 'none';
        loadingState.classList.remove('hidden');
        statusText.textContent = 'Fetching YouTube...';
        
        console.log('📺 Fetching:', url);
        const result = await API.transcribeYouTube(url);
        console.log('✅ Result:', result);
        
        if (!result || !result.lecture_id) {
            throw new Error('No lecture ID returned');
        }
        
        statusText.textContent = `Done! Title: "${result.title}"`;
        
        setTimeout(() => {
            window.location.href = `lecture.html?id=${result.lecture_id}`;
        }, 1500);
        
    } catch (error) {
        console.error('❌ Error:', error);
        alert('Error: ' + error.message);
        youtubeForm.style.display = 'flex';
        loadingState.classList.add('hidden');
        youtubeUrl.value = '';
    }
});

uploadZone.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadZone.style.borderColor = '#4B8BF4';
    uploadZone.style.background = '#f9fafb';
});

uploadZone.addEventListener('dragleave', () => {
    uploadZone.style.borderColor = '#d1d5db';
    uploadZone.style.background = 'white';
});

uploadZone.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadZone.style.borderColor = '#d1d5db';
    uploadZone.style.background = 'white';
    
    const file = e.dataTransfer.files[0];
    if (file) {
        fileInput.files = e.dataTransfer.files;
        fileInput.dispatchEvent(new Event('change'));
    }
});