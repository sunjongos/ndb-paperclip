Write-Host "Syncing Antigravity AI Agents (루카, 영자, 영식, 경수, 닥터아이, 세라)..." -ForegroundColor Cyan
git pull origin master
git add .
git commit -m "Auto-sync: Update all AI agents and workspace states via Antigravity"
git push origin master
Write-Host "Sync Complete! You can now pull these changes from any other computer." -ForegroundColor Green
