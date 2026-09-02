Write-Host "========================================================" -ForegroundColor Cyan
Write-Host "Installing len CLI (ProjectLens)..." -ForegroundColor Cyan
Write-Host "========================================================" -ForegroundColor Cyan

pip install -e "$PSScriptRoot"

Write-Host "`n========================================================" -ForegroundColor Green
Write-Host "[SUCCESS] len CLI is installed!" -ForegroundColor Green
Write-Host "You can now run 'len' directly from PowerShell and CMD." -ForegroundColor Green
Write-Host "Example commands:" -ForegroundColor White
Write-Host "  len" -ForegroundColor Gray
Write-Host "  len 3" -ForegroundColor Gray
Write-Host "  len -c" -ForegroundColor Gray
Write-Host "  len -f [file]" -ForegroundColor Gray
Write-Host "  len -F [folder]" -ForegroundColor Gray
Write-Host "========================================================" -ForegroundColor Green
