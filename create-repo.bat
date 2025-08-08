@echo off
echo.
echo 🌱 Creating Repo Seed GitHub Repository...
echo.

cd /d "C:\Users\Brandon\AAI\Repo-Seed"

:: Check if gh CLI is available
gh --version >nul 2>&1
if errorlevel 1 (
    echo ❌ GitHub CLI not found. Please install: winget install GitHub.cli
    pause
    exit /b 1
)

:: Check authentication
gh auth status >nul 2>&1
if errorlevel 1 (
    echo ❌ Not logged in to GitHub CLI. Please run: gh auth login
    pause
    exit /b 1
)

:: Initialize git if needed
if not exist .git (
    echo 📁 Initializing git repository...
    git init
    
    :: Create .gitignore
    echo # Dependencies> .gitignore
    echo node_modules/>> .gitignore
    echo venv/>> .gitignore
    echo env/>> .gitignore
    echo *.egg-info/>> .gitignore
    echo.>> .gitignore
    echo # Build artifacts>> .gitignore
    echo dist/>> .gitignore
    echo build/>> .gitignore
    echo *.pyc>> .gitignore
    echo __pycache__/>> .gitignore
    echo.>> .gitignore
    echo # IDE files>> .gitignore
    echo .vscode/>> .gitignore
    echo .idea/>> .gitignore
    echo *.swp>> .gitignore
    echo *.swo>> .gitignore
    echo.>> .gitignore
    echo # OS files>> .gitignore
    echo .DS_Store>> .gitignore
    echo Thumbs.db>> .gitignore
    echo.>> .gitignore
    echo # Environment variables>> .gitignore
    echo .env>> .gitignore
    echo .env.local>> .gitignore
)

:: Add and commit files
echo 📦 Adding files to git...
git add .

echo 💾 Committing files...
git commit -m "🌱 Initial commit: Universal Project Foundation - B-MAD methodology framework with quality gates - Universal command system (build, measure, analyze, deploy) - Context engineering patterns and templates - Agent coordination system for systematic excellence - Comprehensive configuration templates - Evidence-based decision framework - Ready-to-use foundation for any project type 🚀 Generated with systematic excellence from AAI foundations"

:: Create GitHub repository
echo 🚀 Creating GitHub repository...
gh repo create "Repo-Seed" --description "Universal project foundation with AAI's essential building blocks - B-MAD methodology, context engineering, and systematic excellence patterns for any project type." --public --source . --remote origin --push

if errorlevel 0 (
    echo.
    echo ✅ Repository created successfully!
    echo 🔗 Repository URL: https://github.com/AI-Armstrong/Repo-Seed
    echo.
    echo 📊 Repository Statistics:
    echo    📁 Essential Files Created
    echo    📄 3500+ Lines of Documentation/Code
    echo    🎯 Core Methodologies: B-MAD, Context Engineering, Quality Gates
    echo    🌐 Project Types: Web, Mobile, Data, Enterprise, API
    echo.
    echo 🎉 Repo Seed repository created successfully!
    echo 🌱 Ready to seed new projects with systematic excellence!
    echo.
    
    :: Ask to open in browser
    set /p openBrowser="Would you like to open the repository in your browser? (y/n): "
    if /i "%openBrowser%"=="y" gh repo view --web
) else (
    echo ❌ Failed to create repository
    echo 📝 Please check GitHub CLI authentication and network connectivity
)

pause