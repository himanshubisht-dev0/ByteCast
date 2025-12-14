# BiteCast - Setup Guide

## Project Overview
BiteCast is an AI-powered Chrome Extension that provides real-time summaries of YouTube videos using OpenAI and DeepSeek AI models.

## Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn
- Chrome browser (for extension)

## Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create .env file**
   Create a `.env` file in the `backend` directory with the following:
   ```
   Open_AI_API=your_openai_api_key_here
   DEEPSEEK_API=your_deepseek_api_key_here
   SECRET_KEY=your-secret-key-for-development-change-in-production
   DATABASE_URL=sqlite:///./app.db
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

6. **Run the backend server**
   ```bash
   python run.py
   ```
   The API will be available at `http://localhost:8000`

## Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Create .env file (optional)**
   Create a `.env` file in the `frontend` directory:
   ```
   VITE_API_BASE_URL=http://127.0.0.1:8000/api
   ```

4. **Build the extension**
   ```bash
   npm run build
   ```

5. **Load extension in Chrome**
   - Open Chrome and go to `chrome://extensions/`
   - Enable "Developer mode"
   - Click "Load unpacked"
   - Select the `frontend/dist` directory

## Development Mode

### Backend
```bash
cd backend
python run.py
```

### Frontend
```bash
cd frontend
npm run dev
```

## Features

- **YouTube Video Summarization**: Extract and summarize YouTube video transcripts
- **Multi-AI Model Support**: Choose between OpenAI GPT-3.5 and DeepSeek
- **Text-to-Speech**: Convert summaries to audio
- **Summary History**: View previously generated summaries
- **User Authentication**: JWT-based authentication (optional)
- **Chrome Extension**: Seamless browser integration

## API Endpoints

- `GET /` - API welcome message
- `GET /health` - Health check
- `POST /api/summary/` - Generate summary
- `GET /api/summary/{video_id}` - Get summary by video ID
- `POST /api/auth/token` - Login
- `GET /api/auth/users/me` - Get current user
- `POST /api/tts/` - Text-to-speech conversion

## Demo Credentials

- Username: `testuser`
- Password: `secret`

## Troubleshooting

1. **Backend not starting**: Check if port 8000 is available
2. **Extension not loading**: Ensure you're loading the `dist` folder, not `src`
3. **API errors**: Verify your API keys are set correctly in the `.env` file
4. **Transcript errors**: Some videos may not have captions enabled

## Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── routes/      # API routes
│   │   ├── services/    # Business logic
│   │   ├── models/      # Database models
│   │   └── db/          # Database utilities
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── pages/       # Page components
│   │   ├── services/    # API services
│   │   └── contexts/    # React contexts
│   └── package.json
└── README.md

```

