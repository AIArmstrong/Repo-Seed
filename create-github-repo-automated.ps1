# GitHub Repository Creation and Upload Script
# This script creates the Repo-Seed repository and uploads all files

param(
    [string]$RepoName = "Repo-Seed",
    [string]$OrgName = "AI-Armstrong",
    [string]$Description = "Universal project foundation with AAI's essential building blocks - B-MAD methodology, context engineering, and systematic excellence patterns for any project type.",
    [string]$SourcePath = "C:\Users\Brandon\AAI\Repo-Seed"
)

Write-Host "🚀 Starting automated GitHub repository creation..." -ForegroundColor Cyan

# Check if GitHub CLI is installed
try {
    $ghVersion = gh --version
    Write-Host "✅ GitHub CLI detected: $($ghVersion[0])" -ForegroundColor Green
} catch {
    Write-Host "❌ GitHub CLI not found. Please install: https://cli.github.com/" -ForegroundColor Red
    exit 1
}

# Check if user is authenticated
try {
    $ghUser = gh auth status
    Write-Host "✅ GitHub authentication verified" -ForegroundColor Green
} catch {
    Write-Host "❌ Please authenticate with GitHub: gh auth login" -ForegroundColor Red
    exit 1
}

# Create the repository
Write-Host "🔨 Creating repository: $OrgName/$RepoName..." -ForegroundColor Yellow
try {
    gh repo create "$OrgName/$RepoName" --public --description "$Description"
    Write-Host "✅ Repository created successfully!" -ForegroundColor Green
} catch {
    Write-Host "⚠️ Repository may already exist or creation failed. Continuing with upload..." -ForegroundColor Yellow
}

# Clone or navigate to repository
$TempClonePath = "$env:TEMP\$RepoName-clone"
if (Test-Path $TempClonePath) {
    Remove-Item -Recurse -Force $TempClonePath
}

Write-Host "📁 Cloning repository to temporary location..." -ForegroundColor Yellow
try {
    git clone "https://github.com/$OrgName/$RepoName.git" $TempClonePath
    Set-Location $TempClonePath
    Write-Host "✅ Repository cloned successfully!" -ForegroundColor Green
} catch {
    Write-Host "❌ Failed to clone repository" -ForegroundColor Red
    exit 1
}

# Copy all files from source to repository
Write-Host "📋 Copying files from source directory..." -ForegroundColor Yellow
try {
    # Get all files recursively, excluding .git directory
    $sourceFiles = Get-ChildItem -Path $SourcePath -Recurse -File | Where-Object { $_.FullName -notlike "*\.git\*" }
    
    foreach ($file in $sourceFiles) {
        $relativePath = $file.FullName.Substring($SourcePath.Length + 1)
        $destinationPath = Join-Path $TempClonePath $relativePath
        $destinationDir = Split-Path $destinationPath -Parent
        
        # Create directory if it doesn't exist
        if (!(Test-Path $destinationDir)) {
            New-Item -ItemType Directory -Path $destinationDir -Force | Out-Null
        }
        
        # Copy file
        Copy-Item -Path $file.FullName -Destination $destinationPath -Force
        Write-Host "  ✓ Copied: $relativePath" -ForegroundColor Gray
    }
    Write-Host "✅ All files copied successfully!" -ForegroundColor Green
} catch {
    Write-Host "❌ Failed to copy files: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Git add, commit, and push
Write-Host "📤 Adding and committing files..." -ForegroundColor Yellow
try {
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
    
    git push origin main
    Write-Host "✅ Files committed and pushed successfully!" -ForegroundColor Green
} catch {
    Write-Host "❌ Failed to commit and push: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

# Clean up
Set-Location $SourcePath
Remove-Item -Recurse -Force $TempClonePath

Write-Host "🎉 Repository creation completed successfully!" -ForegroundColor Green
Write-Host "🔗 Repository URL: https://github.com/$OrgName/$RepoName" -ForegroundColor Cyan
Write-Host "📊 Files uploaded:" -ForegroundColor Yellow

# List uploaded files
$uploadedFiles = Get-ChildItem -Path $SourcePath -Recurse -File | Where-Object { $_.Name -ne "create-github-repo-automated.ps1" }
foreach ($file in $uploadedFiles) {
    $relativePath = $file.FullName.Substring($SourcePath.Length + 1)
    Write-Host "  • $relativePath" -ForegroundColor Gray
}

Write-Host "`n🌟 Repo-Seed is now live and ready for universal project foundation!" -ForegroundColor Green