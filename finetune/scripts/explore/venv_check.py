"""Confirm the venv's Python has C headers (Triton compiles a helper at runtime) and the stack imports."""
import os
import sys
import sysconfig

inc = sysconfig.get_paths()["include"]
print("python", sys.version.split()[0], sys.executable, "| Python.h:", os.path.exists(os.path.join(inc, "Python.h")))
import torch  # noqa: E402
import transformers  # noqa: E402
import trl  # noqa: E402
import unsloth  # noqa: E402

print("torch", torch.__version__, "| transformers", transformers.__version__, "| trl", trl.__version__,
      "| unsloth", unsloth.__version__, "| cuda ok", torch.cuda.is_available())
