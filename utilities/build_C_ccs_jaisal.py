# Build C route: CharacterCardStudio (Qwen 2.1, fiveref template) for Jaisal.
# Source: bundled workflow (pack author's graph, Qwen 2.1 five-card single-line).
# Changes: ref -> jaisal_portrait_HD.png, template -> fiveref (five-panel
# front/back), character prompt -> Jaisal spec (established char1), title,
# show_labels on, UNET filename -> our flat path, save prefix.
import json

SRC = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\ComfyUI-CharacterCardStudio\workflows\角色卡_五种卡版_单线工作流.json"
OUT = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\C_CCS_JAISAL.json"

j = json.load(open(SRC, encoding="utf-8-sig"))
assert isinstance(j["version"], float), "version must stay numeric 0.4"

CHAR_PROMPT = (
    "原创印度男性角色，26岁，黑色波浪中长发，清瘦身材，"
    "穿纯黑色T恤和深色长裤，写实电影级，五官清晰。"
)

for n in j["nodes"]:
    if n["type"] == "LoadImage":
        n["widgets_values"] = ["jaisal_portrait_HD.png", "image"]
    elif n["type"] == "AICG3D_CardSettingsFive":
        w = n["widgets_values"]
        w[0] = "fiveref | 五格·正反"
        w[1] = CHAR_PROMPT
        w[2] = "Jaisal"
        w[4] = True  # show panel labels
    elif n["type"] == "AICG3D_Qwen21ModelLoader":
        w = n["widgets_values"]
        w[0] = "qwen_image_2.1_bf16.safetensors"  # flat file, no qwen\ prefix
        for k in ("unet_name",):
            if isinstance(n.get("widgets_values_named"), dict) and k in n["widgets_values_named"]:
                n["widgets_values_named"][k] = "qwen_image_2.1_bf16.safetensors"
    elif n["type"] == "SaveImage":
        n["widgets_values"] = ["charsheet/C_CCS_JAISAL"]

# keep counters consistent
ids = [n["id"] for n in j["nodes"]]
link_ids = [l[0] for l in j["links"]]
j["last_node_id"] = max(ids)
j["last_link_id"] = max(link_ids)

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(j, f, indent=2, ensure_ascii=False)
print("written:", OUT)
print("nodes:", len(j["nodes"]), "links:", len(j["links"]),
      "last_node_id:", j["last_node_id"], "last_link_id:", j["last_link_id"])
