#!/usr/bin/env python3
import json
import sys

src = r"D:\models\vsCodeMcp\data\storytelling_comments.json"
raw = open(src, "rb").read()
text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
d = json.loads(text)
n = 10
for k in d:
    rows = d[k].get("top", [])
    print("== THREAD", k, "top", len(rows))
    for r in rows[:n]:
        body = r["body"][:300].replace("\n", " ")
        print(f"  [{r['score']} | d{r['depth']} | {r['author']}]: {body}")
