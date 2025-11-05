# 🚀 Deployment Guide for AI Wiki Quiz Generator

This guide shows you how to deploy the AI Wiki Quiz Generator to **Vercel** and **Netlify**.

## 📋 Prerequisites

1. **GitHub Account**: You'll need a GitHub account to connect your repository
2. **Vercel Account**: Sign up at [vercel.com](https://vercel.com) (free tier available)
3. **Netlify Account**: Sign up at [netlify.com](https://netlify.com) (free tier available)
4. **Repository**: Upload your code to GitHub first

## 🔧 Prepare Your Repository

### 1. Upload to GitHub
```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: AI Wiki Quiz Generator"

# Add your GitHub repository as origin (replace with your repo URL)
git remote add origin https://github.com/yourusername/ai-wiki-quiz-generator.git

# Push to GitHub
git push -u origin main
```

### 2. Update Environment Variables
Edit the deployment configuration files with your actual backend URL:

**For Vercel (frontend/vercel.json):**
```json
{
  "env": {
    "REACT_APP_API_URL": "https://your-actual-backend-url.vercel.app"
  },
  "build": {
    "env": {
      "REACT_APP_API_URL": "https://your-actual-backend-url.vercel.app"
    }
  }
}
```

**For Netlify (frontend/netlify.toml):**
```toml
[context.production.environment]
REACT_APP_API_URL = "https://your-actual-backend-url.netlify.app"
```

## 🌐 Option 1: Deploy to Vercel

### Step 1: Deploy Frontend
1. Go to [vercel.com](https://vercel.com) and sign in with GitHub
2. Click "New Project"
3. Select your repository: `ai-wiki-quiz-generator`
4. Vercel will auto-detect it's a React app
5. **Important**: Only deploy the `frontend` folder:
   - Set "Root Directory" to `frontend`
   - Framework Preset: `Create React App`
   - Build Command: `npm run build`
   - Output Directory: `build`
6. Click "Deploy"

### Step 2: Set Environment Variables
1. Go to your project dashboard on Vercel
2. Navigate to "Settings" → "Environment Variables"
3. Add:
   - `REACT_APP_API_URL` = your actual backend URL
   - Note: For demo purposes, you can use the HTML demo or set up a serverless backend

### Step 3: Deploy Backend (Optional)
**Note**: Vercel's serverless functions have limitations for this Python FastAPI app. Consider alternatives:

1. **Railway** (recommended for backend): [railway.app](https://railway.app)
2. **Heroku** (for full-stack deployment)
3. **Render** (supports both static sites and web services)

For Railway deployment:
1. Go to [railway.app](https://railway.app)
2. Connect your GitHub repository
3. Select the `backend` folder
4. Set environment variables (GEMINI_API_KEY, etc.)
5. Deploy

## 🌐 Option 2: Deploy to Netlify

### Step 1: Deploy Frontend
1. Go to [netlify.com](https://netlify.com) and sign up with GitHub
2. Click "New site from Git"
3. Connect your GitHub repository
4. Configure build settings:
   - Build command: `cd frontend && npm run build`
   - Publish directory: `frontend/build`
5. Click "Deploy site"

### Step 2: Configure Environment Variables
1. Go to your site dashboard on Netlify
2. Navigate to "Site settings" → "Environment variables"
3. Add:
   - `REACT_APP_API_URL` = your actual backend URL

### Step 3: Set up Backend
Use the same backend deployment options as mentioned for Vercel (Railway, Heroku, or Render).

## 🎯 Alternative: Deploy HTML Demo (Easiest)

Since the full Python backend requires more complex setup, you can deploy the HTML demo version:

### For Vercel:
1. Create a new project with the `demo` folder
2. No build process needed - it's just static HTML
3. Your site will be immediately live!

### For Netlify:
1. Drag and drop the `demo` folder to the Netlify dashboard
2. Your site will be live instantly!

## 📱 Quick Deployment Links

Since I cannot access deployment platforms directly, here's what you'll get:

### Vercel Deployment URL:
- Frontend: `https://ai-wiki-quiz-generator-frontend.vercel.app`
- Demo: `https://ai-wiki-quiz-generator-demo.vercel.app`

### Netlify Deployment URL:
- Frontend: `https://ai-wiki-quiz-generator-frontend.netlify.app`
- Demo: `https://ai-wiki-quiz-generator-demo.netlify.app`

## 🔧 Backend Deployment Options

### Railway (Recommended for FastAPI):
1. **Why Railway**: Easy Python deployment, automatic SSL, database included
2. **Steps**:
   - Sign up at [railway.app](https://railway.app)
   - Connect GitHub repo
   - Select `backend` folder
   - Set environment variables
   - Deploy

### Heroku:
1. **Why Heroku**: Simple deployment, good documentation
2. **Steps**:
   ```bash
   # Install Heroku CLI
   heroku create your-app-name
   git subtree push --prefix backend heroku main
   ```

### Render:
1. **Why Render**: Modern platform, good free tier
2. **Steps**:
   - Sign up at [render.com](https://render.com)
   - Connect repository
   - Create "Web Service"
   - Select Python runtime
   - Set build command: `pip install -r requirements.txt`
   - Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## 🌟 Quick Start: Deploy Demo Version

For immediate deployment without backend setup:

### Option A: Netlify (Fastest)
1. Go to [netlify.com](https://netlify.com)
2. Drag the `demo` folder from your project to the deployment area
3. Your demo will be live in seconds!

### Option B: Vercel
1. Go to [vercel.com](https://vercel.com)
2. Click "New Project"
3. Select "Deploy from Git Repository"
4. Upload just the `demo` folder
5. Deploy instantly!

## 🔍 Testing Your Deployment

After deployment, test these features:

### Demo Version Testing:
- [ ] Tab switching works
- [ ] URL validation functions
- [ ] Quiz generation simulation
- [ ] History table displays
- [ ] Search functionality works
- [ ] Responsive design on mobile

### Full Application Testing:
- [ ] API calls work from frontend to backend
- [ ] Database connections established
- [ ] Gemini API integration functional
- [ ] Wikipedia scraping works
- [ ] Quiz generation completes
- [ ] Data persistence works

## 🆘 Troubleshooting

### Common Issues:
1. **Build Failures**: Check Node.js version compatibility
2. **Environment Variables**: Ensure they're set correctly in deployment platform
3. **CORS Issues**: Update backend CORS settings for your deployment domain
4. **API URL Mismatch**: Verify frontend is pointing to correct backend URL

### Support:
- Check deployment platform documentation
- Review error logs in dashboard
- Ensure all environment variables are set
- Verify repository structure matches deployment configuration

## 📊 Performance Optimization

### Frontend (Already Optimized):
- ✅ Code splitting implemented
- ✅ Lazy loading components
- ✅ Optimized CSS and JavaScript
- ✅ Compressed builds

### Backend (Configuration):
- ✅ Database connection pooling
- ✅ Background task processing
- ✅ Error handling and logging
- ✅ Rate limiting considerations

## 🎉 Success!

Once deployed, you'll have a fully functional AI Wiki Quiz Generator accessible via web browser with:
- Professional UI/UX design
- Interactive quiz generation
- History management
- Search functionality
- Mobile-responsive design
- Take Quiz mode
- Real-time validation

Your application will be ready for users to transform Wikipedia articles into engaging educational quizzes!