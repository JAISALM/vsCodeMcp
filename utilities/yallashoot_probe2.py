# YallaShoot structure probe (inline-quoting-safe)
import requests
import urllib3
import re

urllib3.disable_warnings()
H = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
    )
}
r = requests.get(
    "https://www.yallashoot.com/type/English%20Premier%20League",
    verify=False,
    timeout=25,
    headers=H,
)
i = r.text.find("Arsenal")
ctx = r.text[max(0, i - 500):i + 500].replace("\n", " ")
print("CTX:", ctx[:1000])
alllinks = list(set(re.findall(r'href=["\']([^"\']+)', r.text)))
print("TOTAL LINKS:", len(alllinks))
for l in sorted(alllinks)[:50]:
    print("   ", l[:140])
