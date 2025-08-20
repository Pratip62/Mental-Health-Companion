# Mental Healthcare Chatbot Deployment Guide

## 🚀 Quick Deploy Options

### Option 1: Deploy to Render (Recommended - Free & Easy)
**Time: 5 minutes**

#### Steps:
1. **Fork this repository** to your GitHub account
2. **Go to [render.com](https://render.com)** and sign up
3. **Create New Web Service**
   - Connect your GitHub repository
   - Use these settings:
     - **Environment**: Python
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn app:app`
4. **Add Environment Variable**:
   - `GROQ_API_KEY`: Your Groq API key (get from [console.groq.com](https://console.groq.com/keys))
5. **Deploy!** Your app will be live at `https://your-app-name.onrender.com`

### Option 2: Deploy Streamlit Version
**Time: 3 minutes**

#### Steps:
1. **Go to [share.streamlit.io](https://share.streamlit.io)**
2. **Connect your GitHub repository**
3. **Select `groq_chat.py` as the main file**
4. **Add secrets** in Streamlit Cloud:
   ```
   GROQ_API_KEY=your_api_key_here
   ```
5. **Deploy!** Your app will be live at `https://your-app-name.streamlit.app`

### Option 3: Deploy to Railway
**Time: 5 minutes**

#### Steps:
1. **Go to [railway.app](https://railway.app)**
2. **Create new project from GitHub**
3. **Add environment variable**: `GROQ_API_KEY`
4. **Deploy automatically**

## 📋 Pre-deployment Checklist

### Required Files (✅ Already present)
- [x] `app.py` - Flask application
- [x] `requirements.txt` - Dependencies
- [x] `templates/` - HTML templates
- [x] `runtime.txt` - Python version

### Environment Variables Required
```bash
GROQ_API_KEY=your_groq_api_key_here
```

### Optional Environment Variables
```bash
FLASK_ENV=production
PORT=5000
```

## 🔧 Local Testing Before Deploy

### Test Flask App:
```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variable
export GROQ_API_KEY=your_key_here  # Linux/Mac
set GROQ_API_KEY=your_key_here     # Windows

# Run app
python app.py
# Visit http://localhost:5000
```

### Test Streamlit App:
```bash
streamlit run groq_chat.py
```

## 🐳 Docker Deployment (Advanced)

### Build and run locally:
```bash
docker build -t mental-health-chatbot .
docker run -p 5000:5000 -e GROQ_API_KEY=your_key mental-health-chatbot
```

## 📱 Mobile Access
Once deployed, your chatbot will be accessible from:
- Any web browser
- Mobile devices
- Can be added to home screen as PWA

## 🔒 Security Notes
- Never commit API keys to GitHub
- Use environment variables for all secrets
- Enable HTTPS on all deployments
- Consider rate limiting for production use

## 🆘 Troubleshooting

### Common Issues:
1. **"Module not found" errors**: Check requirements.txt
2. **Port already in use**: Change port in environment variables
3. **GROQ_API_KEY not found**: Ensure environment variable is set
4. **Memory issues**: Upgrade to paid plan for more RAM

### Get Help:
- Check deployment logs
- Verify environment variables
- Test locally first
- Check GitHub issues/discussions

## 🎯 Next Steps After Deployment
1. **Custom domain** (optional)
2. **Analytics** (Google Analytics)
3. **User feedback** collection
4. **Performance monitoring**
5. **Regular updates** to dependencies
