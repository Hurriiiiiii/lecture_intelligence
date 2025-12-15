
console.log('🔍 [Lecture] Checking authentication...');
const token = localStorage.getItem('access_token');
const userStr = localStorage.getItem('user');

if (!token || !userStr) {
    console.log('❌ [Lecture] Not authenticated, redirecting to login');
    window.location.replace('auth.html');
} else {
    console.log('✅ [Lecture] Authenticated, loading page');

    // Get lecture ID
    const urlParams = new URLSearchParams(window.location.search);
    const lectureId = parseInt(urlParams.get('id'));

    if (!lectureId) {
        alert('No lecture ID provided');
        window.location.href = 'index.html';
    } else {
        document.getElementById('lecture-id').textContent = lectureId;

        const chatContainer = document.getElementById('chat-container');
        const chatForm = document.getElementById('chat-form');
        const questionInput = document.getElementById('question-input');
        const summarizeBtn = document.getElementById('summarize-btn');
        const viewTranscriptBtn = document.getElementById('view-transcript-btn');
        const downloadPdfBtn = document.getElementById('download-pdf-btn');

        // Load recent lectures for sidebar
        async function loadRecentLectures() {
            try {
                const lectures = await API.listLectures();
                const recentLectures = lectures.slice(0, 5);
                
                const sidebarList = document.getElementById('recent-lectures');
                sidebarList.innerHTML = '';
                
                recentLectures.forEach(lecture => {
                    const item = document.createElement('div');
                    item.className = `sidebar-item ${lecture.id === lectureId ? 'active' : ''}`;
                    item.innerHTML = `
                        <div class="sidebar-item-title">${lecture.title}</div>
                        <div class="sidebar-item-meta">
                            ${lecture.source_type === 'youtube' ? '📺' : '📁'} 
                            ${new Date(lecture.created_at).toLocaleDateString()}
                        </div>
                    `;
                    item.onclick = () => {
                        if (lecture.id !== lectureId) {
                            window.location.href = `lecture.html?id=${lecture.id}`;
                        }
                    };
                    sidebarList.appendChild(item);
                });
            } catch (error) {
                console.error('Failed to load recent lectures:', error);
            }
        }

        // Load chat history
        async function loadChatHistory() {
            try {
                const data = await API.getChatHistory(lectureId);
                
                if (data.messages.length === 0) return;
                
                const emptyState = chatContainer.querySelector('.empty-state');
                if (emptyState) emptyState.remove();
                
                data.messages.forEach(msg => {
                    if (msg.role === 'user') {
                        addMessage('user', msg.content);
                    } else if (msg.role === 'assistant') {
                        addMessage('assistant', msg.content);
                    } else if (msg.role === 'summary') {
                        addMessage('summary', msg.content);
                    } else if (msg.role === 'error') {
                        addMessage('error', msg.content);
                    }
                });
                
                const hasSummary = data.messages.some(m => m.role === 'summary');
                if (hasSummary) {
                    downloadPdfBtn.style.display = 'inline-block';
                }
            } catch (error) {
                console.error('Failed to load chat history:', error);
            }
        }

        // Add message to chat
        function addMessage(type, content) {
            const emptyState = chatContainer.querySelector('.empty-state');
            if (emptyState) emptyState.remove();
            
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${type}`;
            
            if (type === 'summary') {
                messageDiv.innerHTML = `
                    <div class="summary-box">
                        <div class="summary-section">
                            <h3>📄 Brief Abstract</h3>
                            <p>${content.abstract}</p>
                        </div>
                        <hr class="summary-divider">
                        <div class="summary-section">
                            <h3>📘 Detailed Summary</h3>
                            <p>${content.detailed}</p>
                        </div>
                    </div>
                `;
            } else {
                const contentDiv = document.createElement('div');
                contentDiv.className = 'message-content';
                contentDiv.textContent = content;
                messageDiv.appendChild(contentDiv);
            }
            
            chatContainer.appendChild(messageDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }

        function showLoading() {
            const loadingDiv = document.createElement('div');
            loadingDiv.className = 'message assistant';
            loadingDiv.id = 'loading-message';
            loadingDiv.innerHTML = `
                <div class="message-content">
                    <div class="spinner" style="width: 30px; height: 30px; border-width: 3px;"></div>
                </div>
            `;
            chatContainer.appendChild(loadingDiv);
            chatContainer.scrollTop = chatContainer.scrollHeight;
        }

        function hideLoading() {
            const loadingMsg = document.getElementById('loading-message');
            if (loadingMsg) loadingMsg.remove();
        }

        // Handle question
        chatForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const question = questionInput.value.trim();
            if (!question) return;
            
            addMessage('user', question);
            questionInput.value = '';
            showLoading();
            
            try {
                const result = await API.sendMessage(lectureId, question);
                hideLoading();
                addMessage('assistant', result.content);
            } catch (error) {
                hideLoading();
                addMessage('error', 'Failed: ' + error.message);
            }
        });

        // Handle summarization
        summarizeBtn.addEventListener('click', async () => {
            summarizeBtn.disabled = true;
            summarizeBtn.textContent = 'Generating...';
            
            addMessage('user', 'Generate summary');
            showLoading();
            
            try {
                const result = await API.generateSummary(lectureId);
                hideLoading();
                addMessage('summary', result.content);
                downloadPdfBtn.style.display = 'inline-block';
            } catch (error) {
                hideLoading();
                addMessage('error', 'Failed: ' + error.message);
            } finally {
                summarizeBtn.disabled = false;
                summarizeBtn.textContent = '✨ Generate Summary';
            }
        });

        // View transcript
        viewTranscriptBtn.addEventListener('click', async () => {
            try {
                const result = await API.viewTranscript(lectureId);
                document.getElementById('transcript-content').textContent = result.transcript;
                document.getElementById('transcript-modal').classList.add('active');
            } catch (error) {
                alert('Failed to load transcript: ' + error.message);
            }
        });

        function closeTranscriptModal() {
            document.getElementById('transcript-modal').classList.remove('active');
        }

        // PDF download
        downloadPdfBtn.addEventListener('click', async () => {
            try {
                await API.downloadPDF(lectureId);
            } catch (error) {
                alert('Failed to download PDF: ' + error.message);
            }
        });

        // Close modal on outside click
        document.getElementById('transcript-modal').addEventListener('click', (e) => {
            if (e.target.id === 'transcript-modal') {
                closeTranscriptModal();
            }
        });

        // Make closeTranscriptModal globally accessible
        window.closeTranscriptModal = closeTranscriptModal;

        // Initialize
        loadRecentLectures();
        loadChatHistory();
    }
}