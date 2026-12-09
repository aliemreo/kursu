# Step 5 evaluation with one command (Windows PowerShell, from the project folder, laptop on AC power).
#   v1 with repetition penalty (default):  powershell -ExecutionPolicy Bypass -File scripts\start_eval.ps1
#   v2, the plan's sampling:                 ... start_eval.ps1 -Tag v2 -Rep 1.0 -Adapter outputs/adapter_v2 `
#                                               -Test data/processed/v2/test.jsonl -Train data/processed/v2/train.jsonl
# Base and fine-tuned, same seeds: 50 rebuttals and 20 general questions each (~1 h 50 min), then the checks
# (~2 min). Bits per character is reused only for the original test set, otherwise recomputed (~6 min).
# Outputs: outputs\eval_<tag>\, reports\eval_report_<tag>.md, reports\ab_sheet_<tag>.md, reports\ab_key_<tag>.json
# (keep closed while rating). Runs through scripts\background_job.ps1 (no Modern Standby, display timeout restored
# at the end). Rerunning the command continues where an interrupted run stopped.
param([string]$Rep = "1.1", [string]$Tag = "rep1.1", [string]$Adapter = "", [string]$Test = "", [string]$Train = "")
$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
$wslRoot = (wsl -d Ubuntu -- wslpath -a ($root -replace '\\', '/')).Trim()
Set-Location $root

$bat = Get-CimInstance Win32_Battery
if ($bat -and $bat.BatteryStatus -ne 2) { throw "Not on AC power: plug the laptop in and run again." }
$gpu = wsl -d Ubuntu -- nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits
if ([int]$gpu -gt 1000) { throw "The GPU is in use ($gpu MiB): close scripts\chat.py or other GPU jobs first." }

# save the current display timeout (unless a previous run left it at 'never')
$cur = [Convert]::ToInt32(((powercfg /query SCHEME_CURRENT SUB_VIDEO VIDEOIDLE | Select-String "Current AC").Line.Split(':')[1].Trim()), 16)
if ($cur -gt 0) {
    $b = Get-Content outputs\display_settings_backup.json -Raw | ConvertFrom-Json
    $b.monitor_timeout_ac_seconds = $cur
    $b | ConvertTo-Json | Set-Content outputs\display_settings_backup.json -Encoding utf8
}

$extra = ""
if ($Adapter) { $extra += " --adapter $Adapter" }
if ($Test) { $extra += " --test $Test" }
if ($Train) { $extra += " --train $Train" }
$cmd = "bash $wslRoot/scripts/run_eval.sh generate,checks --rep $Rep --tag $Tag$extra"
Start-Process -FilePath "powershell.exe" -WindowStyle Hidden -ArgumentList @(
    "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "`"$root\scripts\background_job.ps1`"",
    "-Name", "eval_$Tag", "-WslCommand", "`"$cmd`"")
Start-Sleep -Seconds 8
Write-Host "Started $(Get-Date -Format HH:mm). Expected finish about $((Get-Date).AddMinutes(120).ToString('HH:mm'))."
Write-Host "Progress: Get-Content outputs\eval_$Tag\generate.log -Tail 3"
Write-Host "When done: rate reports\ab_sheet_$Tag.md, then run: powershell -ExecutionPolicy Bypass -File scripts\score_ab.ps1 -Tag $Tag"
