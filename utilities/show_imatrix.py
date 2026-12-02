#!/usr/bin/env python3
import json

src = r"D:\models\vsCodeMcp\data\imatrix_comments.json"
raw = open(src, "rb").read()
text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8-sig")
d = json.loads(text)
for k, v in d.items():
    rows = v.get("top", [])
    print("== THREAD", k, "top", len(rows))
    for r in rows[:12]:
        body = r["body"][:320].replace("\n", " ")
        print(f"  [{r['score']} | d{r['depth']} | {r['author']}]: {body}")
