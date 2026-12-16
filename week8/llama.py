import os

import modal
from modal import Image
from huggingface_hub import HfApi

# Setup

app = modal.App("llama")
image = Image.debian_slim().pip_install("torch", "transformers", "accelerate")
secrets = [modal.Secret.from_name("huggingface-secret")]
print(f"secrets: {secrets}")
GPU = "T4"
MODEL_NAME = "meta-llama/Llama-3.2-3B"


@app.function(image=image, secrets=secrets, gpu=GPU, timeout=1800)
def generate(prompt: str) -> str:
    from transformers import AutoTokenizer, AutoModelForCausalLM, set_seed


    # print(f"secrets: {secrets}")
    # token = os.environ.get("HF_TOKEN")
#     print(
#     "len:", len(token) if token else None,
#     "starts_hf_:", token.startswith("hf_") if token else None,
#     "has_whitespace:", any(c.isspace() for c in token) if token else None, flush=True
# )
#     print(f"HF_TOKEN exists: {bool(token)}, len: {len(token) if token else 0}")
#     if token:
#         print(f"HF whoami: {HfApi().whoami(token=token)['name']}")
    
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    tokenizer.pad_token = tokenizer.eos_token
    tokenizer.padding_side = "right"

    model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, device_map="auto")

    set_seed(42)
    inputs = tokenizer.encode(prompt, return_tensors="pt").to("cuda")
    outputs = model.generate(inputs, max_new_tokens=5)
    return tokenizer.decode(outputs[0])
