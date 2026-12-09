# Score the blind A/B sheet after rating it (Windows PowerShell, from the project folder):
#   powershell -ExecutionPolicy Bypass -File scripts\score_ab.ps1            (repetition-penalty run, default)
#   powershell -ExecutionPolicy Bypass -File scripts\score_ab.ps1 -Tag ""    (original run)
# Prints the win rates and writes them into the matching reports\eval_report*.md.
param([string]$Tag = "rep1.1")
$args_ = if ($Tag) { "--tag $Tag" } else { "" }
$root = Split-Path $PSScriptRoot -Parent
$wslRoot = (wsl -d Ubuntu -- wslpath -a ($root -replace '\\', '/')).Trim()
wsl -d Ubuntu -- bash -lc "cd '$wslRoot' && ~/venvs/kursu/bin/python -I scripts/05_eval.py --phase score $args_"
