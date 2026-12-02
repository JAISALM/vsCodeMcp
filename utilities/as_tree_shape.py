#!/usr/bin/env python3
"""Dump raw Arctic Shift comment tree structure (first 2000 chars)."""
import json
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/126.0.0.0 Safari/537.36"}
url = "https://arctic-shift.photon-reddit.com/api/comments/tree?link_id=1wvxl4n"
req = urllib.request.Request(url, headers=UA)
with urllib.request.urlopen(req, timeout=45) as r:
    body = r.read().decode("utf-8", "replace")
data = json.loads(body)
print("TOP KEYS:", list(data.keys()))
d = data.get("data")
print("data type:", type(d).__name__)
if isinstance(d, list) and d:
    print("len:", len(d))
    node = d[0]
    print("node0 keys:", list(node.keys()) if isinstance(node, dict) else repr(node)[:200])
    print("node0 sample:", json.dumps(node, ensure_ascii=False)[:1200])
    # look for a node with replies
    for node in d[:5]:
        if isinstance(node, dict):
            for k in ("replies", "children", "child_ids", "data"):
                if k in node:
                    v = node[k]
                    print(f"  node.{k} type={type(v).__name__}", (json.dumps(v, ensure_ascii=False)[:300] if not isinstance(v, list) or len(json.dumps(v)) < 300 else f"list len={len(v)}: {json.dumps(v[:2], ensure_ascii=False)[:280]}"))
elif isinstance(d, dict):
    print("data keys:", list(d.keys())[:20])
    print(json.dumps(d, ensure_ascii=False)[:1500])
