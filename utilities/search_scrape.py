#!/usr/bin/env python3
"""Search-scrape helper: DuckDuckGo HTML -> Bing -> Brave, extract SERP results.

Usage:
  python search_scrape.py "query one" ["query two" ...]

Prints JSON: {query: [{title, url, snippet}, ...]}
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request

UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)


def http_get(url, headers=None, timeout=25):
    h = {"User-Agent": UA, "Accept-Language": "en-US,en;q=0.9"}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = s.replace("&amp;", "&").replace("&#x27;", "'").replace("&quot;", '"')
    s = s.replace("&lt;", "<").replace("&gt;", ">").replace("&#39;", "'")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def ddg_search(query, n=15):
    url = "https://html.duckduckgo.com/html/?" + urllib.parse.urlencode({"q": query})
    html = http_get(url, headers={"Referer": "https://duckduckgo.com/"})
    results = []
    # result blocks: <a rel="nofollow" class="result__a" href="...">TITLE</a> ... class="result__snippet"
    blocks = re.findall(
        r'<a[^>]*class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>.*?'
        r'(?:<a[^>]*class="result__snippet"[^>]*>(.*?)</a>)?',
        html, re.S,
    )
    for href, title, snip in blocks[:n]:
        href = clean(href)
        # ddg redirect: //duckduckgo.com/l/?uddg=<encoded>
        m = re.search(r"uddg=([^&]+)", href)
        if m:
            href = urllib.parse.unquote(m.group(1))
        results.append({"title": clean(title), "url": href, "snippet": clean(snip)[:400]})
    return results


def bing_search(query, n=15):
    url = "https://www.bing.com/search?" + urllib.parse.urlencode({"q": query, "count": "30", "setlang": "en"})
    html = http_get(url, headers={"Referer": "https://www.bing.com/"})
    results = []
    blocks = re.findall(r'<li class="b_algo".*?<h2><a[^>]*href="([^"]+)"[^>]*>(.*?)</a>.*?</h2>(.*?)</li>', html, re.S)
    for href, title, rest in blocks[:n]:
        snip_m = re.search(r'<p[^>]*>(.*?)</p>', rest, re.S)
        results.append({
            "title": clean(title),
            "url": clean(href),
            "snippet": clean(snip_m.group(1))[:400] if snip_m else "",
        })
    return results


def brave_search(query, n=15):
    url = "https://search.brave.com/search?" + urllib.parse.urlencode({"q": query, "source": "web"})
    html = http_get(url)
    results = []
    blocks = re.findall(r'<a[^>]*class="[^"]*heading[^"]*"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.S)
    for href, title in blocks[:n]:
        results.append({"title": clean(title), "url": clean(href), "snippet": ""})
    return results


def main():
    queries = sys.argv[1:] or ["test"]
    out = {}
    for q in queries:
        got = []
        last_err = None
        for name, fn in (("duckduckgo", ddg_search), ("bing", bing_search), ("brave", brave_search)):
            try:
                got = fn(q)
                if got:
                    break
            except Exception as e:
                last_err = f"{name}: {e}"
                time.sleep(1.5)
        out[q] = {"count": len(got), "error": last_err if not got else None, "results": got}
        print(f"[{len(got)}] {q} ({last_err or 'ok'})", file=sys.stderr)
        time.sleep(2.0)
    print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
