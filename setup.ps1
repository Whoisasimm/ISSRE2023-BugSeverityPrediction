# Bug Severity Prediction - Quick Setup Script (Windows)
# PowerShell script for Windows users

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Bug Severity Prediction - Quick Setup" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
try {
    $pythonVersion = (python --version 2>&1) -replace "Python ", ""
    Write-Host "Found Python $pythonVersion" -ForegroundColor Green
    
    $requiredVersion = [Version]"3.8"
    $currentVersion = [Version]$pythonVersion
    
    if ($currentVersion -lt $requiredVersion) {
        Write-Host "ERROR: Python 3.8 or higher is required" -ForegroundColor Red
        exit 1
    }
    Write-Host "✓ Python version check passed" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python not found. Please install Python 3.8 or higher" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Create virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists. Skipping..." -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}
Write-Host ""

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& "venv\Scripts\Activate.ps1"
Write-Host "✓ Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Upgrade pip
Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "✓ pip upgraded" -ForegroundColor Green
Write-Host ""

# Install requirements
Write-Host "Installing dependencies..." -ForegroundColor Yellow
Write-Host "This may take a few minutes..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet
Write-Host "✓ Dependencies installed" -ForegroundColor Green
Write-Host ""

# Set PYTHONPATH
Write-Host "Setting PYTHONPATH..." -ForegroundColor Yellow
$currentPath = (Get-Location).Path
$env:PYTHONPATH = "$env:PYTHONPATH;$currentPath\experiments"
Write-Host "✓ PYTHONPATH configured for this session" -ForegroundColor Green
Write-Host "Note: Add this to your profile for permanent configuration:" -ForegroundColor Cyan
Write-Host "`$env:PYTHONPATH=`"`$env:PYTHONPATH;$currentPath\experiments`"" -ForegroundColor Cyan
Write-Host ""

# Check GPU availability
Write-Host "Checking GPU availability..." -ForegroundColor Yellow
python -c "import torch; print('GPU Available:', torch.cuda.is_available()); print('GPU Count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"
Write-Host ""

# Create necessary directories
Write-Host "Creating necessary directories..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path "experiments\models\code_metrics\log" | Out-Null
New-Item -ItemType Directory -Force -Path "experiments\models\code_representation\codebert\log" | Out-Null
Write-Host "✓ Directories created" -ForegroundColor Green
Write-Host ""

Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To activate the environment in the future, run:" -ForegroundColor Yellow
Write-Host "  venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host ""
Write-Host "To verify the installation, try:" -ForegroundColor Yellow
Write-Host "  cd experiments\models\code_metrics" -ForegroundColor White
Write-Host "  bash train_test.sh" -ForegroundColor White
Write-Host "  (Note: You'll need Git Bash or WSL for bash scripts)" -ForegroundColor Gray
Write-Host ""
Write-Host "For GPU setup, refer to the README.md" -ForegroundColor Yellow
Write-Host ""
Write-Host "Happy coding! 🚀" -ForegroundColor Cyan
