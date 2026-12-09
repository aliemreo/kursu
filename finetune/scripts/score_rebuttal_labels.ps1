# Score the rebuttal labelling sheet (reports\rebuttal_labels.md) after it has been labelled:
#   powershell -ExecutionPolicy Bypass -File scripts\score_rebuttal_labels.ps1
# Prints precision per group (strong / weak / shared) and per cue.
$root = Split-Path $PSScriptRoot -Parent
$wslRoot = (wsl -d Ubuntu -- wslpath -a ($root -replace '\\', '/')).Trim()
wsl -d Ubuntu -- bash -lc "cd '$wslRoot' && ~/venvs/kursu/bin/python -I scripts/rebuttal_labels.py score"
