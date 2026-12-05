# Round-3 (author: "i dont know chinese, fix A,B,C"):
# 1) C pack node display names -> English (simple_nodes.py + nodes.py)
# 2) C pack template labels -> English (templates.py + web JS fallback)
# 3) C file: template combo value + character prompt + style -> English
# 4) B file: node 112 ("what the photo doesn't show") = lean build note
# fit_mode widget values stay Chinese on purpose (the code reads the literal
# values; the two options are explained in the reply).
import json

pkg = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\ComfyUI-CharacterCardStudio"
SHEETS = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets"
LEAN = "lean slim build, narrow shoulders, flat midsection, long lean limbs - not bulky, not muscular"

def patch_file(path, pairs):
    s = open(path, encoding="utf-8-sig").read()
    for old, new in pairs:
        if s.count(old) == 0:
            raise SystemExit(f"MATCH FAIL in {path}: {old!r} not found")
        s = s.replace(old, new)
    open(path, "w", encoding="utf-8").write(s)
    print("patched:", path.split("\\")[-1])

# ---------- 1) display names ----------
patch_file(pkg + r"\simple_nodes.py", [
    ('"1 角色/场景卡型设置 · 9种卡版"', '"1 Card/Scene Layout Settings · 9 layouts"'),
    ('"2 千问 Image 2.1 模型选择"', '"2 Qwen Image 2.1 Model Selector"'),
    ('"3 角色/场景逐格生成与排版 · 一键完成"', '"3 Per-Cell Generate + Layout · One-Click"'),
])
patch_file(pkg + r"\nodes.py", [
    ('"角色/场景卡工作台 · Qwen Image 2.1"', '"Character/Scene Card Workbench · Qwen Image 2.1"'),
    ('"一键角色/场景卡提示词 · Qwen Image 2.1"', '"One-Click Character/Scene Card Prompts · Qwen Image 2.1"'),
    ('"角色/场景卡自动切片 · 无需设置"', '"Character/Scene Card Auto-Splitter · No Setup"'),
])

# ---------- 2) template labels ----------
names = {
    "四格·偏立": "4-panel · big head + 3 bodies",
    "四格·双帧": "4-panel · 2x2 frames",
    "五格·正反": "5-panel · front & back",
    "六格·三视图": "6-panel · 3-view",
    "六格·主视觉": "6-panel · hero visual",
    "八格·表情谱": "8-panel · expressions",
    "十格·设定集": "10-panel · design set",
    "十四格·全图鉴": "14-panel · full catalog",
    "场景·360°环视": "Scene · 360-degree orbit",
}
for fname in ("templates.py", "web\\character_card_studio.js"):
    pairs = [('"%s"' % zh, '"%s"' % en) for zh, en in names.items()]
    patch_file(pkg + "\\" + fname, pairs)

# ---------- 3) C file ----------
c = json.load(open(SHEETS + r"\C_CCS_JAISAL.json", encoding="utf-8-sig"))
for n in c["nodes"]:
    if n["type"] == "AICG3D_CardSettingsFive":
        w = n["widgets_values"]
        assert w[0].startswith("fiveref |"), w[0]
        w[0] = "fiveref | 5-panel · front & back"
        w[1] = ("Original Indian male character, 26 years old, wavy black hair, trimmed short beard, "
                "slim build, wearing a plain black t-shirt and dark trousers, "
                "photorealistic cinematic look, clear facial features.")
        w[3] = "Cinematic character sheet, clean background, soft studio light, professional character asset"
json.dump(c, open(SHEETS + r"\C_CCS_JAISAL.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("patched: C_CCS_JAISAL.json")

# ---------- 4) B file: prefill the 'what the photo doesn't show' text ----------
b = json.load(open(SHEETS + r"\B_AusBoss_JAISAL.json", encoding="utf-8"))
hit = False
for n in b["nodes"]:
    if n["id"] == 112:
        assert n["type"].startswith("AUSBOSS_NODES_Text"), n["type"]
        n["widgets_values"] = [LEAN]
        hit = True
assert hit, "node 112 not found"
json.dump(b, open(SHEETS + r"\B_AusBoss_JAISAL.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("patched: B_AusBoss_JAISAL.json (node 112 = lean build)")
