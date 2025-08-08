@echo off
cd /d C:\Users\Brandon\AAI\Repo-Seed

echo Initializing git repository...
git init

echo Adding all files...
git add .

echo Creating initial commit...
git commit -m "Initial commit: AAI Repo-Seed Template System"

echo Creating GitHub repository...
gh repo create AI-Armstrong/Repo-Seed --public --description "AAI Repository Seed Template - Intelligent project initialization system with multi-agent architecture" --source=. --remote=origin --push

echo.
echo Repository created successfully!
echo Repository URL: https://github.com/AI-Armstrong/Repo-Seed
pause