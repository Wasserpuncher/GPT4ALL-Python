import os

import gpt4all

model = os.getenv("GPT4ALL_MODEL") or "ggml-v3-13b-hermes-q5_1"
try:
    gpt = gpt4all.GPT4All(model, allow_download=False)
except (FileNotFoundError, ValueError, OSError) as exc:
    raise SystemExit(
        "Could not load the local model. Set GPT4ALL_MODEL to a compatible "
        "model file in your GPT4All model directory."
    ) from exc

print(gpt.generate("Program me a website"))
