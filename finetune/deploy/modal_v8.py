"""Serve the Kürsü v8 opponent on Modal.

llama.cpp b12428 (the build v8 was exported and evaluated with) runs the Qwen3.5-9B Q4_K_M base
with the v8 LoRA applied at runtime, behind an OpenAI-compatible API that needs an API key.
The model files come from the private Hugging Face repo beetropic/kursu-v8-gguf.

  modal run finetune/deploy/modal_v8.py::download   # once: model files into the Volume, checked
  modal deploy finetune/deploy/modal_v8.py          # the endpoint; prints its URL

Modal Secrets (dashboard > Secrets):
  huggingface  HF_TOKEN=<read token of an account in the beetropic organization>
  kursu-v8     LLAMA_API_KEY=<long random value; the backend sends it as OPPONENT_API_KEY>

The backend uses <URL>/v1 as OPPONENT_BASE_URL and <URL>/health as OPPONENT_WARMUP_URL.
Do not change the llama.cpp version or merge the LoRA into the base: v8 was evaluated this way.
Data: ParlaMint-TR 5.0 (CC BY 4.0) derived; base model Qwen3.5-9B (Apache 2.0).
"""

import hashlib
import os
import subprocess
import time
import urllib.request

import modal

LLAMA_CPP_TAG = "b12428"  # commit b4c0e00, as in the model card
REPO = "beetropic/kursu-v8-gguf"
BASE = "qwen3.5-9b-base-q4_k_m.gguf"
LORA = "kursu-v8-lora-f16.gguf"
MODELS = "/models"
PORT = 8080
SLOTS = 4  # games served at once; each slot has the 4,096-token context v8 was evaluated with
GPU = "L4"  # "T4" is cheaper, "A10G" faster; measure before changing
STARTUP_TIMEOUT = 300  # seconds for a cold container to load the model (about 60 s on an L4)

app = modal.App("kursu-v8")
volume = modal.Volume.from_name("kursu-v8", create_if_missing=True)

image = (
    modal.Image.from_registry("nvidia/cuda:12.4.1-devel-ubuntu22.04", add_python="3.12")
    .apt_install("git", "cmake", "build-essential", "libcurl4-openssl-dev")
    .run_commands(
        f"git clone --depth 1 --branch {LLAMA_CPP_TAG} https://github.com/ggml-org/llama.cpp /llama.cpp",
        # Built without a GPU: for T4 (75), A10G (86) and L4 (89), not for the builder's CPU.
        "cmake -S /llama.cpp -B /llama.cpp/build -DGGML_CUDA=ON -DGGML_NATIVE=OFF"
        " -DLLAMA_BUILD_TESTS=OFF -DCMAKE_CUDA_ARCHITECTURES='75;86;89'"
        # No web chat UI: the backend only uses the API, and the prebuilt UI download for this
        # tag is incomplete, which fails the build.
        " -DLLAMA_USE_PREBUILT_UI=OFF -DLLAMA_BUILD_UI=OFF"
        " -DCMAKE_EXE_LINKER_FLAGS=-Wl,--allow-shlib-undefined",
        "cmake --build /llama.cpp/build --config Release -j 8 --target llama-server",
    )
    .pip_install("huggingface_hub[hf_xet]")
)


@app.function(
    image=image,
    volumes={MODELS: volume},
    secrets=[modal.Secret.from_name("huggingface")],
    timeout=3600,
)
def download() -> None:
    """Copy the model files from Hugging Face into the Volume and check their SHA-256."""
    from huggingface_hub import hf_hub_download

    for name in (BASE, LORA, "SHA256SUMS"):
        hf_hub_download(REPO, name, local_dir=MODELS)
    expected = {}
    with open(f"{MODELS}/SHA256SUMS") as sums:
        for line in sums:
            digest, name = line.split()
            expected[name] = digest
    for name in (BASE, LORA):
        digest = hashlib.sha256()
        with open(f"{MODELS}/{name}", "rb") as model_file:
            for chunk in iter(lambda: model_file.read(1 << 24), b""):
                digest.update(chunk)
        if digest.hexdigest() != expected[name]:
            raise SystemExit(f"{name}: checksum mismatch, do not serve it")
        print(f"{name}: OK")
    volume.commit()


@app.function(
    image=image,
    gpu=GPU,
    volumes={MODELS: volume},
    secrets=[modal.Secret.from_name("kursu-v8")],
    scaledown_window=600,  # a game in progress stays warm between turns
    min_containers=0,  # 1 only on demo day
    # One L4 serves SLOTS games at once; more requests wait instead of starting another GPU.
    # /health needs no key, so without a cap anyone with the URL could start many containers.
    max_containers=1,
)
@modal.concurrent(max_inputs=SLOTS)
@modal.web_server(port=PORT, startup_timeout=STARTUP_TIMEOUT)
def serve() -> None:
    """llama-server with the flags of finetune/scripts/serve_v8.ps1; only host, port, slots and
    the API key differ. /health answers without the key.

    Returns only once the model is loaded: llama-server opens its port first and answers
    503 Loading model until then, and Modal sends requests as soon as the port is open."""
    server = subprocess.Popen(
        [
            "/llama.cpp/build/bin/llama-server",
            "-m", f"{MODELS}/{BASE}",
            "--lora", f"{MODELS}/{LORA}",
            "-ngl", "99",
            "--jinja",
            "--reasoning", "off",
            "--temp", "0.7",
            "--top-p", "0.9",
            "--top-k", "50",
            "--min-p", "0",
            "--repeat-penalty", "1.1",
            "--repeat-last-n", "4096",
            "--samplers", "penalties;temperature;top_k;top_p",
            "-np", str(SLOTS),
            "-c", str(4096 * SLOTS),
            "--host", "0.0.0.0",
            "--port", str(PORT),
            "--api-key", os.environ["LLAMA_API_KEY"],
        ]
    )  # fmt: skip
    wait_until_loaded(server)


def wait_until_loaded(server: subprocess.Popen) -> None:
    """Wait until /health answers 200, a little less than Modal's startup timeout."""
    deadline = time.monotonic() + STARTUP_TIMEOUT - 20
    while time.monotonic() < deadline:
        if server.poll() is not None:
            raise RuntimeError(f"llama-server exited with code {server.returncode}")
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/health", timeout=5) as reply:
                if reply.status == 200:
                    return
        except OSError:  # not listening yet, or 503 while the model loads
            pass
        time.sleep(1)
    raise RuntimeError("llama-server did not load the model in time")
