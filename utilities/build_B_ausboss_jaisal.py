# Build B route: AusBoss MiniMax H3 Character Sheet v1.2 for Jaisal.
# Source: Civitai 3022612 v1.2 (pack author's graph, 40 nodes).
# Changes: reference -> jaisal_portrait_HD.png, save prefix -> charsheet/B_AUSBOSS_JAISAL,
# SeedVR2 DiT slot -> our 7B Sharp FP16 (zero-download variant, proven on this 5090),
# SeedVR2 VAE -> seedvr2_ema_vae_fp16.safetensors (copy of our SEEDVR2\ema_vae_fp16).
# H3 chain (CLIP/VAE/UNET) already matches our local files.
import json

SRC = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\_src_B_AusBoss_v1.2.json"
OUT = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\B_AusBoss_JAISAL.json"

j = json.load(open(SRC, encoding="utf-8-sig"))
assert isinstance(j["version"], float), "version must stay numeric 0.4"

for n in j["nodes"]:
    t = n.get("type")
    if t == "AUSBOSS_NODES_ImageCropRotatePad":
        w = n["widgets_values"]
        if isinstance(w, dict):
            w["image"] = "jaisal_portrait_HD.png"
    elif t == "AUSBOSS_NODES_SaveImage":
        w = n["widgets_values"]
        if isinstance(w, dict):
            w["filename_prefix"] = "charsheet/B_AUSBOSS_JAISAL"
    elif t == "UNETLoader":
        if n.get("widgets_values", [None])[0] == "seedvr2_3b_int8_convrot.safetensors":
            n["widgets_values"][0] = "seedvr2_ema_7b_sharp_fp16.safetensors"
            if isinstance(n.get("widgets_values_named"), dict):
                n["widgets_values_named"]["unet_name"] = "seedvr2_ema_7b_sharp_fp16.safetensors"
    elif t == "VAELoader":
        if n.get("widgets_values", [None])[0] == "seedvr2_ema_vae_fp16.safetensors":
            pass  # already the target name; file gets copied into vae/ by the setup step
        elif n.get("widgets_values", [None])[0] == "minimax_h3_video_vae_fp16.safetensors":
            pass  # already the target name; file gets copied into vae/ by the setup step

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(j, f, indent=2, ensure_ascii=False)
print("written:", OUT)
print("nodes:", len(j["nodes"]), "links:", len(j["links"]))
print("last_node_id:", j["last_node_id"], "last_link_id:", j["last_link_id"])
