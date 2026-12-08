#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""link2recipe — THE ONE-COMMAND "GIVE ME A LINK, GET THE RECIPE" TOOL (T927 deep-dive contract, STEP 3-iv, industrialized 2026-12-08).

Author pastes ONE link (HuggingFace model / X post / GitHub repo / Civitai model) and gets the full
download recipe: every artifact with exact file name, size, target models folder, copy-paste curl
(resume-safe), a size-verify line, and the after-step (restart / validate / queue — author, D192).

Usage:
  python link2recipe.py <url> [more urls...] [--models E:\\ComfyUI_windows_portable\\ComfyUI\\models] [--save]

  --models  base models dir (default: the MAIN tree per AGENTS.md)
  --save    also write docs/recipes/<date>_<slug>.md

Supported link types (auto-detected):
  * huggingface.co/<org>/<repo>       -> repo tree (files+sizes) + README hints; HF folder names
                                         (diffusion_models/text_encoders/vae/loras/model_patches/controlnet)
                                         are honored as the target folder; else name heuristics
  * github.com/<owner>/<repo>         -> node-pack detection (__init__.py + comfy markers) -> clone recipe
  * x.com / twitter.com / fxtwitter   -> fxtwitter API (post + replies) -> extract linked
                                         HF/GitHub/Civitai links and recurse ONE hop
  * civitai.com/models/<id>           -> civitai API (files + base model) -> download recipe

