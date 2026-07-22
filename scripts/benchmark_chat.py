from __future__ import annotations

import argparse
import json
import os
import time
import urllib.error
import urllib.request


def load_dotenv(path: str = ".env") -> None:
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


def run_once(prompt: str) -> dict[str, object]:
    base_url = os.environ.get("OPENAI_BASE_URL", "https://your-gateway.com/v1").rstrip("/")
    api_key = os.environ.get("OPENAI_API_KEY", "sk-example-xxx")
    model = os.environ.get("OPENAI_MODEL", "example-model")
    url = f"{base_url}/chat/completions"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0,
    }
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )

    started = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            response.read()
            latency_ms = round((time.perf_counter() - started) * 1000)
            return {
                "ok": True,
                "latency_ms": latency_ms,
                "status_code": response.status,
                "model": model,
            }
    except urllib.error.HTTPError as exc:
        latency_ms = round((time.perf_counter() - started) * 1000)
        return {
            "ok": False,
            "latency_ms": latency_ms,
            "status_code": exc.code,
            "model": model,
            "error_type": "http_error",
        }
    except Exception as exc:
        latency_ms = round((time.perf_counter() - started) * 1000)
        return {
            "ok": False,
            "latency_ms": latency_ms,
            "status_code": None,
            "model": model,
            "error_type": type(exc).__name__,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a small OpenAI-compatible gateway benchmark.")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--prompt", default="Reply with the word ok.")
    args = parser.parse_args()

    load_dotenv()
    for _ in range(max(1, args.runs)):
        print(json.dumps(run_once(args.prompt), separators=(",", ":")))


if __name__ == "__main__":
    main()
