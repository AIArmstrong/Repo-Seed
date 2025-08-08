# PowerShell script to create Repo Seed GitHub repository
# Run this script manually to create the repository

Write-Host "🌱 Creating Repo Seed GitHub Repository..." -ForegroundColor Green

# Set repository details
$repoName = "Repo-Seed"
$repoDescription = "Universal project foundation with AAI's essential building blocks - B-MAD methodology, context engineering, and systematic excellence patterns for any project type."
$repoOwner = "AI-Armstrong"  # GitHub username/organization

# Check if gh CLI is available
if (!(Get-Command gh -ErrorAction SilentlyContinue)) {
    Write-Host "❌ GitHub CLI (gh) not found. Please install it first:" -ForegroundColor Red
    Write-Host "   winget install GitHub.cli" -ForegroundColor Yellow
    exit 1
}

# Check if user is logged in to GitHub CLI
$authStatus = gh auth status 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Not logged in to GitHub CLI. Please run:" -ForegroundColor Red
    Write-Host "   gh auth login" -ForegroundColor Yellow
    exit 1
}

# Navigate to the repository directory
$repoPath = "C:\Users\Brandon\AAI\Repo-Seed"
Set-Location $repoPath

# Initialize git repository if not already initialized
if (!(Test-Path ".git")) {
    Write-Host "📁 Initializing git repository..." -ForegroundColor Cyan
    git init
    
    # Create .gitignore
    @"
# Dependencies
node_modules/
venv/
env/
*.egg-info/

# Build artifacts
dist/
build/
*.pyc
__pycache__/

# IDE files
.vscode/
.idea/
*.swp
*.swo

# OS files
.DS_Store
Thumbs.db

# Logs
*.log
logs/

# Environment variables
.env
.env.local

# Temporary files
*.tmp
*.temp
"@ | Out-File -FilePath ".gitignore" -Encoding utf8
    
    Write-Host "✅ Git repository initialized" -ForegroundColor Green
}

# Add all files to git
Write-Host "📦 Adding files to git..." -ForegroundColor Cyan
git add .

# Commit files
Write-Host "💾 Committing files..." -ForegroundColor Cyan
git commit -m "🌱 Initial commit: Universal Project Foundation

- B-MAD methodology framework with quality gates
- Universal command system (build, measure, analyze, deploy)  
- Context engineering patterns and templates
- Agent coordination system for systematic excellence
- Comprehensive configuration templates
- Evidence-based decision framework
- Ready-to-use foundation for any project type

🚀 Generated with systematic excellence from AAI foundations"

# Create GitHub repository
Write-Host "🚀 Creating GitHub repository..." -ForegroundColor Cyan
try {
    gh repo create $repoName --description $repoDescription --public --source . --remote origin --push
    
    Write-Host "✅ Repository created successfully!" -ForegroundColor Green
    Write-Host "🔗 Repository URL: https://github.com/$repoOwner/$repoName" -ForegroundColor Cyan
    
    # Open repository in browser
    $openBrowser = Read-Host "Would you like to open the repository in your browser? (y/n)"
    if ($openBrowser -eq 'y' -or $openBrowser -eq 'Y') {
        gh repo view --web
    }
    
} catch {
    Write-Host "❌ Failed to create repository: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "📝 Please check:" -ForegroundColor Yellow
    Write-Host "   - GitHub CLI authentication (gh auth status)" -ForegroundColor Yellow
    Write-Host "   - Repository name availability" -ForegroundColor Yellow
    Write-Host "   - Network connectivity" -ForegroundColor Yellow
    exit 1
}

# Display repository statistics
Write-Host "`n📊 Repository Statistics:" -ForegroundColor Magenta
$fileCount = (Get-ChildItem -Recurse -File | Where-Object { $_.Name -notlike ".git*" }).Count
$totalLines = 0
Get-ChildItem -Recurse -File -Include "*.md", "*.py", "*.json", "*.yaml" | ForEach-Object {
    $totalLines += (Get-Content $_.FullName | Measure-Object -Line).Lines
}

Write-Host "   📁 Total Files: $fileCount" -ForegroundColor White
Write-Host "   📄 Total Lines: $totalLines" -ForegroundColor White
Write-Host "   🎯 Core Methodologies: B-MAD, Context Engineering, Quality Gates" -ForegroundColor White
Write-Host "   🌐 Project Types Supported: Web, Mobile, Data, Enterprise, API" -ForegroundColor White

Write-Host "`n🎉 Repo Seed repository created successfully!" -ForegroundColor Green
Write-Host "🌱 Ready to seed new projects with systematic excellence!" -ForegroundColor Green