# GitHub Publish Instructions

## Git Repository Status
✅ Git repository initialized
✅ All files committed to `main` branch
✅ Ready to push to GitHub

## Option 1: Using GitHub CLI (Recommended - Fastest)

If you have GitHub CLI installed:
```bash
cd C:\Users\akank\.gemini\antigravity\scratch\snake-pyscript
gh repo create snake-pyscript --public --source=. --remote=origin --push
gh browse --settings
```
Then in Settings → Pages:
- Source: Deploy from branch
- Branch: main / (root)
- Click Save

Your game will be live at: `https://YOUR-USERNAME.github.io/snake-pyscript/`

## Option 2: Manual GitHub Creation

### Step 1: Create Repository on GitHub
1. Go to https://github.com/new
2. Repository name: `snake-pyscript` (or any name you prefer)
3. Description: "Python Snake game built with PyScript"
4. Make it **Public**
5. **DO NOT** initialize with README, .gitignore, or license
6. Click "Create repository"

### Step 2: Push Your Code
Copy your GitHub username and run:
```bash
cd C:\Users\akank\.gemini\antigravity\scratch\snake-pyscript

# Replace YOUR-USERNAME with your actual GitHub username
git remote add origin https://github.com/YOUR-USERNAME/snake-pyscript.git
git push -u origin main
```

### Step 3: Enable GitHub Pages
1. Go to repository **Settings** → **Pages**
2. Under "Source", select: **Deploy from a branch**
3. Branch: **main**, Folder: **/ (root)**
4. Click **Save**
5. Wait 1-2 minutes for deployment

Your game will be live at: `https://YOUR-USERNAME.github.io/snake-pyscript/`

## What You Need

Please provide ONE of:
1. **GitHub username** - I can generate the exact commands for you
2. **Run the commands yourself** - Follow Option 2 above

After publishing, share the URL and everyone can play your Python Snake game! 🐍✨
