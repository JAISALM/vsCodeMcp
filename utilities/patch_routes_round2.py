# Patch round 2 (author test feedback 2026-12-05):
# 1) A master: ref -> jaialV3.png, part_prompts.other = lean body (author words),
#    style widget -> 'photo' (author's pick).
# 2) A floral variant (author-named): floral beach shirt + loose trousers via
#    part_prompts.upper_clothing / lower_body.
# 3) B: ref -> jaialV3.png (node 6 image widget).
# 4) C: ref -> jaialV3.png, generator 8 steps/cfg3 -> 25 steps/cfg 1 (our proven
#    Qwen 2.1 rig - the blur cause was under-stepping), beard added to prompt
#    (factual: jaialV3 shows a trimmed short beard).
import json, copy

SHEETS = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets"
LEAN = "lean slim build, narrow shoulders, flat midsection, long lean limbs - not bulky, not muscular"

# ---------- A master ----------
a = json.load(open(SHEETS + r"\A_J3Designer_JAISAL.json", encoding="utf-8"))
for n in a["nodes"]:
    if n["type"] == "LoadImage":
        n["widgets_values"] = ["jaialV3.png", "image"]
    elif n["type"] == "MiniMaxH3ImageCharacterSheetDesigner":
        w = n["widgets_values"]
        state = json.loads(w[0])
        state["part_prompts"] = {"other": LEAN}
        w[0] = json.dumps(state, ensure_ascii=True, separators=(",", ":"))
        w[2] = "photo"
        if isinstance(n.get("widgets_values_named"), dict):
            n["widgets_values_named"]["state_json"] = w[0]
            n["widgets_values_named"]["style"] = "photo"
    elif n["id"] == 109:  # subgraph instance: sync UNET display widget to the flat name
        if n["widgets_values"] and str(n["widgets_values"][3]).startswith("minimax\\"):
            n["widgets_values"][3] = "minimax_h3_image_pruned_int8_convrot.safetensors"
json.dump(a, open(SHEETS + r"\A_J3Designer_JAISAL.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("A master patched")

# ---------- A floral variant ----------
af = copy.deepcopy(a)
for n in af["nodes"]:
    if n["type"] == "MiniMaxH3ImageCharacterSheetDesigner":
        w = n["widgets_values"]
        state = json.loads(w[0])
        state["part_prompts"] = {
            "other": LEAN,
            "upper_clothing": "floral beach shirt, light breathable summer fabric, tropical floral print, short sleeves, relaxed fit",
            "lower_body": "loose straight trousers",
        }
        w[0] = json.dumps(state, ensure_ascii=True, separators=(",", ":"))
    elif n["type"] == "SaveImage":
        n["widgets_values"] = ["charsheet/A_J3_JAISAL_floral"]
json.dump(af, open(SHEETS + r"\A_J3Designer_JAISAL_floral.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("A floral variant written:", SHEETS + r"\A_J3Designer_JAISAL_floral.json")

# ---------- B ----------
b = json.load(open(SHEETS + r"\B_AusBoss_JAISAL.json", encoding="utf-8-sig"))
for n in b["nodes"]:
    if n["type"] == "AUSBOSS_NODES_ImageCropRotatePad":
        w = n["widgets_values"]
        if isinstance(w, dict):
            w["image"] = "jaialV3.png"
json.dump(b, open(SHEETS + r"\B_AusBoss_JAISAL.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("B patched (ref -> jaialV3.png)")

# ---------- C ----------
c = json.load(open(SHEETS + r"\C_CCS_JAISAL.json", encoding="utf-8-sig"))
for n in c["nodes"]:
    if n["type"] == "LoadImage":
        n["widgets_values"] = ["jaialV3.png", "image"]
    elif n["type"] == "AICG3D_CardSettingsFive":
        n["widgets_values"][1] = (
            "原创印度男性角色，26岁，黑色波浪中长发，修剪过的短胡茬，清瘦身材，"
            "穿纯黑色T恤和深色长裤，写实电影级，五官清晰。"
        )
    elif n["type"] == "AICG3D_CharacterCardGeneratorSingle":
        n["widgets_values"] = [42, 25, 1.0, "euler", "simple"]  # proven Qwen 2.1 rig
json.dump(c, open(SHEETS + r"\C_CCS_JAISAL.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("C patched (ref -> jaialV3.png, 25 steps cfg 1)")
