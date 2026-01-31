# Start the Flask app bound to 127.0.0.1:5001 (non-admin)
# Usage: powershell -ExecutionPolicy Bypass -File .\scripts\start_on_5001.ps1
$python = Join-Path $PSScriptRoot "..\.venv\Scripts\python.exe"
if (-not (Test-Path $python)) { $python = "C:\\Users\\$env:USERNAME\\AppData\\Local\\Programs\\Python\\Python.exe" }
if (-not (Test-Path $python)) { Write-Error "Could not find python executable. Adjust the path in this script."; exit 1 }
Write-Output "Starting app on 127.0.0.1:5001 using: $python"
Start-Process -NoNewWindow -FilePath $python -ArgumentList "run.py --port=5001" -WorkingDirectory (Resolve-Path "$PSScriptRoot\..")
Write-Output "Flask started (background). Check http://127.0.0.1:5001"