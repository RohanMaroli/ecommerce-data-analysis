# PowerShell script to push code to GitHub
# Make sure you've created a GitHub repository first!

param(
    [Parameter(Mandatory=$true)]
    [string]$RepositoryUrl
)

Write-Host "Setting up GitHub remote and pushing code..." -ForegroundColor Green

# Add remote origin
git remote add origin $RepositoryUrl

# Rename branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main

Write-Host "`nCode pushed successfully to GitHub!" -ForegroundColor Green
Write-Host "Repository URL: $RepositoryUrl" -ForegroundColor Cyan

