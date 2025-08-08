# PowerShell script to create and push GitHub repository
Set-Location -Path "C:\Users\Brandon\AAI\Repo-Seed"

# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: AAI Repo-Seed Template System"

# Create GitHub repository using gh CLI
gh repo create AI-Armstrong/Repo-Seed --public --description "AAI Repository Seed Template - Intelligent project initialization system with multi-agent architecture" --source=. --remote=origin --push

Write-Host "Repository created and pushed successfully!"
Write-Host "Repository URL: https://github.com/AI-Armstrong/Repo-Seed"