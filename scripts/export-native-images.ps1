param(
  [string]$Exe = "C:\Users\admin\Documents\Flowgorithm\Flowgorithm.exe",
  [string]$Root = (Get-Location).Path
)

# Best-effort UI automation for Flowgorithm native image export.
# Flowgorithm menus can vary by version/language; verify manually if this script misses controls.
Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes,System.Windows.Forms
Add-Type -TypeDefinition @"
using System;
using System.Runtime.InteropServices;
public class WU {
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int n);
}
"@

$files = Get-ChildItem (Join-Path $Root "examples") -Recurse -Filter *.fprg | Sort-Object FullName
foreach ($f in $files) {
  Get-Process Flowgorithm -ErrorAction SilentlyContinue | Stop-Process -Force
  Start-Sleep -Milliseconds 400
  Start-Process $Exe "`"$($f.FullName)`"" | Out-Null
  Start-Sleep -Seconds 3
  $p = Get-Process Flowgorithm -ErrorAction SilentlyContinue | Select-Object -First 1
  if (-not $p) { Write-Warning "No process for $($f.Name)"; continue }
  [WU]::ShowWindow($p.MainWindowHandle, 3) | Out-Null
  [WU]::SetForegroundWindow($p.MainWindowHandle) | Out-Null
  Start-Sleep -Milliseconds 500

  # Attempt: Tools -> Export to an Image File...
  [System.Windows.Forms.SendKeys]::SendWait('%t')
  Start-Sleep -Milliseconds 600
  [System.Windows.Forms.SendKeys]::SendWait('e')
  Start-Sleep -Milliseconds 1200

  $out = [IO.Path]::ChangeExtension($f.FullName, '.png')
  [System.Windows.Forms.SendKeys]::SendWait($out)
  Start-Sleep -Milliseconds 250
  [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
  Start-Sleep -Seconds 1
  [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')
  Write-Output "attempted: $out"
}

Get-Process Flowgorithm -ErrorAction SilentlyContinue | Stop-Process -Force
Write-Output "Done. Verify exported PNGs visually; menu shortcuts may differ by version."
