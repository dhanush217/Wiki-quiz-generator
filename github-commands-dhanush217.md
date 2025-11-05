# 🚀 Exact Commands for Your GitHub Repository

## Step 1: Create GitHub Repository
1. Go to [github.com](https://github.com) and sign in with your username: **dhanush217**
2. Click the green "New" button (or "+" icon → "New repository")
3. Fill in:
   - **Repository name**: `ai-wiki-quiz-generator`
   - **Description**: `AI-powered Wikipedia quiz generator with FastAPI and React`
   - **Public** (recommended for easy deployment)
   - **Don't** check "Add a README file" (we have one already)
4. Click "Create repository"

## Step 2: Push Your Code (Run These Exact Commands)

```bash
# Navigate to your project directory
cd c:/New Project

# Initialize git repository
git init

# Add all files to git
git add .

# Create your first commit
git commit -m "Initial commit: AI Wiki Quiz Generator

✨ Features:
- FastAPI backend with Wikipedia scraping
- React frontend with dual-tab interface  
- AI-powered quiz generation using Gemini API
- Interactive quiz mode with real-time scoring
- History management and search functionality
- Responsive design with modern UI
- Ready for Vercel/Netlify deployment

🛠️ Technologies:
- Python 3.8+ with FastAPI framework
- React 18 with modern hooks and components
- BeautifulSoup for web scraping
- LangChain for LLM integration
- PostgreSQL/SQLite databases
- Responsive CSS with modern design

🎯 Bonus Features:
- Take Quiz mode with scoring
- URL validation with preview
- Search and filtering
- Modal system for detailed views"

# Add your GitHub repository (with your username)
git remote add origin https://github.com/dhanush217/ai-wiki-quiz-generator.git

# Create and switch to main branch
git branch -M main

# Push to GitHub
git push -u origin main
```

## Step 3: After Successful Push
1. Go to: `https://github.com/dhanush217/ai-wiki-quiz-generator`
2. You should see all your files uploaded
3. The README.md will display automatically

## Step 4: Immediate Deployment Options

### Deploy Demo Version to Vercel:
1. Go to [vercel.com](https://vercel.com)
2. Sign in with GitHub
3. "New Project" → Import your repository
4. Select the `demo` folder
5. Deploy instantly!

### Deploy Demo Version to Netlify:
1. Go to [netlify.com](https://netlify.com)
2. Drag the `demo` folder to the deployment area
3. Your demo will be live instantly!

### Deploy Full React App:
1. After pushing to GitHub, both Vercel and Netlify can detect your React app
2. Follow the deployment instructions in [DEPLOYMENT.md](DEPLOYMENT.md)

## Your Repository URL
After pushing, your code will be available at:
**https://github.com/dhanush217/ai-wiki-quiz-generator**

That's it! Run those commands and you'll have your AI Wiki Quiz Generator on GitHub! 🚀