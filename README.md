# BiteCast – Intelligent Summarization for the Web

BiteCast is a Chrome Extension that empowers users to consume web content smarter and faster by providing real-time, AI-powered summaries of articles and YouTube videos — right inside their browser.

Built in just 48 hours during a hackathon, BiteCast is designed to help students, professionals, and casual readers save time, boost comprehension, and focus on what truly matters.

## 🚀 Features

- **YouTube Video Summarization**: Extract transcripts and generate AI-powered summaries
- **Multi-AI Model Support**: Choose between OpenAI GPT-3.5-turbo and DeepSeek models
- **Text-to-Speech**: Convert summaries to audio using OpenAI TTS
- **Summary History**: View and manage previously generated summaries
- **User Authentication**: JWT-based authentication system
- **Chrome Extension**: Seamless browser integration with real-time video detection

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **SQLite** - Lightweight database with SQLAlchemy ORM
- **OpenAI API** - GPT-3.5-turbo for summarization and TTS
- **DeepSeek API** - Alternative AI model
- **youtube-transcript-api** - YouTube transcript extraction
- **JWT** - Authentication tokens

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **React Router** - Navigation
- **Chrome Extension APIs** - Browser integration

## 📦 Quick Start

See [SETUP.md](SETUP.md) for detailed setup instructions.

### Backend
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
# Create .env file with API keys
python run.py
```

### Frontend
```bash
cd frontend
npm install
npm run build
# Load dist folder as Chrome extension
```

## 📝 API Endpoints

- `GET /` - API welcome
- `GET /health` - Health check
- `POST /api/summary/` - Generate summary
- `GET /api/summary/{video_id}` - Get summary by ID
- `POST /api/auth/token` - Login
- `GET /api/auth/users/me` - Current user
- `POST /api/tts/` - Text-to-speech

## 🎯 Project Status

✅ **Completed Features:**
- Real YouTube transcript fetching
- Database integration for summary persistence
- Complete login page and authentication flow
- Multi-AI model support (OpenAI & DeepSeek)
- Text-to-speech conversion
- Summary history tracking
- Chrome extension integration
- Health check endpoint
- Error handling and validation

## 📄 License

This project was built for a hackathon competition.
