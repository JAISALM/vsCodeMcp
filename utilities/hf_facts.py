#!/usr/bin/env python3
"""Hugging Face API: resolve candidate models — base, size, GGUF, downloads.

Usage: python hf_facts.py "candidate1" "candidate2" ...
For each: searches models, lists top repos, fetches metadata for the best
match, and checks GGUF variants (search + filter=gguf + repo files).
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}
BASE = "https://huggingface.co/api"


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def search(name, filt=None, limit=8):
    url = f"{BASE}/models?search={urllib.parse.quote(name)}&limit={limit}&sort=downloads&direction=-1"
    if filt:
        url += f"&filter={filt}"
    try:
        return get(url)
    except urllib.error.HTTPError as e:
        return [{"error": f"HTTP {e.code}"}]
    except Exception as e:
        return [{"error": f"{type(e).__name__}: {e}"}]


def repo_meta(repo):
    try:
        m = get(f"{BASE}/models/{repo}")
        return {
            "id": m.get("id"),
            "base_models": m.get("base_models"),
            "tags": m.get("tags"),
            "safetensors": m.get("safetensors"),
            "downloads": m.get("downloads"),
            "likes": m.get("likes"),
            "createdAt": m.get("createdAt"),
            "lastModified": m.get("lastModified"),
            "gguf": "gguf" in (m.get("tags") or []),
        }
    except Exception as e:
        return {"error": str(e)[:120]}


def repo_has_gguf_files(repo):
    try:
        files = get(f"{BASE}/models/{repo}/tree/main")
        names = [f.get("path", "") for f in files if isinstance(f, dict)]
        return any(n.endswith(".gguf") for n in names)
    except Exception:
        return False


def main():
    cands = sys.argv[1:]
    out = {}
    for c in cands:
        print(f"=== {c}", file=sys.stderr)
        rows = []
        for r in search(c)[:6]:
            if r.get("error"):
                rows.append(r)
                continue
            rows.append({
                "id": r.get("id"),
                "downloads": r.get("downloads"),
                "likes": r.get("likes"),
                "gguf": "gguf" in (r.get("tags") or []),
                "lastModified": r.get("lastModified"),
            })
        gguf_rows = []
        for r in search(c, filt="gguf")[:4]:
            if r.get("error"):
                gguf_rows.append(r)
            else:
                gguf_rows.append({"id": r.get("id"), "downloads": r.get("downloads"), "likes": r.get("likes"), "gguf": True})
        # best match: first non-error row with a reasonable id
        best = None
        for r in search(c)[:4]:
            if not r.get("error") and r.get("id"):
                best = r["id"]
                break
        meta = repo_meta(best) if best else None
        out[c] = {"matches": rows, "gguf_matches": gguf_rows, "best": best, "best_meta": meta}
        time.sleep(1.5)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
