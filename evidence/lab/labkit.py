# Shared pieces of the lab scripts: the messy file of a seed, and one chat request straight to Ollama on
# localhost:11434 with the referee's own message and max_tokens (temperature 0.1), keeping the largest
# total_tokens seen in MAXTOK[0]. Import after the kit root is on sys.path.
import random, time
import httpx
from fightnight.corrupt import make_golden, corrupt
from fightnight.otari import ChatResult

MAXTOK = [0]


def messy(seed: int):
    """Golden and messy rows for a seed, as a fight with ROWS=50 and preset medium makes them."""
    g = make_golden(50, random.Random(seed))
    return g, corrupt(g, random.Random(seed + 1), "medium")


def chat(model, messages, max_tokens):
    t0 = time.perf_counter()
    r = httpx.post("http://localhost:11434/v1/chat/completions", json={"model": model.split(":", 1)[1], "messages": messages, "max_tokens": max_tokens, "temperature": 0.1}, timeout=120).json()
    u = r.get("usage") or {}
    MAXTOK[0] = max(MAXTOK[0], u.get("total_tokens", 0))
    return ChatResult(r["choices"][0]["message"]["content"] or "", u.get("prompt_tokens", 0), u.get("completion_tokens", 0), time.perf_counter() - t0, None, "ollama", model)
