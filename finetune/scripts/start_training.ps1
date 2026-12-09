# Step 4: start a main training run with one command (Windows PowerShell, from the project folder).
#   1. checks AC power and that the GPU is free; disables sleep/hibernation on AC; saves the display timeout
#   2. runs the 30-step throughput test (~10-15 min) and reads max_steps for the 7-hour budget
#      (-SkipThroughput reuses the last test of this config, e.g. after a -DryRun)
#   3. records the command, max_steps and expected finish in reports/train_log[_<v>].md
#   4. launches scripts/run_full.sh through scripts/background_job.ps1 (hidden window, no Modern Standby,
#      display timeout restored at the end). Logs: outputs/train[_<v>].log, outputs/gpu[_<v>].log
# Usage: powershell -File scripts\start_training.ps1 [-Config configs/train_v2.yaml] [-Batch 2] [-Accum 8]
#                                                     [-DryRun] [-SkipThroughput]
param([string]$Config = "configs/train.yaml", [int]$Batch = 2, [int]$Accum = 8, [switch]$DryRun,
      [switch]$SkipThroughput)
$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
Set-Location $root
$wslRoot = (wsl -d Ubuntu -- wslpath -a ($root -replace '\\', '/')).Trim()
$stem = [IO.Path]::GetFileNameWithoutExtension($Config)
$sfx = if ($stem -eq "train") { "" } else { "_" + $stem.Substring(6) }   # train_v2 -> _v2
$runDir = (Select-String -Path $Config -Pattern '^\s*output_dir:\s*(\S+)').Matches[0].Groups[1].Value

# 1. power, GPU, display backup
$bat = Get-CimInstance Win32_Battery
if ($bat -and $bat.BatteryStatus -ne 2) { throw "Not on AC power: plug the laptop in and run again." }
$gpu = wsl -d Ubuntu -- nvidia-smi --query-gpu=memory.used --format=csv,noheader,nounits
if ([int]$gpu -gt 1000) { throw "The GPU is in use ($gpu MiB): close scripts\chat.py or other GPU jobs first." }
powercfg /change standby-timeout-ac 0
powercfg /change hibernate-timeout-ac 0
$cur = [Convert]::ToInt32(((powercfg /query SCHEME_CURRENT SUB_VIDEO VIDEOIDLE | Select-String "Current AC").Line.Split(':')[1].Trim()), 16)
if ($cur -gt 0) {
    $b = Get-Content outputs\display_settings_backup.json -Raw | ConvertFrom-Json
    $b.monitor_timeout_ac_seconds = $cur
    $b | ConvertTo-Json | Set-Content outputs\display_settings_backup.json -Encoding utf8
}
Write-Host "AC power OK, GPU free; sleep and hibernation on AC disabled."
if (Test-Path $runDir) { Write-Host "$runDir exists: the run will RESUME from its last checkpoint." }

# 2. throughput test
$summary = "outputs/throughput_b${Batch}x${Accum}${sfx}/summary.json"
if (-not $SkipThroughput -or -not (Test-Path $summary)) {
    Write-Host "Running the 30-step throughput test ($Config, batch $Batch x $Accum)..."
    wsl -d Ubuntu -- bash -lc "cd $wslRoot && ~/venvs/kursu/bin/python -u -I scripts/04_train.py --config $Config --mode throughput --batch $Batch --accum $Accum > outputs/throughput${sfx}.log 2>&1"
    if ($LASTEXITCODE -ne 0) { throw "Throughput test failed: see outputs/throughput${sfx}.log" }
}
$s = Get-Content $summary -Raw | ConvertFrom-Json
$steps = [int]$s.max_steps_for_budget
if ($s.peak_mib_estimate -ge 11264) { throw "Peak VRAM estimate $($s.peak_mib_estimate) MiB is over 11 GB: use -Batch 1 -Accum 16" }

# 3. deadline, expected finish, record
$every = [int](Select-String -Path $Config -Pattern '^\s*eval_save_every:\s*(\d+)').Matches[0].Groups[1].Value
$start = Get-Date
$deadline = $start.AddHours(7)
$deadlineIso = $deadline.ToString("yyyy-MM-ddTHH:mm")
$expectedMin = ($steps * $s.s_per_step + [math]::Ceiling($steps / $every) * ($s.eval_seconds_full_val + 60)) / 60 + 10
$expected = $start.AddMinutes($expectedMin)
$cmd = "bash scripts/run_full.sh $steps $deadlineIso $Batch $Accum $Config"
$note = @"

## Launch $($start.ToString("yyyy-MM-dd HH:mm")) ($Config)

- Throughput test: $($s.s_per_step) s/step, $($s.tokens_per_s) tokens/s, peak VRAM about $($s.peak_mib_estimate) MiB (torch $($s.peak_mib_torch_reserved) + context), one full evaluation about $($s.eval_seconds_full_val) s.
- max_steps = **$steps** of $($s.steps_per_epoch) per epoch ($($steps * $Batch * $Accum) examples seen; batch $Batch x accum $Accum).
- Command (WSL): ``$cmd``
- Expected finish about **$($expected.ToString("HH:mm"))**; deadline (hard stop) **$($deadline.ToString("HH:mm"))**.
"@
Write-Host $note
if ($DryRun) { Write-Host "Dry run: not launching, nothing recorded."; exit 0 }
Add-Content -Path "reports/train_log${sfx}.md" -Value $note -Encoding utf8

# 4. launch
Start-Process -FilePath "powershell.exe" -WindowStyle Hidden -ArgumentList @(
    "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", "`"$root\scripts\background_job.ps1`"",
    "-Name", "training$sfx", "-WslCommand", "`"$cmd`"".Replace("bash scripts/", "bash $wslRoot/scripts/"))
Start-Sleep -Seconds 5
Write-Host "Launched. Follow training with: Get-Content outputs\train${sfx}.log -Tail 20 -Wait"
