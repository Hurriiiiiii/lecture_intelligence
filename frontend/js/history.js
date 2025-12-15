// ========== AUTH CHECK ==========
console.log('🔍 [History] Checking authentication...');
const token = localStorage.getItem('access_token');
const userStr = localStorage.getItem('user');

if (!token || !userStr) {
    console.log('❌ [History] Not authenticated, redirecting to login');
    window.location.replace('auth.html');
} else {
    console.log('✅ [History] Authenticated, loading history');

    const historyContainer = document.getElementById('history-container');

    async function loadHistory() {
        try {
            console.log('📚 Fetching lectures...');
            
            const lectures = await API.listLectures();
            
            console.log('✅ Lectures received:', lectures);
            
            historyContainer.innerHTML = '';
            
            if (!lectures || lectures.length === 0) {
                historyContainer.innerHTML = `
                    <div class="empty-state">
                        <div class="empty-icon">📭</div>
                        <h3>No lectures yet</h3>
                        <p>Upload your first lecture to get started</p>
                    </div>
                `;
                return;
            }
            
            lectures.forEach(lecture => {
                const card = document.createElement('div');
                card.className = 'lecture-card';
                card.innerHTML = `
                    <h3>${lecture.title}</h3>
                    <p class="lecture-meta">
                        ${lecture.source_type === 'youtube' ? '📺' : '📁'} ${lecture.source_type}
                        • ${new Date(lecture.created_at).toLocaleDateString()}
                    </p>
                    ${lecture.abstract ? `<p class="lecture-abstract">${lecture.abstract.substring(0, 150)}...</p>` : ''}
                    <button class="btn btn-primary btn-sm" onclick="window.location.href='lecture.html?id=${lecture.id}'">
                        View Lecture
                    </button>
                `;
                historyContainer.appendChild(card);
            });
            
        } catch (error) {
            console.error('❌ Failed to load history:', error);
            historyContainer.innerHTML = `
                <div class="empty-state">
                    <div class="empty-icon">❌</div>
                    <h3>Failed to load history</h3>
                    <p>${error.message}</p>
                    <button class="btn btn-secondary" onclick="loadHistory()">
                        Try Again
                    </button>
                </div>
            `;
        }
    }

    loadHistory();
}
