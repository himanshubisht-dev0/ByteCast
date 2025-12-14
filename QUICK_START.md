# 🚀 Quick Start Guide

Follow these steps to get BiteCast up and running:

## Step 1: Backend Setup

### 1.1 Install Python Dependencies
```bash
cd backend
python -m venv venv
```

### 1.2 Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 1.3 Install Packages
```bash
pip install -r requirements.txt
```

### 1.4 Create Environment File
Create a file named `.env` in the `backend` folder with:
```env
Open_AI_API=sk-your-openai-api-key-here
DEEPSEEK_API=your-deepseek-api-key-here
SECRET_KEY=your-secret-key-change-in-production
DATABASE_URL=sqlite:///./app.db
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

> **Note:** You need at least one API key (OpenAI or DeepSeek) to generate summaries.

### 1.5 Start Backend Server
```bash
python run.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

✅ Backend is now running at `http://localhost:8000`

---

## Step 2: Frontend Setup

### 2.1 Install Node Dependencies
Open a **new terminal** and run:
```bash
cd frontend
npm install
```

### 2.2 Build Chrome Extension
```bash
npm run build
```

This creates the `dist` folder with the extension files.

### 2.3 Load Extension in Chrome

1. Open Chrome browser
2. Go to `chrome://extensions/`
3. Enable **"Developer mode"** (toggle in top-right)
4. Click **"Load unpacked"**
5. Select the `frontend/dist` folder from your project

✅ Extension is now installed!

---

## Step 3: Test It Out

1. **Open a YouTube video** (e.g., https://www.youtube.com/watch?v=dQw4w9WgXcQ)
2. **Click the BiteCast extension icon** in Chrome toolbar
3. **Enter the YouTube URL** or it should auto-detect
4. **Select AI model** (OpenAI or DeepSeek)
5. **Click "Generate Summary"**

---

## 🛠️ Development Mode

### Backend (with auto-reload)
```bash
cd backend
python run.py
```
Already configured with `reload=True`

### Frontend (with hot-reload)
```bash
cd frontend
npm run dev
```

---

## 📋 Quick Checklist

- [ ] Python 3.8+ installed
- [ ] Node.js 16+ installed
- [ ] Backend virtual environment created and activated
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created in `backend/` with API keys
- [ ] Backend server running (`python run.py`)
- [ ] Frontend dependencies installed (`npm install`)
- [ ] Extension built (`npm run build`)
- [ ] Extension loaded in Chrome (`chrome://extensions/`)

---

## 🔧 Troubleshooting

### Backend Issues

**Port 8000 already in use:**
```bash
# Find and kill the process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill
```

**Module not found errors:**
- Make sure virtual environment is activated
- Reinstall: `pip install -r requirements.txt`

**API key errors:**
- Check `.env` file exists in `backend/` folder
- Verify API keys are correct (no extra spaces)

### Frontend Issues

**Extension not loading:**
- Make sure you're loading `frontend/dist` folder, NOT `frontend/src`
- Check browser console for errors (F12)
- Verify backend is running on port 8000

**Build errors:**
- Delete `node_modules` and reinstall: `rm -rf node_modules && npm install`
- Clear npm cache: `npm cache clean --force`

**API connection errors:**
- Verify backend is running: visit `http://localhost:8000/health`
- Check CORS settings if accessing from different origin

---

## 🎯 Next Steps

- Test with different YouTube videos
- Try both AI models (OpenAI and DeepSeek)
- Generate audio summaries (Text-to-Speech)
- View summary history
- Customize settings

---

## 📞 Need Help?

- Check `SETUP.md` for detailed documentation
- Verify all prerequisites are installed
- Check that both backend and frontend are running
- Review error messages in terminal/console

