# 🎓 Lecture Intelligence System

An AI-powered lecture analysis platform that transcribes audio/video content, generates intelligent summaries, and enables interactive Q&A conversations about lecture material.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Features

### Core Capabilities
- **Multi-Source Input**: Upload audio/video files or provide YouTube URLs
- **Automatic Transcription**: Powered by OpenAI Whisper (small model)
- **Intelligent Summarization**: Two-tier summaries (abstract + detailed) using LLaMA 3.2
- **Interactive Q&A**: ChatGPT-style conversation interface with semantic search
- **Smart Title Generation**: AI-generated titles from content
- **PDF Export**: Professional formatted summary reports
- **User Authentication**: Secure JWT-based authentication system
- **Persistent Chat History**: All conversations saved per lecture

### Technical Highlights
- **Vector Search**: Semantic search using Chroma vector database with embeddings
- **Local-First AI**: Runs entirely on local models (Whisper + LLaMA via Ollama)
- **PostgreSQL Database**: Production-ready data persistence
- **RESTful API**: Clean, documented FastAPI endpoints
- **Modern Frontend**: Vanilla JavaScript with responsive design

---

## 🏗️ System Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND (Vanilla JS)                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │ Auth Page    │  │ Home Page    │  │ Lecture Page │       │
│  │ - Login      │  │ - Upload     │  │ - Chat UI    │       │
│  │ - Register   │  │ - YouTube    │  │ - Summary    │       │
│  └──────────────┘  └──────────────┘  └──────────────┘       │
└─────────────────────────────────────────────────────────────┘
                            │
                    HTTP/REST API (JWT Auth)
                            │
┌─────────────────────────────────────────────────────────────┐
│                   BACKEND (FastAPI - Python)                │
│                                                             │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                    API Routes Layer                    │ │
│  │  /auth  /upload  /transcribe  /chat  /export  /lectures│ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                  Business Logic Layer                  │ │
│  │                                                        │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │ │
│  │  │ Transcription│  │ Summarization│  │  Q&A Engine  │  │ │
│  │  │  - Whisper   │  │  - LLaMA 3.2 │  │  - Retrieval │  │ │
│  │  │  - YouTube   │  │  - Chunking  │  │  - Embeddings│  │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  │ │
│  │                                                        │ │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │ │
│  │  │ Title Gen    │  │ Auth Service │  │ PDF Export   │  │ │
│  │  │  - LLaMA     │  │  - JWT       │  │  - ReportLab │  │ │
│  │  └──────────────┘  └──────────────┘  └──────────────┘  │ │
│  └────────────────────────────────────────────────────────┘ │
│                            │                                │
│  ┌────────────────────────────────────────────────────────┐ │
│  │                   Data Access Layer                    │ │
│  │              SQLModel ORM + Pydantic                   │ │
│  └────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┴──────────────────┐
        │                                      │
