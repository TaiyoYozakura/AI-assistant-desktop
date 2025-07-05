# JARVIS AI Assistant Launcher
# Double-click this file to start JARVIS

Write-Host "========================================" -ForegroundColor Green
Write-Host "         JARVIS AI ASSISTANT" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python not found! Please install Python first." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if main.py exists
if (Test-Path "main.py") {
    Write-Host "✅ JARVIS files found" -ForegroundColor Green
} else {
    Write-Host "❌ JARVIS files not found! Make sure you're in the correct directory." -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "🚀 Starting JARVIS..." -ForegroundColor Yellow
Write-Host ""

# Start JARVIS
try {
    python main.py
} catch {
    Write-Host "❌ Error starting JARVIS: $_" -ForegroundColor Red
}

Write-Host ""
Write-Host "JARVIS has been closed." -ForegroundColor Cyan
Read-Host "Press Enter to exit" 