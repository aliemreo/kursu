# Keep the laptop out of sleep / Modern Standby while unattended jobs run, then restore the settings.
# Same method as finetune/scripts/keep_awake_run.ps1 and background_job.ps1 (tested there on this laptop):
#   - AC display timeout -> never (on this laptop display-off starts Modern Standby); the blank screensaver
#     (scrnsave.scr, 5 min, already configured) still turns the OLED black
#   - a "system required" power request (no "display required", which would block the screensaver)
# Ends when $StopFile appears or after $Minutes, and always restores the previous AC display timeout.
# Usage: pwsh -File scripts\keep_awake.ps1 [-Minutes 180] [-StopFile index\keep_awake.stop]
param([int]$Minutes = 180, [string]$StopFile = "$PSScriptRoot\..\index\keep_awake.stop")
$log = "$PSScriptRoot\..\index\keep_awake.log"
Add-Type -Namespace Win32 -Name Power -MemberDefinition @"
[DllImport("kernel32.dll", SetLastError = true)]
public static extern uint SetThreadExecutionState(uint esFlags);
"@
$ES_CONTINUOUS = [uint32]"0x80000000"
$ES_SYSTEM_REQUIRED = [uint32]"0x00000001"
$q = powercfg -query SCHEME_CURRENT SUB_VIDEO VIDEOIDLE | Select-String "Current AC Power Setting Index: (0x[0-9a-fA-F]+)"
$prevMin = [int]([Convert]::ToInt32($q.Matches[0].Groups[1].Value, 16) / 60)
Remove-Item $StopFile -ErrorAction SilentlyContinue
try {
    powercfg /change monitor-timeout-ac 0
    [void][Win32.Power]::SetThreadExecutionState($ES_CONTINUOUS -bor $ES_SYSTEM_REQUIRED)
    "$(Get-Date -Format s) keep-awake on (AC display timeout was $prevMin min -> never), max $Minutes min" | Add-Content $log
    $end = (Get-Date).AddMinutes($Minutes)
    while ((Get-Date) -lt $end -and -not (Test-Path $StopFile)) { Start-Sleep -Seconds 20 }
}
finally {
    [void][Win32.Power]::SetThreadExecutionState($ES_CONTINUOUS)
    powercfg /change monitor-timeout-ac $prevMin
    Remove-Item $StopFile -ErrorAction SilentlyContinue
    "$(Get-Date -Format s) keep-awake off, AC display timeout restored to $prevMin min" | Add-Content $log
}
