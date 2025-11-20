# PowerShell script to verify heap_examples package functionality
# This script installs the package and runs tests without creating a virtual environment

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Heap Examples - Verification Script" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Get script directory
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$projectRoot = Split-Path -Parent $scriptDir

# Navigate to project root
Set-Location $projectRoot
Write-Host "Project directory: $projectRoot`n" -ForegroundColor Yellow

# Check Python installation
Write-Host "Checking Python installation..." -ForegroundColor Green
try {
    $pythonVersion = python --version 2>&1
    Write-Host "Found: $pythonVersion`n" -ForegroundColor Green
} catch {
    Write-Host "ERROR: Python not found. Please install Python 3.9 or higher." -ForegroundColor Red
    exit 1
}

# Install package in editable mode
Write-Host "Installing heap_examples package..." -ForegroundColor Green
python -m pip install --upgrade pip --quiet
python -m pip install -e . --quiet

if ($LASTEXITCODE -ne 0) {
    Write-Host "`nERROR: Package installation failed." -ForegroundColor Red
    exit 1
}
Write-Host "Package installed successfully.`n" -ForegroundColor Green

# Install pytest if not available
Write-Host "Installing pytest..." -ForegroundColor Green
python -m pip install pytest --quiet

if ($LASTEXITCODE -ne 0) {
    Write-Host "`nERROR: pytest installation failed." -ForegroundColor Red
    exit 1
}
Write-Host "pytest installed successfully.`n" -ForegroundColor Green

# Run tests
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Running Test Suite" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

python -m pytest tests/ -v

if ($LASTEXITCODE -ne 0) {
    Write-Host "`nERROR: Tests failed." -ForegroundColor Red
    exit 1
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Testing CLI Demo" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Test CLI (capture output to verify it runs without error)
python -m heap_examples.cli | Out-Null

if ($LASTEXITCODE -ne 0) {
    Write-Host "`nERROR: CLI demo failed." -ForegroundColor Red
    exit 1
}

Write-Host "CLI demo executed successfully.`n" -ForegroundColor Green

# Quick functionality test
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Quick Functionality Test" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

$testScript = @"
from heap_examples import MinHeap, MaxHeap

# Test MinHeap
min_heap = MinHeap([5, 7, 9, 16, 11])
print(f'MinHeap minimum: {min_heap.find_min()}')
min_heap.insert(3)
print(f'After insert(3): {min_heap.find_min()}')

# Test MaxHeap
max_heap = MaxHeap([5, 7, 9, 16, 11])
print(f'MaxHeap maximum: {max_heap.find_max()}')
max_heap.insert(20)
print(f'After insert(20): {max_heap.find_max()}')

print('All operations completed successfully!')
"@

python -c $testScript

if ($LASTEXITCODE -ne 0) {
    Write-Host "`nERROR: Functionality test failed." -ForegroundColor Red
    exit 1
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Verification Complete - All Tests Passed!" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Cyan

exit 0
