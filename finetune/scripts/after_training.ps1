# Waits (hidden) until the v2 training run has finished, then runs scripts/after_training_v2.sh (loss curve and
# loop check) while keeping the laptop out of Modern Standby, and restores the display timeout at the end.
# The training job restores the display timeout when it ends, so this job sets it to 'never' again before its
# own work. Started once:  powershell -ExecutionPolicy Bypass -File scripts\after_training.ps1
$root = Split-Path $PSScriptRoot -Parent
$wslRoot = (wsl -d Ubuntu -- wslpath -a ($root -replace '\\', '/')).Trim()
$log = Join-Path $root "outputs\keep_awake.log"
$trainLog = Join-Path $root "outputs\train_v2.log"
"$(Get-Date -Format s) after-training: waiting for 'finished' in outputs\train_v2.log" | Add-Content $log
while (-not (Select-String -Path $trainLog -Pattern '^=== finished' -Quiet)) { Start-Sleep -Seconds 60 }
Start-Sleep -Seconds 30   # let the training job release the GPU and restore the display timeout first
& (Join-Path $PSScriptRoot "background_job.ps1") -Name "after-training_v2" `
    -WslCommand "bash $wslRoot/scripts/after_training_v2.sh"
