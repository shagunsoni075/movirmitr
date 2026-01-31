# Run this script as Administrator to add an inbound firewall rule for port 5000
# Usage (PowerShell as Admin):
#   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass; .\scripts\add_firewall_rule.ps1

$admin = ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $admin) {
  Write-Error "This script must be run as Administrator. Open PowerShell 'Run as Administrator' and try again."
  exit 1
}

try {
  # Add rule for port 5000
  New-NetFirewallRule -DisplayName "Allow Flask 5000" -Direction Inbound -LocalPort 5000 -Protocol TCP -Action Allow -Profile Any -ErrorAction Stop
  Write-Output "Firewall rule added: Allow Flask 5000"
} catch {
  Write-Error "Failed to add firewall rule: $_"
  exit 1
}
