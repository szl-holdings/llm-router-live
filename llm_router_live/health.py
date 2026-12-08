"""Provider health probes. Honest by design: only report what was measured."""
from __future__ import annotations

import json
import urllib.request

OLLAMA_URL = "http://127.0.0.1:11434/api/tags"
HF_ROUTER_URL = "https://router.huggingface.co/v1/models"


def _probe(url: str, timeout: float) -> dict:
    """GET a provider endpoint. Returns measured status, never a claim."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            body = resp.read()
            return {"url": url, "ok": True, "status": resp.status, "bytes": len(body)}
    except Exception as exc:  # noqa: BLE001 - probe must report every failure mode
        return {"url": url, "ok": False, "error": f"{type(exc).__name__}: {exc}"[:200]}


def check_probes(ollama_url: str = OLLAMA_URL, hf_url: str = HF_ROUTER_URL,
                 timeout: float = 5.0) -> dict:
    """Probe the estate providers and return a measured snapshot."""
    return {
        "ollama_fleet": _probe(ollama_url, timeout),
        "hf_router": _probe(hf_url, timeout),
    }


def loaded_models(ollama_url: str = OLLAMA_URL, timeout: float = 5.0) -> list[str]:
    """Model names currently loaded on the ollama fleet, honest empty on failure."""
    snap = _probe(ollama_url, timeout)
    if not snap["ok"]:
        return []
    try:
        with urllib.request.urlopen(ollama_url, timeout=timeout) as resp:
            doc = json.loads(resp.read().decode("utf-8"))
        return sorted(str(m.get("name", "")) for m in doc.get("models", []) if m.get("name"))
    except Exception:
        return []
