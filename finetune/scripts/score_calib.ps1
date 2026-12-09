# Score the calibration sheet (real MP reply vs base model) after it has been rated:
#   powershell -ExecutionPolicy Bypass -File scripts\score_calib.ps1
# Prints the real-MP win rates and appends them to reports\eval_report_rep1.1.md.
param([string]$Tag = "rep1.1")
$root = Split-Path $PSScriptRoot -Parent
$wslRoot = (wsl -d Ubuntu -- wslpath -a ($root -replace '\\', '/')).Trim()
wsl -d Ubuntu -- bash -lc "cd '$wslRoot' && ~/venvs/kursu/bin/python -I scripts/calibration_ab.py score --tag $Tag"
