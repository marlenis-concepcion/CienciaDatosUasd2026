# Start the agent in Docker and open it in the browser (Windows, PowerShell).
# Usage: right click > «Run with PowerShell», or in a terminal:  .\open_agent.ps1
Set-Location -Path $PSScriptRoot
if (-not $env:AGENT_PORT) {
    Write-Host 'Set the port first, for example:  $env:AGENT_PORT="####"; .\open_agent.ps1'
    exit 1
}
$Url = "http://localhost:$($env:AGENT_PORT)"

docker info *> $null
if ($LASTEXITCODE -ne 0) {
    Write-Host "Docker Desktop is not running. Open it, wait until it says «Engine running» and run this script again."
    exit 1
}
docker compose up --build -d
if ($LASTEXITCODE -ne 0) { exit 1 }

Write-Host "Waiting for the agent..."
for ($i = 0; $i -lt 120; $i++) {
    try {
        Invoke-WebRequest -Uri "$Url/_stcore/health" -UseBasicParsing -TimeoutSec 2 | Out-Null
        Start-Process $Url
        Write-Host "Agent open at $Url  (to stop it: .\close_agent.ps1)"
        exit 0
    } catch { Start-Sleep -Seconds 1 }
}
Write-Host "The agent did not respond. Check: docker compose logs"
exit 1
