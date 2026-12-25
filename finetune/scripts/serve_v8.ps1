# Serve Kursu v8 on this laptop with llama.cpp (Windows CUDA build b12428, pinned and checksum-verified in
# outputs\export_kursu-v8\llama.cpp-b12428\assets.txt). The model is Qwen3.5-9B quantised to q4_K_M plus the v8 DPO
# LoRA applied at RUNTIME in 16-bit, which is how v8 was trained and evaluated. A merged 4-bit file would lose the DPO
# update, and Ollama 0.40 no longer accepts LoRA adapters (scripts/06_export.py, reports/model_card_v8.md).
#
# OpenAI-style API on http://127.0.0.1:<Port>/v1 (this laptop only). Thinking is off. The server defaults are the
# Step 5 sampling (temperature 0.7, top_p 0.9, top_k 50, min_p 0, repetition penalty 1.1 over the whole 4,096-token context, in
# the transformers order: penalties, temperature, top_k, top_p).
# Clients must send the system prompt themselves; scripts/ask_v8.py does (rebuttal format of scripts/chat_prompt.py).
#
# Needs AC power: on battery the Silent profile switches the RTX 4080 off.
# Usage:  powershell -ExecutionPolicy Bypass -File scripts\serve_v8.ps1 [-Port 8091]
#         powershell -ExecutionPolicy Bypass -File scripts\serve_v8.ps1 -Stop
param([int]$Port = 8091, [switch]$Stop)
$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
$ex = Join-Path $root "outputs\export_kursu-v8"
$bin = Join-Path $ex "llama.cpp-b12428\bin"
$base = Join-Path $ex "qwen3.5-9b-base-q4_k_m.gguf"
$lora = Join-Path $ex "kursu-v8-lora-f16.gguf"
$bf16 = "~/kursu_export/qwen3.5-9b-base-bf16.gguf"   # in WSL; only needed to quantise the base once
$log = Join-Path $ex "server.log"

if ($Stop) {
    Get-Process llama-server -ErrorAction SilentlyContinue | Stop-Process
    Write-Host "llama-server stopped"
    return
}
$bat = Get-CimInstance Win32_Battery
if ($bat -and $bat.BatteryStatus -ne 2) { throw "Not on AC power: on battery the RTX 4080 is switched off. Plug in and run again." }
if (Get-Process llama-server -ErrorAction SilentlyContinue) { throw "llama-server is already running (stop it with -Stop)" }
if (-not (Test-Path $lora)) { throw "Missing $lora - run in WSL: python scripts/06_export.py lora-gguf" }
if (-not (Test-Path $base)) {
    $bf16 = (wsl -d Ubuntu -- bash -lc "wslpath -w $bf16").Trim()
    if (-not (Test-Path $bf16)) { throw "Missing $bf16 - run in WSL: python scripts/06_export.py base-gguf" }
    Write-Host "Quantising the base model to q4_K_M (one time, ~5 min)..."
    # a separate process: llama-quantize logs to stderr, which Windows PowerShell 5.1 would treat as an error
    $qlog = Join-Path $ex "quantize.log"
    $q = Start-Process -FilePath "$bin\llama-quantize.exe" -ArgumentList "`"$bf16`" `"$base`" Q4_K_M" `
         -NoNewWindow -Wait -PassThru -RedirectStandardError $qlog -RedirectStandardOutput "$qlog.out"
    if ($q.ExitCode -ne 0) { Remove-Item $base -ErrorAction SilentlyContinue; throw "llama-quantize failed (see $qlog)" }
    Get-Content $qlog -Tail 2
}
$argline = "-m `"$base`" --lora `"$lora`" -ngl 99 -c 4096 --jinja --reasoning off " +
           "--temp 0.7 --top-p 0.9 --top-k 50 --min-p 0 --repeat-penalty 1.1 --repeat-last-n 4096 " +
           "--samplers `"penalties;temperature;top_k;top_p`" " +
           "--host 127.0.0.1 --port $Port --log-file `"$log`""
Start-Process -FilePath "$bin\llama-server.exe" -ArgumentList $argline -WindowStyle Hidden
Write-Host "Starting llama-server on http://127.0.0.1:$Port (log: $log)..."
for ($i = 0; $i -lt 90; $i++) {
    Start-Sleep -Seconds 2
    try {
        $h = Invoke-RestMethod "http://127.0.0.1:$Port/health" -TimeoutSec 2
        # ASCII only: Windows PowerShell 5.1 reads this UTF-8 file as ANSI
        if ($h.status -eq "ok") { Write-Host "Ready. Try: python scripts\ask_v8.py --topic Genel `"<opponent's speech>`""; return }
    } catch {}
}
throw "llama-server did not become ready in 3 min; see $log"
