"""Loads providers.json and exposes provider/model resolution."""

import json
import os
from pathlib import Path

from dotenv import load_dotenv

# Global development mode flag. Preserved here because score.py and github.py
# import it from this module.
DEVELOPMENT_MODE = True

# Load root .env first, then engine/.env so values apply regardless of working directory
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
load_dotenv(Path(__file__).resolve().parent / ".env")

_CONFIG_PATH = Path(__file__).parent / "providers.json"

with open(_CONFIG_PATH, encoding="utf-8") as _f:
    _config = json.load(_f)

# Default model, overridable by env.
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", _config["default_model"])

# Flat model -> {temperature, top_p} map. Preserves the contract that
# prompt.MODEL_PARAMETERS exposed to evaluator.py / pdf.py / github.py / score.py.
MODEL_PARAMETERS = {
    model: {k: v for k, v in params.items() if k in ("temperature", "top_p")}
    for provider in _config["providers"].values()
    for model, params in provider["models"].items()
}


def provider_for(model_name: str) -> dict:
    """Resolve provider config for any local or remote model.

    Supports:
    - Ollama, LM Studio, vLLM, LocalAI (local OpenAI-compatible endpoints)
    - Google Gemini (direct key or Vertex AI)
    - OpenAI (gpt-4o, gpt-4o-mini, o1, o3-mini)
    - Anthropic Claude (claude-opus, claude-sonnet, claude-haiku)
    - DeepSeek (deepseek-chat, deepseek-reasoner)
    - Groq (llama-3.3-70b-versatile, etc.)
    - OpenRouter and arbitrary custom endpoints via OPENAI_BASE_URL / CUSTOM_LLM_BASE_URL

    Returns {base_url, api_key, structured_output, extra_body}.
    Raises ValueError if a required API key for a remote service is missing.
    """
    # 1. Custom base URL override (LM Studio, LocalAI, vLLM, custom proxy)
    custom_base_url = os.getenv("CUSTOM_LLM_BASE_URL") or os.getenv("OPENAI_BASE_URL")
    if custom_base_url:
        custom_key = os.getenv("CUSTOM_LLM_API_KEY") or os.getenv("OPENAI_API_KEY")
        if model_name not in MODEL_PARAMETERS:
            MODEL_PARAMETERS[model_name] = {"temperature": 0.1, "top_p": 0.9}
        return {
            "base_url": custom_base_url.rstrip("/"),
            "api_key": custom_key,
            "structured_output": "json_object",
            "extra_body": {},
        }

    # 2. Explicit model definition in providers.json
    for name, prov in _config["providers"].items():
        if model_name in prov["models"]:
            api_key_env = prov.get("api_key_env")
            api_key = os.getenv(api_key_env) if api_key_env else None
            if api_key_env and not api_key:
                raise ValueError(
                    f"Model '{model_name}' uses provider '{name}', which requires "
                    f"env var '{api_key_env}', but it is unset."
                )
            extra_body = {
                **prov.get("extra_body", {}),
                **prov["models"][model_name].get("extra_body", {}),
            }
            base_url = prov["base_url"].rstrip("/")
            if name == "ollama":
                base_url = os.getenv("OLLAMA_BASE_URL", base_url).rstrip("/")
            return {
                "base_url": base_url,
                "api_key": api_key,
                "structured_output": prov.get("structured_output", "json_schema"),
                "extra_body": extra_body,
            }

    # 3. Dynamic prefix matching for unlisted model versions
    if model_name not in MODEL_PARAMETERS:
        MODEL_PARAMETERS[model_name] = {"temperature": 0.1, "top_p": 0.9}

    # OpenAI dynamic prefix
    if model_name.startswith(("gpt-", "o1", "o3", "chatgpt-")):
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise ValueError(f"Model '{model_name}' requires env var 'OPENAI_API_KEY', but it is unset.")
        return {
            "base_url": "https://api.openai.com/v1",
            "api_key": key,
            "structured_output": "json_schema",
            "extra_body": {},
        }

    # Anthropic dynamic prefix
    if model_name.startswith("claude-"):
        key = os.getenv("ANTHROPIC_API_KEY")
        if not key:
            raise ValueError(f"Model '{model_name}' requires env var 'ANTHROPIC_API_KEY', but it is unset.")
        return {
            "base_url": "https://api.anthropic.com/v1",
            "api_key": key,
            "structured_output": "json_object",
            "extra_body": {},
        }

    # DeepSeek dynamic prefix
    if model_name.startswith("deepseek-"):
        key = os.getenv("DEEPSEEK_API_KEY")
        if not key:
            raise ValueError(f"Model '{model_name}' requires env var 'DEEPSEEK_API_KEY', but it is unset.")
        return {
            "base_url": "https://api.deepseek.com/v1",
            "api_key": key,
            "structured_output": "json_object",
            "extra_body": {},
        }

    # Google Gemini dynamic prefix
    if model_name.startswith("gemini-"):
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise ValueError(f"Model '{model_name}' requires env var 'GEMINI_API_KEY', but it is unset.")
        return {
            "base_url": "https://generativelanguage.googleapis.com/v1beta/openai",
            "api_key": key,
            "structured_output": "json_object",
            "extra_body": {},
        }

    # Default fallback: Treat as local Ollama model
    ollama_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1").rstrip("/")
    return {
        "base_url": ollama_url,
        "api_key": None,
        "structured_output": "json_schema",
        "extra_body": {"num_ctx": 32768},
    }
