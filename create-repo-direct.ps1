# Direct GitHub Repository Creation - Simple Approach
# Run this in PowerShell from the Repo-Seed directory

Write-Host "🚀 Creating GitHub repository directly..." -ForegroundColor Cyan

# Change to the Repo-Seed directory
Set-Location "C:\Users\Brandon\AAI\Repo-Seed"

Write-Host "📍 Current directory: $(Get-Location)" -ForegroundColor Gray

# Create repository using gh CLI
Write-Host "🔨 Creating repository..." -ForegroundColor Yellow
& gh repo create AI-Armstrong/Repo-Seed --public --description "Universal project foundation with AAI's essential building blocks - B-MAD methodology, context engineering, and systematic excellence patterns for any project type."

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Repository created successfully!" -ForegroundColor Green
} else {
    Write-Host "⚠️ Repository creation returned code $LASTEXITCODE - may already exist" -ForegroundColor Yellow
}

# Initialize git repository
Write-Host "📁 Initializing git repository..." -ForegroundColor Yellow
& git init

# Add all files
Write-Host "📋 Adding files..." -ForegroundColor Yellow
& git add .

# Create commit
Write-Host "💾 Creating commit..." -ForegroundColor Yellow
$commitMessage = @"
Initial commit: Universal Project Foundation with B-MAD methodology

🌱 Features included:
- Comprehensive README with quick start guide
- Universal project foundation (CLAUDE.md)  
- Project setup template with B-MAD framework
- Quality frameworks and standards
- Context engineering patterns
- Evidence-based decision templates

🚀 Ready for any project type: web apps, mobile development, data pipelines, enterprise systems, and more.

🤖 Generated with systematic excellence patterns from AAI system.
"@

& git commit -m $commitMessage

# Add remote origin
Write-Host "🔗 Adding remote origin..." -ForegroundColor Yellow
& git remote add origin https://github.com/AI-Armstrong/Repo-Seed.git

# Set main branch
Write-Host "🌿 Setting main branch..." -ForegroundColor Yellow
& git branch -M main

# Push to GitHub
Write-Host "📤 Pushing to GitHub..." -ForegroundColor Yellow
& git push -u origin main

if ($LASTEXITCODE -eq 0) {
    Write-Host "🎉 Repository created and files uploaded successfully!" -ForegroundColor Green
    Write-Host "🔗 Repository URL: https://github.com/AI-Armstrong/Repo-Seed" -ForegroundColor Cyan
} else {
    Write-Host "❌ Error occurred during push. Exit code: $LASTEXITCODE" -ForegroundColor Red
}

Write-Host "`n📊 Repository should now contain:" -ForegroundColor Yellow
Get-ChildItem -File -Recurse | Where-Object { $_.Name -notlike "*.ps1" -and $_.Name -notlike "*.bat" } | ForEach-Object {
    $relativePath = $_.FullName.Substring((Get-Location).Path.Length + 1)
    Write-Host "  • $relativePath" -ForegroundColor Gray
}

Write-Host "`n🌟 Repo-Seed is now ready for universal project foundation!" -ForegroundColor Green