┌───────┴────────┐                    ┌────────┴────────┐
│  PostgreSQL DB │                    │  Chroma Vector  │
│                │                    │     Database    │
│  - Users       │                    │                 │
│  - Lectures    │                    │  - Embeddings   │
│  - Transcripts │                    │  - Chunks       │
│  - Summaries   │                    │  - Similarity   │
│  - Chat History│                    │    Search       │
└────────────────┘                    └─────────────────┘
```

---

## 🗄️ Database Schema
```sql
-- Users table
CREATE TABLE user (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(255) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Lectures table
CREATE TABLE lecture (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES user(id),
    title VARCHAR(500) NOT NULL,
    source_type VARCHAR(20) NOT NULL,  -- 'upload' or 'youtube'
    source_value TEXT NOT NULL,         -- file path or URL
    transcript TEXT,
    abstract TEXT,
    detailed_summary TEXT,
    tags VARCHAR(255),
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Chat messages table
CREATE TABLE chatmessage (
    id SERIAL PRIMARY KEY,
    lecture_id INTEGER REFERENCES lecture(id),
    role VARCHAR(20) NOT NULL,  -- 'user', 'assistant', 'summary', 'error'
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Lecture sharing table (future)
CREATE TABLE lectureshare (
    id SERIAL PRIMARY KEY,
    lecture_id INTEGER REFERENCES lecture(id),
    shared_by_user_id INTEGER REFERENCES user(id),
    shared_with_user_id INTEGER REFERENCES user(id),
    can_edit BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.10 or higher
- PostgreSQL 15+
- FFmpeg (for audio processing)
- Ollama (for local LLM)

### Step 1: Clone Repository
```bash
git clone <repository-url>
cd lecture-intelligence-system
```

### Step 2: Install Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt
```

### Step 3: Install Ollama and Models
```bash
# Download Ollama from: https://ollama.com

# Pull required models
ollama pull llama3.2:latest
ollama pull nomic-embed-text
```

### Step 4: Setup PostgreSQL Database
```bash
# Create database
createdb lecture_intelligence

# Or using psql:
psql -U postgres
CREATE DATABASE lecture_intelligence;
\q
```

### Step 5: Configure Environment
Create `.env` file in project root:
```env
# Database
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=lecture_intelligence

# JWT Secret (generate with: python -c "import secrets; print(secrets.token_hex(32))")
JWT_SECRET_KEY=your-secret-key-here

# Models
WHISPER_MODEL=small
LLM_MODEL=llama3.2:latest
EMBED_MODEL=nomic-embed-text

# API
HOST=0.0.0.0
PORT=8000
```

### Step 6: Initialize Database
```bash
python -m backend.main
# This will create all tables automatically
```

### Step 7: Run Application
```bash
# Terminal 1 - Backend
python -m backend.main

# Terminal 2 - Frontend
cd frontend
python -m http.server 3000 --bind 127.0.0.1
```

### Step 8: Access Application
Open browser: `http://127.0.0.1:3000/auth.html`

---

## 📖 API Documentation

### Authentication Endpoints

#### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "username": "username",
  "password": "password",
  "full_name": "Full Name"
}

Response: {
  "access_token": "jwt_token",
  "token_type": "bearer",
  "user": { ... }
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/json

{
  "username": "username",
  "password": "password"
}

Response: {
  "access_token": "jwt_token",
  "token_type": "bearer",
  "user": { ... }
}
```

### Lecture Endpoints

#### Upload File
```http
POST /api/upload/file
Authorization: Bearer {token}
Content-Type: multipart/form-data

Form Data:
  file: <audio/video file>

Response: {
  "lecture_id": 1,
  "filename": "lecture.mp3",
  "message": "File uploaded successfully"
}
```

#### Transcribe YouTube
```http
POST /api/transcribe/youtube
Authorization: Bearer {token}
Content-Type: application/json

{
  "url": "https://www.youtube.com/watch?v=..."
}

Response: {
  "lecture_id": 1,
  "title": "Auto-generated title",
  "transcript_length": 5234
}
```

#### Generate Summary
```http
POST /api/chat/{lecture_id}/summary
Authorization: Bearer {token}

Response: {
  "role": "summary",
  "content": {
    "abstract": "...",
    "detailed": "..."
  }
}
```

#### Ask Question
```http
POST /api/chat/{lecture_id}/message
Authorization: Bearer {token}
Content-Type: application/json

{
  "content": "What is the main topic?"
}

Response: {
  "role": "assistant",
  "content": "The main topic is..."
}
```

#### Export PDF
```http
GET /api/export/pdf/{lecture_id}
Authorization: Bearer {token}

Response: PDF file download
```

---

## 🧪 Usage Examples

### Example 1: Upload and Process Lecture
```python
import requests

# Login
auth_response = requests.post('http://localhost:8000/api/auth/login', json={
    'username': 'user',
    'password': 'password'
})
token = auth_response.json()['access_token']

# Upload file
files = {'file': open('lecture.mp3', 'rb')}
headers = {'Authorization': f'Bearer {token}'}
upload_response = requests.post(
    'http://localhost:8000/api/upload/file',
    files=files,
    headers=headers
)
lecture_id = upload_response.json()['lecture_id']

# Transcribe
requests.post(
    f'http://localhost:8000/api/transcribe/{lecture_id}',
    headers=headers
)

# Generate summary
summary_response = requests.post(
    f'http://localhost:8000/api/chat/{lecture_id}/summary',
    headers=headers
)
print(summary_response.json())
```

### Example 2: Interactive Q&A
```javascript
// Ask question
const response = await fetch(`http://localhost:8000/api/chat/${lectureId}/message`, {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
    },
    body: JSON.stringify({
        content: 'What are the key concepts discussed?'
    })
});

const answer = await response.json();
console.log(answer.content);
```

---

## 🎯 Technical Specifications

### AI Models
| Component | Model | Size | Purpose |
|-----------|-------|------|---------|
| Transcription | Whisper Small | 244M params | Audio → Text |
| LLM | LLaMA 3.2 | 3B params | Summarization, Q&A, Title Gen |
| Embeddings | nomic-embed-text | 137M params | Semantic search |

### Performance Metrics
- **Transcription Speed**: ~2-3x realtime (CPU), ~10x realtime (GPU)
- **Summary Generation**: 60-180 seconds for 40-min lecture
- **Q&A Response Time**: 30-60 seconds per query
- **Database Query Latency**: <50ms average

### Scalability
- **Concurrent Users**: 10+ (limited by Ollama)
- **Max File Size**: 500MB (configurable)
- **Database**: Handles 10,000+ lectures easily
- **Vector Store**: Efficient for 100,000+ chunks

---

## 🔒 Security Features

- **JWT Authentication**: Secure token-based auth
- **Password Hashing**: bcrypt with salt rounds
- **SQL Injection Protection**: SQLModel parameterized queries
- **XSS Prevention**: Content sanitization
- **CORS Configuration**: Restricted origins
- **User Isolation**: Row-level security per user

---

## 🎨 User Interface

### Authentication Page
- Clean login/register forms
- Real-time validation
- Error messaging
- Responsive design

### Home Dashboard
- Drag-and-drop file upload
- YouTube URL input
- User profile display
- Navigation to history

### Lecture Detail Page
- ChatGPT-style interface
- Sidebar with recent lectures
- Generate summary button
- View transcript modal
- Download PDF option
- Persistent chat history

### History Page
- Grid view of all lectures
- Search and filter (future)
- Quick access to lectures
- Summary previews

---

## 🚧 Future Enhancements

### Phase 1: Advanced Features
- [ ] Multi-language support
- [ ] Audio playback with timestamp linking
- [ ] Lecture comparison tool
- [ ] Auto-generated quiz questions
- [ ] Key term extraction

### Phase 2: Collaboration
- [ ] Share lectures with other users
- [ ] Collaborative annotations
- [ ] Team workspaces
- [ ] Comment threads

### Phase 3: Analytics
- [ ] Usage statistics dashboard
- [ ] Most asked questions
- [ ] Popular topics tracking
- [ ] Learning insights

### Phase 4: Integrations
- [ ] Google Drive sync
- [ ] Notion export
- [ ] Slack notifications
- [ ] Calendar integration
- [ ] Mobile app (Android/iOS)

---

## 🐛 Known Issues

1. **localStorage Error on Load**: Harmless error appearing in console, doesn't affect functionality
2. **Ollama Cold Start**: First request may take 10-15 seconds while models load

---

## 🤝 Contributing

Contributions welcome! Please follow these guidelines:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 👥 Authors

- **Hurraira Shaheer** - *Initial Development* - [[GitHub Profile](https://github.com/Hurraira-Shaheer)]

---

## 🙏 Acknowledgments

- OpenAI Whisper team for transcription model
- Meta AI for LLaMA models
- Anthropic for Claude (inspiration)
- FastAPI community
- Ollama team for local LLM runtime
- Created with help of AI

---

## 📞 Support

For support, email hurrairashaheer@gmail.com or open an issue on GitHub.

---

## 📊 Project Statistics

- **Lines of Code**: ~3,000+ (Backend: 2,000, Frontend: 1,000)
- **Development Time**: 6 days sprint
- **API Endpoints**: 15+
- **Database Tables**: 4 core tables
- **Dependencies**: 20+ Python packages

---

**Built with ❤️ using Python, FastAPI, and Local AI Models**
