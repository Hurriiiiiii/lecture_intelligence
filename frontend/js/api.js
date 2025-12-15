

const API_BASE = 'http://localhost:8000/api';

// ========== AUTH HELPER FUNCTIONS ==========
function checkAuth() {
    const token = localStorage.getItem('access_token');
    if (!token) {
        window.location.href = 'auth.html';
        return false;
    }
    return true;
}

function getCurrentUser() {
    const userStr = localStorage.getItem('user');
    return userStr ? JSON.parse(userStr) : null;
}

function getAuthHeader() {
    const token = localStorage.getItem('access_token');
    return token ? { 'Authorization': `Bearer ${token}` } : {};
}

function handleAuthError(response) {
    if (response.status === 401 || response.status === 403) {
        console.log('🚪 Auth error, clearing tokens and redirecting');
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
        window.location.href = 'auth.html';
        return true;
    }
    return false;
}
// ========== END AUTH HELPERS ==========

const API = {
    // Upload file
    uploadFile: async (file) => {
        const formData = new FormData();
        formData.append('file', file);
        
        const token = localStorage.getItem('access_token');
        
        console.log('📤 Uploading file with token:', token ? 'EXISTS' : 'MISSING');
        
        const response = await fetch(`${API_BASE}/upload/file`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`
            },
            body: formData,
        });
        
        console.log('📡 Upload response status:', response.status);
        
        if (handleAuthError(response)) return null;
        
        if (!response.ok) {
            const errorText = await response.text();
            console.error('Upload error response:', errorText);
            try {
                const error = JSON.parse(errorText);
                throw new Error(error.detail || 'Upload failed');
            } catch (e) {
                throw new Error('Upload failed: ' + response.status);
            }
        }
        
        const result = await response.json();
        console.log('✅ Upload successful:', result);
        return result;
    },

    // Transcribe file
    transcribeFile: async (lectureId) => {
        console.log('🎙️ Transcribing lecture:', lectureId);
        
        const response = await fetch(`${API_BASE}/transcribe/${lectureId}`, {
            method: 'POST',
            headers: getAuthHeader(),
        });
        
        console.log('📡 Transcribe response status:', response.status);
        
        if (handleAuthError(response)) return null;
        
        if (!response.ok) {
            const errorText = await response.text();
            console.error('Transcribe error response:', errorText);
            try {
                const error = JSON.parse(errorText);
                throw new Error(error.detail || 'Transcription failed');
            } catch (e) {
                throw new Error('Transcription failed: ' + response.status);
            }
        }
        
        const result = await response.json();
        console.log('✅ Transcribe successful:', result);
        return result;
    },

    // Transcribe YouTube
    transcribeYouTube: async (url) => {
        console.log('📺 Fetching YouTube:', url);
        
        const response = await fetch(`${API_BASE}/transcribe/youtube`, {
            method: 'POST',
            headers: { 
                'Content-Type': 'application/json',
                ...getAuthHeader()
            },
            body: JSON.stringify({ url }),
        });
        
        console.log('📡 YouTube response status:', response.status);
        
        if (handleAuthError(response)) return null;
        
        if (!response.ok) {
            const errorText = await response.text();
            console.error('YouTube error response:', errorText);
            try {
                const error = JSON.parse(errorText);
                throw new Error(error.detail || 'YouTube fetch failed');
            } catch (e) {
                throw new Error('YouTube fetch failed: ' + response.status);
            }
        }
        
        const result = await response.json();
        console.log('✅ YouTube successful:', result);
        return result;
    },

    // View transcript
    viewTranscript: async (lectureId) => {
        const response = await fetch(`${API_BASE}/transcribe/${lectureId}/view`, {
            headers: getAuthHeader()
        });
        
        if (handleAuthError(response)) return null;
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to fetch transcript');
        }
        
        return response.json();
    },

    // Chat
    sendMessage: async (lectureId, content) => {
        const response = await fetch(`${API_BASE}/chat/${lectureId}/message`, {
            method: 'POST',
            headers: { 
                'Content-Type': 'application/json',
                ...getAuthHeader()
            },
            body: JSON.stringify({ content }),
        });
        
        if (handleAuthError(response)) return null;
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Message failed');
        }
        
        return response.json();
    },

    getChatHistory: async (lectureId) => {
        const response = await fetch(`${API_BASE}/chat/${lectureId}/history`, {
            headers: getAuthHeader()
        });
        
        if (handleAuthError(response)) return null;
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to fetch chat history');
        }
        
        return response.json();
    },

    generateSummary: async (lectureId) => {
        const response = await fetch(`${API_BASE}/chat/${lectureId}/summary`, {
            method: 'POST',
            headers: getAuthHeader()
        });
        
        if (handleAuthError(response)) return null;
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Summarization failed');
        }
        
        return response.json();
    },

    // Lectures
    listLectures: async () => {
        console.log('📚 Fetching lectures list');
        
        const response = await fetch(`${API_BASE}/lectures`, {
            headers: getAuthHeader()
        });
        
        console.log('📡 Lectures response status:', response.status);
        
        if (handleAuthError(response)) return [];
        
        if (!response.ok) {
            const errorText = await response.text();
            console.error('Lectures error response:', errorText);
            throw new Error('Failed to fetch lectures');
        }
        
        const result = await response.json();
        console.log('✅ Lectures received:', result);
        return result;
    },

    // PDF Export
    downloadPDF: async (lectureId) => {
        const response = await fetch(`${API_BASE}/export/pdf/${lectureId}`, {
            headers: getAuthHeader()
        });
        
        if (handleAuthError(response)) return;
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || 'Failed to download PDF');
        }
        
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `lecture_${lectureId}_summary.pdf`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        window.URL.revokeObjectURL(url);
    },
    
    // Auth
    logout: () => {
        console.log('🚪 Logging out');
        localStorage.removeItem('access_token');
        localStorage.removeItem('user');
        window.location.href = 'auth.html';
    }
};