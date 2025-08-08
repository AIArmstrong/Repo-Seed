@echo off
setlocal enabledelayedexpansion

echo.
echo 🚀 Starting automated GitHub repository creation...
echo.

REM Check if GitHub CLI is installed
gh --version >nul 2>&1
if errorlevel 1 (
    echo ❌ GitHub CLI not found. Please install: https://cli.github.com/
    pause
    exit /b 1
)
echo ✅ GitHub CLI detected

REM Check authentication
gh auth status >nul 2>&1
if errorlevel 1 (
    echo ❌ Please authenticate with GitHub: gh auth login
    pause
    exit /b 1
)
echo ✅ GitHub authentication verified

REM Set variables
set REPO_NAME=Repo-Seed
set ORG_NAME=AI-Armstrong
set DESCRIPTION=Universal project foundation with AAI's essential building blocks - B-MAD methodology, context engineering, and systematic excellence patterns for any project type.
set SOURCE_PATH=C:\Users\Brandon\AAI\Repo-Seed
set TEMP_CLONE_PATH=%TEMP%\%REPO_NAME%-clone

echo.
echo 🔨 Creating repository: %ORG_NAME%/%REPO_NAME%...
gh repo create "%ORG_NAME%/%REPO_NAME%" --public --description "%DESCRIPTION%"
if errorlevel 1 (
    echo ⚠️ Repository may already exist or creation failed. Continuing with upload...
) else (
    echo ✅ Repository created successfully!
)

echo.
echo 📁 Preparing temporary clone directory...
if exist "%TEMP_CLONE_PATH%" (
    rmdir /s /q "%TEMP_CLONE_PATH%"
)

echo 📥 Cloning repository...
git clone "https://github.com/%ORG_NAME%/%REPO_NAME%.git" "%TEMP_CLONE_PATH%"
if errorlevel 1 (
    echo ❌ Failed to clone repository
    pause
    exit /b 1
)
echo ✅ Repository cloned successfully!

echo.
echo 📋 Copying files...
cd /d "%TEMP_CLONE_PATH%"

REM Copy all files except .git and the scripts themselves
robocopy "%SOURCE_PATH%" "%TEMP_CLONE_PATH%" *.* /E /XD .git /XF create-github-repo-automated.ps1 create-github-repo-automated.bat /NFL /NDL /NJS /NC /NS /NP

echo ✅ Files copied successfully!

echo.
echo 📤 Adding and committing files...
git add .
git commit -m "Initial commit: Universal Project Foundation with B-MAD methodology, context engineering, and systematic excellence patterns

🌱 Features included:
- Comprehensive README with quick start guide  
- Universal project foundation (CLAUDE.md)
- Project setup template with B-MAD framework
- Quality frameworks and standards
- Context engineering patterns
- Evidence-based decision templates

🚀 Ready for any project type: web apps, mobile development, data pipelines, enterprise systems, and more.

🤖 Generated with systematic excellence patterns from AAI system."

if errorlevel 1 (
    echo ❌ Failed to commit files
    pause
    exit /b 1
)

echo 📤 Pushing to GitHub...
git push origin main
if errorlevel 1 (
    echo ❌ Failed to push to GitHub
    pause
    exit /b 1
)

echo ✅ Files committed and pushed successfully!

echo.
echo 🎉 Repository creation completed successfully!
echo 🔗 Repository URL: https://github.com/%ORG_NAME%/%REPO_NAME%
echo.
echo 🌟 Repo-Seed is now live and ready for universal project foundation!

REM Clean up
cd /d "%SOURCE_PATH%"
rmdir /s /q "%TEMP_CLONE_PATH%"

echo.
pause