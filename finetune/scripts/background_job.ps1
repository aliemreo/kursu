# Runs a WSL command in a hidden window while keeping the laptop out of Modern Standby, then restores the display
# timeout from outputs\display_settings_backup.json, even on failure. Used by start_training.ps1 and start_eval.ps1.
#   - display timeout on AC -> never (on this laptop, display-off starts Modern Standby; the blank screensaver
#     still turns the OLED black after 5 min)
#   - system-required power request for the whole run (scripts\keep_awake_run.ps1)
#   - pre-flight: if the laptop is already in Modern Standby (screen timed out before the launch), wake it with an
#     injected 1-pixel mouse move (this ended standby on 2026-10-28; SetThreadExecutionState did not on 2026-10-27)
#     and log a WARNING if it stays in standby. In standby the job still runs, but the ASUS cooling profile is
#     quiet: on 2026-10-27 the GPU sat at 87 C and ~50 W (normal: ~75 C, ~85 W), i.e. about half speed.
#   - a WARNING if the laptop runs on battery (the DC display timeout then still starts standby, and the battery
#     cannot carry a GPU run)
param([Parameter(Mandatory = $true)][string]$WslCommand, [string]$Name = "job")
$root = Split-Path $PSScriptRoot -Parent
$log = Join-Path $root "outputs\keep_awake.log"
$backup = Get-Content (Join-Path $root "outputs\display_settings_backup.json") -Raw | ConvertFrom-Json
$minutes = [int]($backup.monitor_timeout_ac_seconds / 60)

function Test-ModernStandby {
    # the newest Kernel-Power 506 (entering Modern Standby) / 507 (exiting) event says which state we are in
    $e = Get-WinEvent -FilterHashtable @{ LogName = 'System'; ProviderName = 'Microsoft-Windows-Kernel-Power'; Id = 506, 507 } `
        -MaxEvents 1 -ErrorAction SilentlyContinue
    return ($null -ne $e -and $e.Id -eq 506)
}

function Send-MouseNudge {
    # one pixel right and back: counts as user input, which ends Modern Standby
    Add-Type -Namespace Win32 -Name Nudge -MemberDefinition @"
[StructLayout(LayoutKind.Sequential)] public struct MOUSEINPUT { public int dx, dy; public uint mouseData, dwFlags, time; public IntPtr extra; }
[StructLayout(LayoutKind.Sequential)] public struct INPUT { public uint type; public MOUSEINPUT mi; }
[DllImport("user32.dll")] public static extern uint SendInput(uint n, INPUT[] inputs, int size);
public static uint Move() {
    var a = new INPUT[2];
    a[0].mi.dx = 1; a[0].mi.dwFlags = 1; a[1].mi.dx = -1; a[1].mi.dwFlags = 1;  // type 0 = mouse, 1 = MOVE
    return SendInput(2, a, Marshal.SizeOf(typeof(INPUT)));
}
"@
    [void][Win32.Nudge]::Move()
}

try {
    powercfg /change monitor-timeout-ac 0
    "$(Get-Date -Format s) $Name`: display timeout on AC -> never" | Add-Content $log
    Add-Type -AssemblyName System.Windows.Forms
    if ([System.Windows.Forms.SystemInformation]::PowerStatus.PowerLineStatus -ne "Online") {
        "$(Get-Date -Format s) $Name`: WARNING running on battery: standby after the DC display timeout, and the battery cannot carry the run" |
            Add-Content $log
    }
    if (Test-ModernStandby) {
        Send-MouseNudge
        Start-Sleep -Seconds 10
        $state = if (Test-ModernStandby) { "still in Modern Standby: reduced cooling, the job runs at about half speed" } else { "woke it with a mouse nudge" }
        "$(Get-Date -Format s) $Name`: WARNING launched during Modern Standby (screen had timed out); $state" | Add-Content $log
    }
    & (Join-Path $PSScriptRoot "keep_awake_run.ps1") -WslCommand $WslCommand
}
finally {
    powercfg /change monitor-timeout-ac $minutes
    "$(Get-Date -Format s) $Name`: display timeout on AC restored to $minutes min" | Add-Content $log
}
