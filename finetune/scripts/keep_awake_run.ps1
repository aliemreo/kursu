# Run a WSL command while holding a Windows "system required" power request. Modern Standby on idle is prevented by
# the display timeout "never" that scripts\background_job.ps1 sets; the blank screensaver (scrnsave.scr, 5 min)
# then turns the OLED black without ending the awake state (v4 run, 2026-10-27 22:05 to 00:05: no standby).
# No "display required" request: during the v5 run it also kept the screensaver from starting, so the OLED showed a
# picture for hours.
# The request is released when the command ends or this process exits. Log: outputs\keep_awake.log
# Usage: powershell -File scripts\keep_awake_run.ps1 -WslCommand "bash /mnt/c/.../run_full.sh ..."
param([Parameter(Mandatory = $true)][string]$WslCommand)
$root = Split-Path $PSScriptRoot -Parent
$log = Join-Path $root "outputs\keep_awake.log"
Add-Type -Namespace Win32 -Name Power -MemberDefinition @"
[DllImport("kernel32.dll", SetLastError = true)]
public static extern uint SetThreadExecutionState(uint esFlags);
"@
$ES_CONTINUOUS = [uint32]"0x80000000"
$ES_SYSTEM_REQUIRED = [uint32]"0x00000001"
$prev = [Win32.Power]::SetThreadExecutionState($ES_CONTINUOUS -bor $ES_SYSTEM_REQUIRED)
"$(Get-Date -Format s) system-required request set (previous state 0x{0:X}); running: {1}" -f $prev, $WslCommand |
    Add-Content $log
try {
    $p = Start-Process -FilePath "wsl.exe" -ArgumentList "-d Ubuntu -- $WslCommand" -WindowStyle Hidden -PassThru -Wait
    "$(Get-Date -Format s) command ended with exit code $($p.ExitCode)" | Add-Content $log
}
finally {
    [void][Win32.Power]::SetThreadExecutionState($ES_CONTINUOUS)
    "$(Get-Date -Format s) system-required request released" | Add-Content $log
}
