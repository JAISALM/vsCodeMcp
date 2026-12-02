# Football full-match source probes (pirate tier) — Footballia + YallaShoot + FullMatchHD clones.
# Usage: python football_probe_sources.py "Arsenal Manchester City"
import requests
import urllib3
import re
import sys

urllib3.disable_warnings()
H = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

query = sys.argv[1] if len(sys.argv) > 1 else "Arsenal Manchester City"


def probe_footballia(q):
    tag = "[footballia]"
    try:
        r = requests.get("https://www.footballia.net/", verify=False, timeout=20, headers=H)
        print(tag, "home", r.status_code, "len", len(r.text))
        m = re.search(r'<form[^>]*action=["\']([^"\']+)["\'][^>]*>', r.text, re.I)
        if m:
            print(tag, "form action:", m.group(1))
        hits = re.findall(r'href="([^"]+)"', r.text)
        home_hits = [l for l in hits if re.search(r"arsenal|manchester", l, re.I)]
        print(tag, "home hits:", home_hits[:10])
        qplus = q.replace(" ", "+")
        for u in (
            f"https://www.footballia.net/search/?q={qplus}",
            f"https://www.footballia.net/search?q={qplus}",
            f"https://www.footballia.net/s/{qplus}",
        ):
            try:
                r2 = requests.get(u, verify=False, timeout=20, headers=H)
                links = re.findall(r'href="([^"]+)"[^>]*>([^<]{4,90})<', r2.text)
                good = [
                    (h, t.strip())
                    for h, t in links
                    if re.search(r"arsenal|manchester|city", h + " " + t, re.I)
                ]
                print(tag, "search", u, "->", r2.status_code, "candidates", len(good))
                for h, t in good[:10]:
                    print("   ", t[:70], "|", h[:110])
            except Exception as e:
                print(tag, "search fail", u, type(e).__name__)
    except Exception as e:
        print(tag, "ERR", type(e).__name__, str(e)[:150])


def probe_yallashoot(q):
    tag = "[yallashoot]"
    try:
        r = requests.get("https://www.yallashoot.com/", timeout=20, headers=H)
        print(tag, "home", r.status_code, "len", len(r.text))
        hits = re.findall(r'href="([^"]+)"', r.text)
        home_hits = [l for l in hits if re.search(r"arsenal|manchester|premier|england", l, re.I)]
        print(tag, "home hits:", home_hits[:10])
    except Exception as e:
        print(tag, "ERR", type(e).__name__, str(e)[:150])


def probe_fmhclones(q):
    tag = "[fullmatchhd-clones]"
    for dom in (
        "https://fullmatchhd.xyz",
        "https://www.fullmatchhd.xyz",
        "https://fullmatchhd.live",
        "https://fullmatchhd1.com",
        "https://fullmatchhd2.com",
        "https://www.fullmatchhd.org",
    ):
        try:
            r = requests.get(dom, verify=False, timeout=12, headers=H)
            print(tag, dom, "->", r.status_code, "len", len(r.text))
        except Exception as e:
            print(tag, dom, "-> FAIL", type(e).__name__)


probe_footballia(query)
probe_yallashoot(query)
probe_fmhclones(query)