Zero third-party deps (urllib only). Stdout = the recipe. Exit 0 = at least one recipe produced.
"""
import json
import os
import re
import sys
import datetime
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 link2recipe/1.0"}
DEFAULT_MODELS = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models"  # LIVE tree (D281 — the :8188 server reads here)
MB = 1024 * 1024
SEEN = set()
DEPTH = 0


def get(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def get_json(url, timeout=40):
    return json.loads(get(url, timeout))


def mb(n):
    return f"{n / MB:,.0f} MB" if n < 1024 * MB else f"{n / MB / 1024:.2f} GB"


# ---------------------------------------------------------------- HF -----
HF_FOLDER_HINTS = ("diffusion_models", "unet", "loras", "lora", "text_encoders", "clip", "vae",
                   "controlnet", "upscale_models", "clip_vision", "model_patches", "embeddings",
                   "sapiens2", "checkpoints", "diffusion")

def classify(name, repo_path=""):
    p = repo_path.lower()
    for hint in HF_FOLDER_HINTS:
        if hint in p:
            return {"unet": "diffusion_models", "lora": "loras"}.get(hint, hint)
    n = name.lower()
    if "lora" in n:
        return "loras"
    if "vae" in n:
        return "vae"
    if any(k in n for k in ("clip", "text_encoder", "ling_mini", "t5", "umt5", "qwen3vl", "gemma", "vl")):
        return "text_encoders"
    if "controlnet" in n:
        return "controlnet"
    if "patch" in n:
        return "model_patches"
    if n.endswith(".gguf"):
        return "text_encoders"
    return "diffusion_models"


def hf_recipe(url, models, out):
    m = re.search(r"huggingface\.co/([^/]+)/([^/?#]+)", url)
    if not m:
        return False
    org, repo = m.group(1), m.group(2)
    if org in ("api",) or repo in ("api",):
        return False
    try:
        tree = get_json(f"https://huggingface.co/api/models/{org}/{repo}/tree/main")
    except Exception as e:
        try:
            tree = get_json(f"https://huggingface.co/api/datasets/{org}/{repo}/tree/main")
        except Exception:
            out.append(f"  !! HF {org}/{repo}: tree unreadable ({e}) — open in browser to list files")
            return True
    readme = ""
    try:
        readme = get(f"https://huggingface.co/{org}/{repo}/raw/main/README.md", 20)[:20000]
    except Exception:
        pass
    base = ""
    fm = re.search(r"^base_model:\s*(.+)$", readme, re.M)
    if fm:
        base = fm.group(1).strip()
    files = [t for t in tree if t.get("type") == "file" and t.get("size", 0) > 0]
    big = [f for f in files if f["size"] > 10 * MB and not f["path"].startswith((".git", "assets", "test"))]
    out.append(f"TYPE: HuggingFace repo — {org}/{repo}")
    if base:
        out.append(f"BASE MODEL: {base}")
    if not big:
        out.append(f"  (no files > 10 MB in repo root — small repo: {len(files)} files)")
        return True
    out.append(f"ARTIFACTS ({len(big)} files > 10 MB):")
    cmds = []
    for i, f in enumerate(big, 1):
        folder = classify(os.path.basename(f["path"]), f["path"])
        target = os.path.join(models, folder, os.path.basename(f["path"]))
        dl = f"https://huggingface.co/{org}/{repo}/resolve/main/{f['path']}"
        out.append(f"  {i}. {os.path.basename(f['path'])} — {mb(f['size'])}  ->  {folder}\\")
        cmds.append((target, dl, f["size"]))
    out.append("COMMAND (curl — resume-safe; run in any PowerShell):")
    for target, dl, size in cmds:
        out.append(f'  curl.exe -L -C - -o "{target}" "{dl}"')
    out.append("VERIFY (must equal the sizes above):")
    for target, dl, size in cmds:
        out.append(f'  (Get-Item "{target}").Length    # expect {size}')
    out.append("AFTER:  if it is a node pack -> restart ComfyUI (author) · then validate the workflow · then Queue (D192)")
    return True


# ---------------------------------------------------------------- GH -----
def gh_recipe(url, models, out):
    m = re.search(r"github\.com/([^/]+)/([^/?#]+)", url)
    if not m:
        return False
    owner, repo = m.group(1), m.group(2)
    try:
        meta = get_json(f"https://api.github.com/repos/{owner}/{repo}")
    except Exception as e:
        out.append(f"  !! GitHub {owner}/{repo}: {e}")
        return True
    out.append(f"TYPE: GitHub repo — {owner}/{repo}  ({meta.get('description', '')})  [{meta.get('language', '?')}]")
    try:
        tree = get_json(f"https://api.github.com/repos/{owner}/{repo}/git/trees/{meta.get('default_branch', 'main')}?recursive=1")
        paths = [t["path"] for t in tree.get("tree", []) if t.get("type") == "blob"]
    except Exception as e:
        paths, e = [], None
        out.append(f"  !! tree: {e}")
    pack_dirs = sorted({os.path.dirname(p) for p in paths
                        if (os.path.basename(p) == "__init__.py" and p.count("/") >= 0)
                        and not p.startswith(("app/", "tests/", "web/"))})
    reqs = [p for p in paths if os.path.basename(p) == "requirements.txt" and p.count("/") <= 1]
    has_comfy = any(("comfy" in p.lower() or "comfyui" in p.lower()) for p in paths)
    if has_comfy or pack_dirs:
        out.append(f"COMFYUI NODE PACK: yes (pack dirs: {', '.join(pack_dirs[:6]) or 'root'} · requirements: {reqs[:3]})")
        out.append(f"COMMAND:")
        out.append(f'  git clone https://github.com/{owner}/{repo}.git "E:\\comfyUi_latest\\ComfyUI_windows_portable\\ComfyUI\\custom_nodes\\{repo}"')
        if reqs:
            out.append(f'  & "E:\\comfyUi_latest\\ComfyUI_windows_portable\\python_embeded\\python.exe" -m pip install -r "<custom_nodes>\\{repo}\\{os.path.basename(reqs[0]) if os.path.dirname(reqs[0]) else reqs[0]}"')
        out.append(f"AFTER:  restart ComfyUI (author) — new packs load only at startup")
    else:
        out.append(f"COMFYUI NODE PACK: not detected (app/tooling repo — check its docs for the node pack it installs)")
    return True


# ------------------------------------------------------------------ X ----
def x_recipe(url, models, out):
    global DEPTH
    m = re.search(r"status/(\d+)", url)
    if not m:
        return False
    tid = m.group(1)
    try:
        data = get_json(f"https://api.fxtwitter.com/i/status/{tid}")
    except Exception as e:
        out.append(f"  !! X {tid}: fxtwitter failed ({e})")
        return True
    code = data.get("code")
    tw = data.get("tweet")
    if not isinstance(tw, dict):
        out.append(f"  !! X {tid}: no tweet in fxtwitter response (code={code!r} msg={data.get('message', '')!r})")
        return True
    if isinstance(code, int) and code != 200:
        out.append(f"  !! X {tid}: fxtwitter HTTP {code} {data.get('message', '')}")
    author = (tw.get("author") or {}).get("screen_name", "?")
    out.append(f"TYPE: X post — @{author} · {tw.get('created_at', '?')}")
    raw = tw.get("text")
    if not isinstance(raw, str):
        alt = tw.get("raw_text")
        raw = alt if isinstance(alt, str) else (json.dumps(raw, ensure_ascii=False) if raw else "")
    text = raw[:400]
    out.append(f"POST: {text}")
    found = []
    def scan(t):
        if not isinstance(t, str):
            t = json.dumps(t, ensure_ascii=False) if t else ""
        for u in re.findall(r"https?://[^\s\"'<>)\]]+", t or ""):
            u = u.rstrip(".,;")
            if u not in found and not any(u.startswith(s) for s in found):
                found.append(u)
    scan(text)
    replies = tw.get("replies")
    if isinstance(replies, list):
        for r in replies[:10]:
            if isinstance(r, dict):
                scan(r.get("text"))
    interesting = [u for u in found if re.search(r"(huggingface\.co|github\.com|civitai\.com|pastebin|comfy)", u, re.I)]
    out.append(f"LINKS IN POST+REPLIES: {len(found)} · actionable: {len(interesting)}")
    ok = True
    if DEPTH < 1 and interesting:
        out.append("RECURSING (one hop):")
        for u in interesting[:6]:
            if u in SEEN:
                continue
            SEEN.add(u)
            DEPTH += 1
            try:
                if "huggingface.co" in u:
                    ok = hf_recipe(u, models, out) and ok
                elif "github.com" in u:
                    ok = gh_recipe(u, models, out) and ok
                elif "civitai.com" in u:
                    ok = civ_recipe(u, models, out) and ok
                else:
                    out.append(f"  (skipped, no extractor: {u})")
            finally:
                DEPTH -= 1
    return True


# ------------------------------------------------------------ Civitai ----
def civ_recipe(url, models, out):
    m = re.search(r"civitai\.com/models/(\d+)", url)
    if not m:
        return False
    mid = m.group(1)
    try:
        data = get_json(f"https://civitai.com/api/v1/models/{mid}")
    except Exception as e:
        out.append(f"  !! Civitai model {mid}: API failed ({e}) — open {url} in browser, read the files tab")
        return True
    name = data.get("name", mid)
    base = (data.get("modelVersion") or {}).get("baseModel") or (data.get("stats") or {}).get("baseModel") or "?"
    out.append(f"TYPE: Civitai model — {name} (base: {base})")
    files = (data.get("modelVersion") or {}).get("files") or []
    if not files:
        out.append("  (no files in API response — files tab in browser)")
        return True
    cmds = []
    for i, f in enumerate(files, 1):
        fname = f.get("name", f"file{i}")
        size = f.get("size") or 0
        folder = classify(fname)
        target = os.path.join(models, folder, fname)
        dl = f"https://civitai.com/api/download/{f.get('id', '')}"
        out.append(f"  {i}. {fname} — {mb(size) if size else '?'}  ->  {folder}\\")
        cmds.append((target, dl, size))
    out.append("COMMAND (curl):")
    for target, dl, size in cmds:
        out.append(f'  curl.exe -L -C - -o "{target}" "{dl}"')
    return True


# ---------------------------------------------------------------- main ---
def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    models = DEFAULT_MODELS
    save = False
    for a in sys.argv[1:]:
        if a.startswith("--models"):
            idx = sys.argv.index(a)
            if idx + 1 < len(sys.argv):
                models = sys.argv[idx + 1]
        if a == "--save":
            save = True
    if not args:
        print(__doc__)
        return 1
    out = []
    rc = 0
    for url in args:
        url = url.strip()
        if url in SEEN:
            continue
        SEEN.add(url)
        out.append("=" * 78)
        out.append(f"LINK: {url}")
        ok = False
        try:
            if re.search(r"(x\.com|twitter\.com|fxtwitter)", url, re.I):
                ok = x_recipe(url, models, out)
            elif "huggingface.co" in url:
                ok = hf_recipe(url, models, out)
            elif "github.com" in url:
                ok = gh_recipe(url, models, out)
            elif "civitai.com" in url:
                ok = civ_recipe(url, models, out)
            else:
                out.append("  (no extractor for this host — fetch the page, find the HF/GitHub/Civitai link, re-run)")
                ok = True
        except Exception as e:
            out.append(f"  !! extractor crashed: {e!r}")
        if not ok:
            rc = 2
    recipe = "\n".join(out)
    print(recipe)
    if save:
        slug = re.sub(r"[^a-z0-9]+", "_", url.lower())[:60].strip("_")
        day = datetime.date.today().isoformat()
        d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "recipes")
        os.makedirs(d, exist_ok=True)
        p = os.path.join(d, f"{day}_{slug}.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write(f"# Recipe {day}\n\nSource: {url}\n\n```\n{recipe}\n```\n")
        print(f"\nSAVED: {p}")
    return rc


if __name__ == "__main__":
    sys.exit(main())
