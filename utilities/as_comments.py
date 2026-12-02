#!/usr/bin/env python3
"""Fetch Arctic Shift comment trees for thread ids.

Usage: python as_comments.py <post_id> [<post_id2> ...]
"""
import json
import sys
import time
import urllib.error
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}
BASE = "https://arctic-shift.photon-reddit.com"


def http(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=45) as r:
        return r.status, r.read().decode("utf-8", "replace")


def tree_for(pid):
    url = f"{BASE}/api/comments/tree?link_id={pid}"
    for t in range(3):
        try:
            st, body = http(url)
            return json.loads(body)
        except urllib.error.HTTPError as e:
            msg = e.read().decode("utf-8", "replace")[:150]
            if e.code in (422, 429) and t < 2:
                time.sleep(10)
                continue
            return {"error": f"HTTP {e.code}: {msg}"}
        except Exception as e:
            if t < 2:
                time.sleep(8)
                continue
            return {"error": f"{type(e).__name__}: {e}"}
    return {"error": "retries exhausted"}


def field(node, key, default=None):
    if not isinstance(node, dict):
        return default
    if key in node:
        return node[key]
    d = node.get("data")
    if isinstance(d, dict) and key in d:
        return d[key]
    return default


def walk(node, out, depth=0, max_depth=4):
    body = (field(node, "body") or "").strip()
    if body and body != "[deleted]":
        out.append({
            "author": field(node, "author"),
            "score": field(node, "score", 0),
            "depth": depth,
            "body": body[:1500],
        })
    replies = field(node, "replies")
    kids = []
    if isinstance(replies, dict):
        kids = (replies.get("data") or {}).get("children") or []
    elif isinstance(replies, list):
        kids = replies
    for ch in kids:
        if depth < max_depth:
            walk(ch, out, depth + 1, max_depth)


def main():
    ids = sys.argv[1:]
    result = {}
    for pid in ids:
        print(f"=== TREE {pid}", file=sys.stderr)
        data = tree_for(pid)
        if "error" in data:
            result[pid] = data
            continue
        rows = data.get("data") or []
        flat = []
        for top in rows:
            walk(top, flat)
        # sort by score desc, keep top 25 by score with bodies
        flat.sort(key=lambda r: -(r.get("score") or 0))
        result[pid] = {
            "top_level": len(rows),
            "total_flat": len(flat),
            "top": flat[:25],
        }
        print(f"    {len(rows)} top-level, {len(flat)} flattened", file=sys.stderr)
        time.sleep(6)
    print(json.dumps(result, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
