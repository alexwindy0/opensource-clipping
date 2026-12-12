# test_ollama.py
import os
import sys

sys.path.insert(0, ".")

from clipping.providers.litellm import LiteLLMProvider
from types import SimpleNamespace

# 1. Setup a minimal config mirroring your .env
cfg = SimpleNamespace()
cfg.ai_provider = "litellm"
cfg.litellm_model = (
    "ollama_chat/qwen2.5:3b-instruct"  # Use the prefixed model from Step 3
)
cfg.litellm_timeout = 30

# 2. Mock the actual API call to see if the provider initializes correctly
# (We use a simple mock to avoid needing a real model response immediately)
try:
    provider = LiteLLMProvider(cfg)
    print("✅ LiteLLMProvider initialized successfully with model:", provider.model)
    print("✅ OLLAMA_API_BASE env var is:", os.environ.get("OLLAMA_API_BASE"))
except Exception as e:
    print("❌ Failed to initialize provider:", e)
