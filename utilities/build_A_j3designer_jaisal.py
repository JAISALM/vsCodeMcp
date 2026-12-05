# Build A route: H3-Character-Sheet-Designer (MiniMax H3 Image) for Jaisal.
# Source: bundled workflow from the pack (author's graph, v1.5.4).
# Changes: character ref -> jaisal_portrait_HD.png, part-ref loaders removed
# (inputs are optional), state -> bare hands / worn clothing / shod feet /
# 5 views / high res, UNET filename -> our flat diffusion_models path,
# SaveImage added (prefix charsheet/A_J3_JAISAL).
import json, copy

SRC = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\H3-Character-Sheet-Designer\workflows\MiniMax H3 Image Character Sheet Designer.json"
OUT = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\A_J3Designer_JAISAL.json"

j = json.load(open(SRC, encoding="utf-8"))
assert isinstance(j["version"], float), "version must stay numeric 0.4"

# 1. character reference = our approved Jaisal portrait
for n in j["nodes"]:
    if n["type"] == "LoadImage" and n["id"] == 4:
        n["widgets_values"] = ["jaisal_portrait_HD.png", "image"]

# 2. remove the three part-ref LoadImages + their links
drop_ids = {46, 47, 49}
drop_links = {256, 257, 258}
j["nodes"] = [n for n in j["nodes"] if n["id"] not in drop_ids]
j["links"] = [l for l in j["links"] if l[0] not in drop_links]

# 3. designer node: unhook ref slots + new state blob
STATE = {
    "hand_state": "bare",
    "clothing_mode": "worn",
    "clothing_type": "reference",
    "footwear_state": "shod",
    "schema_version": 3,
    "views": ["face_front", "face_left", "body_front", "body_left", "body_back"],
    "size": {"mode": "auto", "body_height": 1120, "manual_width": 3168, "manual_height": 1280},
    "part_prompts": {},
    "resolution_profile": "high",
}
for n in j["nodes"]:
    if n["type"] == "MiniMaxH3ImageCharacterSheetDesigner":
        for inp in n.get("inputs", []):
            if inp["name"] in ("reference_image_1", "reference_image_2", "reference_image_3"):
                inp["link"] = None
        n["widgets_values"][0] = json.dumps(STATE, separators=(",", ":"))
        # keep widgets_values_named in sync if present
        named = n.get("widgets_values_named")
        if isinstance(named, dict):
            for k, v in list(named.items()):
                if isinstance(v, str) and v.startswith("{"):
                    named[k] = json.dumps(STATE, separators=(",", ":"))

# 4. UNET loader -> our flat file (no minimax\ subfolder prefix)
for s in j["definitions"]["subgraphs"]:
    for n in s["nodes"]:
        if n["type"] == "UNETLoader":
            n["widgets_values"][0] = "minimax_h3_image_pruned_int8_convrot.safetensors"
            if isinstance(n.get("widgets_values_named"), dict):
                n["widgets_values_named"]["unet_name"] = "minimax_h3_image_pruned_int8_convrot.safetensors"

# 5. add SaveImage from subgraph instance output slot 0 (decoded sheet)
save = {
    "id": 200, "type": "SaveImage", "pos": [1420, 120], "size": [340, 60],
    "flags": {}, "order": 99, "mode": 0,
    "inputs": [{"name": "images", "type": "IMAGE", "link": 300}],
    "outputs": [],
    "properties": {"Node name for S&R": "SaveImage"},
    "widgets_values": ["charsheet/A_J3_JAISAL"],
}
j["nodes"].append(save)
j["links"].append([300, 109, 0, 200, 0, "IMAGE"])
j["last_node_id"] = 200
j["last_link_id"] = 300

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(j, f, indent=2, ensure_ascii=False)
print("written:", OUT)
print("nodes:", len(j["nodes"]), "links:", len(j["links"]))
print("last_node_id:", j["last_node_id"], "last_link_id:", j["last_link_id"])
