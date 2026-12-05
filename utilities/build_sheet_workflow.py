r"""Build the Jaisal Cut CHARACTER MASTER SHEET panel workflow (5-panel turnaround).

Base = krea2_identity_edit.json (Krea2 Identity Edit v1.2, ref_boost 4.0, D023):
5 parallel identity-edit chains — FACE / FRONT / BACK / LEFT PROFILE / RIGHT PROFILE —
all sharing UNET / CLIP / VAE / LoRA chain / reference image. One queue run = 5 panel
images (sheet_{char}_{panel}_*.png in the ComfyUI output dir).

The PIL compositor (build_char_sheet.py) then assembles the 5 outputs into a
JoshDaws-style master sheet (title + 5 labeled panels + spec block + height ruler).
"--clean" variant of the compositor = no text at all (the H3 A/B test).

AUTHOR RUNS the generated workflow (D192). This script only BUILDS + self-checks.

Usage:
  python build_sheet_workflow.py --char char1
  python build_sheet_workflow.py --char char1 --ref krea2_char1_face_c_00001_.png
  python build_sheet_workflow.py --char char2

Output: <comfyui>\user\default\workflows\movies\identity\sheet_panels_<char>.json
"""
import argparse
import json
import os

OUT_DIR = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\identity"

CHARS = {
    "char1": dict(
        name="Jaisal",
        ref="krea2_char1_face_c_00001_.png",
        desc=("the SAME young Indian man as the reference: mid-20s, wavy black hair, "
              "slim build, plain black t-shirt, dark casual trousers"),
    ),
    "char2": dict(
        name="Zidhan",
        ref="krea2_char2_face_c_00001_.png",
        desc=("the SAME young Indian man as the reference: mid-20s, black hair in a "
              "loose top bun, slim build, plain white t-shirt, dark casual trousers"),
    ),
}

# (panel_key, pose phrase, panel-specific suffix)
PANELS = [
    ("face",  "head and shoulders portrait of", "neutral expression, facing camera"),
    ("front", "FULL BODY standing pose, FRONT view of", "arms relaxed at sides, feet together, facing camera"),
    ("back",  "FULL BODY standing pose, BACK view of", "showing the back of the head and hair"),
    ("left",  "FULL BODY standing pose, LEFT PROFILE view of", "body turned 90 degrees to the left"),
    ("right", "FULL BODY standing pose, RIGHT PROFILE view of", "body turned 90 degrees to the right"),
]

TAIL = ("plain light gray seamless studio background, even soft studio lighting, "
        "photorealistic, real skin texture with pores, natural body proportions, "
        "ONLY ONE person, no other people, no duplicates, no text, no watermark, no logo")

NEG = ("different character, changed face, different person, duplicate character, 2 people, "
       "multiple people, extra person, second person, text, words, letters, watermark, logo, "
       "signature, cartoon, anime, 3d render, plastic skin, waxy skin, airbrushed, smooth skin, "
       "blurry, low quality, deformed, extra limbs")

# node ids (shared)
N_UNET, N_CLIP, N_VAE, N_REF, N_ENC, N_IDLO, N_STLO, N_PATCH, N_NEG = 55, 56, 57, 72, 73, 71, 96, 79, 85
PANEL_BASE = 100  # panel i: LAT=100+i, POS=110+i, SAMP=120+i, DEC=130+i, SAVE=140+i


def wid(name):
    return {"name": name}


def link_input(name, ltype, link, widget=None, shape7=False):
    d = {"localized_name": name, "name": name, "type": ltype, "link": link}
    if shape7:
        d["shape"] = 7
    if widget is not None:
        d["widget"] = wid(widget)
    return d


def out_slot(name, otype, links):
    return {"localized_name": name, "name": name, "type": otype, "links": links}


def build(char_key, ref_override=None):
    ch = CHARS[char_key]
    ref = ref_override or ch["ref"]
    nodes, links = [], []
    lid = [0]

    def add_link(src, src_slot, dst, dst_slot, ltype):
        lid[0] += 1
        links.append([lid[0], src, src_slot, dst, dst_slot, ltype])
        return lid[0]

    def node(nid, ntype, pos, size, order, mode, inputs, outputs, widgets, props):
        nodes.append({
            "id": nid, "type": ntype, "pos": list(pos), "size": list(size),
            "flags": {}, "order": order, "mode": mode, "inputs": inputs,
            "outputs": outputs, "properties": props, "widgets_values": widgets,
        })

    def core_props(nid):
        return {"Node name for S&R": None, "cnr_id": "comfy-core", "ver": "0.26.0"}

    # ---- shared chain -------------------------------------------------
    l_unet = add_link(N_UNET, 0, N_IDLO, 0, "MODEL")
    l_id2st = add_link(N_IDLO, 0, N_STLO, 0, "MODEL")
    l_st2patch = add_link(N_STLO, 0, N_PATCH, 0, "MODEL")
    l_ref_enc = add_link(N_REF, 0, N_ENC, 0, "IMAGE")
    l_vae_enc = add_link(N_VAE, 0, N_ENC, 1, "VAE")
    l_enc_patch = add_link(N_ENC, 0, N_PATCH, 1, "LATENT")
    l_ref_patch = add_link(N_REF, 0, N_PATCH, 5, "IMAGE")
    l_vae_patch = add_link(N_VAE, 0, N_PATCH, 4, "VAE")

    panel_ids = []
    for i in range(5):
        lat, pos, samp, dec, save = 100 + i, 110 + i, 120 + i, 130 + i, 140 + i
        panel_ids.append((lat, pos, samp, dec, save))

    l_lat0_target = add_link(panel_ids[0][0], 0, N_PATCH, 10, "LATENT")

    panel_links = []
    for i in range(5):
        lat, pos, samp, dec, save = panel_ids[i]
        panel_links.append(dict(
            l_vae_dec=add_link(N_VAE, 0, dec, 1, "VAE"),
            l_model=add_link(N_PATCH, 0, samp, 0, "MODEL"),
            l_lat=add_link(lat, 0, samp, 3, "LATENT"),
            l_clip_pos=add_link(N_CLIP, 0, pos, 0, "CLIP"),
            l_img_pos=add_link(N_REF, 0, pos, 1, "IMAGE"),
            l_clip_neg=add_link(N_CLIP, 0, N_NEG, 0, "CLIP") if i == 0 else None,
            l_img_neg=add_link(N_REF, 0, N_NEG, 1, "IMAGE") if i == 0 else None,
            l_neg=add_link(N_NEG, 0, samp, 2, "CONDITIONING"),
            l_samp_dec=add_link(samp, 0, dec, 0, "LATENT"),
            l_dec_save=add_link(dec, 0, save, 0, "IMAGE"),
        ))

    # ---- node bodies ---------------------------------------------------
    node(N_UNET, "UNETLoader", (0, 420), (340, 140), 0, 0,
         [link_input("unet_name", "COMBO", None, "unet_name"),
          link_input("weight_dtype", "COMBO", None, "weight_dtype")],
         [out_slot("MODEL", "MODEL", [l_unet])],
         ["krea2_turbo_fp8_scaled.safetensors", "default"], core_props(N_UNET))
    node(N_CLIP, "CLIPLoader", (0, 580), (340, 160), 1, 0,
         [link_input("clip_name", "COMBO", None, "clip_name"),
          link_input("type", "COMBO", None, "type"),
          link_input("device", "COMBO", None, "device")],
         [out_slot("CLIP", "CLIP", [pl["l_clip_pos"] for pl in panel_links] +
                   [pl["l_clip_neg"] for pl in panel_links if pl["l_clip_neg"]])],
         ["qwen3vl_4b_fp8_scaled.safetensors", "krea2", "default"], core_props(N_CLIP))
    node(N_VAE, "VAELoader", (0, 760), (340, 120), 2, 0,
         [link_input("vae_name", "COMBO", None, "vae_name")],
         [out_slot("VAE", "VAE", [pl["l_vae_dec"] for pl in panel_links] +
                   [l_vae_enc, l_vae_patch])],
         ["qwen_image_vae.safetensors"], core_props(N_VAE))
    node(N_REF, "LoadImage", (0, 0), (320, 340), 3, 0,
         [link_input("image", "COMBO", None, "image"),
          link_input("choose file to upload", "IMAGEUPLOAD", None, "upload")],
         [out_slot("IMAGE", "IMAGE", [l_ref_enc, l_ref_patch] +
                   [pl["l_img_pos"] for pl in panel_links] +
                   [pl["l_img_neg"] for pl in panel_links if pl["l_img_neg"]]),
          out_slot("MASK", "MASK", None)],
         [ref, "image"], core_props(N_REF))
    node(N_ENC, "VAEEncode", (380, 0), (340, 140), 4, 0,
         [link_input("pixels", "IMAGE", l_ref_enc),
          link_input("vae", "VAE", l_vae_enc)],
         [out_slot("LATENT", "LATENT", [l_enc_patch])],
         [], core_props(N_ENC))
    node(N_IDLO, "LoraLoaderModelOnly", (380, 420), (340, 140), 5, 0,
         [link_input("model", "MODEL", l_unet),
          link_input("lora_name", "COMBO", None, "lora_name"),
          link_input("strength_model", "FLOAT", None, "strength_model")],
         [out_slot("MODEL", "MODEL", [l_id2st])],
         ["krea2_identity_edit_v1_2.safetensors", 1], core_props(N_IDLO))
    node(N_STLO, "LoraLoaderModelOnly", (380, 580), (340, 140), 6, 0,
         [link_input("model", "MODEL", l_id2st),
          link_input("lora_name", "COMBO", None, "lora_name"),
          link_input("strength_model", "FLOAT", None, "strength_model")],
         [out_slot("MODEL", "MODEL", [l_st2patch])],
         ["RawGirlV3.safetensors", 1.2], core_props(N_STLO))
    node(N_PATCH, "Krea2EditModelPatch", (380, 760), (340, 200), 7, 0,
         [link_input("model", "MODEL", l_st2patch),
          link_input("source_latent", "LATENT", l_enc_patch),
          link_input("source_latent_b", "LATENT", None, shape7=True),
          link_input("ref_boost_mask", "MASK", None, shape7=True),
          link_input("vae", "VAE", l_vae_patch, shape7=True),
          link_input("source_image", "IMAGE", l_ref_patch, shape7=True),
          link_input("source_image_b", "IMAGE", None, shape7=True),
          link_input("ref_boost", "FLOAT", None, "ref_boost", shape7=True),
          link_input("ref_boost_a", "FLOAT", None, "ref_boost_a", shape7=True),
          link_input("fit_mode", "COMBO", None, "fit_mode", shape7=True),
          link_input("target_latent", "LATENT", l_lat0_target, shape7=True)],
         [out_slot("MODEL", "MODEL", [pl["l_model"] for pl in panel_links])],
         [4, 1, "fit"],
         {"Node name for S&R": "Krea2EditModelPatch"})

    for i in range(5):
        lat, pos, samp, dec, save = panel_ids[i]
        pl = panel_links[i]
        key, phrase, suffix = PANELS[i]
        prompt = "Character reference sheet panel: %s %s, %s, %s" % (phrase, ch["desc"], suffix, TAIL)
        y = i * 200
        node(lat, "EmptySD3LatentImage", (800, y), (300, 120), 8 + i, 0,
             [link_input("width", "INT", None, "width"),
              link_input("height", "INT", None, "height"),
              link_input("batch_size", "INT", None, "batch_size")],
             [out_slot("LATENT", "LATENT", [pl["l_lat"]] + ([l_lat0_target] if i == 0 else []))],
             [1024, 1408, 1], core_props(lat))
        node(pos, "Krea2EditGroundedEncode", (1150, y), (380, 180), 13 + i, 0,
             [link_input("clip", "CLIP", pl["l_clip_pos"]),
              link_input("image", "IMAGE", pl["l_img_pos"], shape7=True),
              link_input("image_b", "IMAGE", None, shape7=True),
              link_input("prompt", "STRING", None, "prompt"),
              link_input("grounding_px", "INT", None, "grounding_px", shape7=True),
              link_input("system_prompt", "STRING", None, "system_prompt", shape7=True)],
             [out_slot("CONDITIONING", "CONDITIONING", [pl["l_pos"]] if False else [None])],
             [prompt, 768, ""],
             {"Node name for S&R": "Krea2EditGroundedEncode"})
        node(samp, "KSampler", (1580, y), (320, 300), 19 + i, 0,
             [link_input("model", "MODEL", pl["l_model"]),
              link_input("positive", "CONDITIONING", None),
              link_input("negative", "CONDITIONING", pl["l_neg"]),
              link_input("latent_image", "LATENT", pl["l_lat"]),
              link_input("seed", "INT", None, "seed"),
              link_input("steps", "INT", None, "steps"),
              link_input("cfg", "FLOAT", None, "cfg"),
              link_input("sampler_name", "COMBO", None, "sampler_name"),
              link_input("scheduler", "COMBO", None, "scheduler"),
              link_input("denoise", "FLOAT", None, "denoise")],
             [out_slot("LATENT", "LATENT", [pl["l_samp_dec"]])],
             [1000001 + i, "randomize", 10, 1, "euler", "simple", 1],
             core_props(samp))
        node(dec, "VAEDecode", (1940, y), (300, 140), 24 + i, 0,
             [link_input("samples", "LATENT", pl["l_samp_dec"]),
              link_input("vae", "VAE", pl["l_vae_dec"])],
             [out_slot("IMAGE", "IMAGE", [pl["l_dec_save"]])],
             [], core_props(dec))
        node(save, "SaveImage", (2280, y), (320, 220), 29 + i, 0,
             [link_input("images", "IMAGE", pl["l_dec_save"]),
              link_input("filename_prefix", "STRING", None, "filename_prefix")],
             [out_slot("images", "IMAGE", None)],
             ["sheet_%s_%s" % (char_key, key)], core_props(save))
    # negative encode (shared, cfg 1 => barely used; shape requires the link)
    pl0 = panel_links[0]
    node(N_NEG, "Krea2EditGroundedEncode", (1150, 850), (380, 180), 18, 0,
         [link_input("clip", "CLIP", pl0["l_clip_neg"]),
          link_input("image", "IMAGE", pl0["l_img_neg"], shape7=True),
          link_input("image_b", "IMAGE", None, shape7=True),
          link_input("prompt", "STRING", None, "prompt"),
          link_input("grounding_px", "INT", None, "grounding_px", shape7=True),
          link_input("system_prompt", "STRING", None, "system_prompt", shape7=True)],
         [out_slot("CONDITIONING", "CONDITIONING", [pl["l_neg"] for pl in panel_links])],
         [NEG, 768, ""],
         {"Node name for S&R": "Krea2EditGroundedEncode"})

    # ---- wire KSampler.positive (needs POS node ids; set after creation)
    # POS outputs were created with placeholder [None] — fill now:
    for i in range(5):
        lat, pos, samp, dec, save = panel_ids[i]
        pl = panel_links[i]
        # find the KSampler node and set positive link = POS.out0
        # (POS out0 link id is assigned here, deterministically)
        l_pos_samp = add_link(pos, 0, samp, 1, "CONDITIONING")
        for n in nodes:
            if n["id"] == pos:
                n["outputs"][0]["links"] = [l_pos_samp]
            if n["id"] == samp:
                n["inputs"][1]["link"] = l_pos_samp

    # ---- file ----------------------------------------------------------
    groups = [
        {"id": 1, "title": "1 · REFERENCE (face ref, 2026-10-08 set)",
         "bounding": (-20, -80, 380, 980), "color": "#2f6f6f", "flags": {}},
        {"id": 2, "title": "2 · MODELS (identity LoRA 1.0 + photoreal 1.2, ref_boost 4)",
         "bounding": (360, -80, 380, 980), "color": "#c15f3c", "flags": {}},
        {"id": 3, "title": "3 · 5 PANEL CHAINS (face / front / back / left / right)",
         "bounding": (780, -80, 800, 980), "color": "#3f789e", "flags": {}},
        {"id": 4, "title": "4 · OUTPUT -> sheet_%s_*.png" % char_key,
         "bounding": (2260, -80, 360, 980), "color": "#6f3f9e", "flags": {}},
        {"id": 5, "title": "NEGATIVE (cfg 1 => barely used)",
         "bounding": (1130, 830, 420, 220), "color": "#8a3c5c", "flags": {}},
    ]
    max_id = max(n["id"] for n in nodes)
    max_link = max(l[0] for l in links)
    doc = {
        "id": "sheet-panels-%s" % char_key,
        "revision": 0,
        "last_node_id": max_id,
        "last_link_id": max_link,
        "nodes": nodes,
        "links": links,
        "groups": groups,
        "config": {},
        "extra": {},
        "version": 0.4,
    }
    return doc


def self_check(doc, path):
    errs = []
    if not isinstance(doc["version"], float):
        errs.append("version must be JSON number 0.4")
    ids = {n["id"] for n in doc["nodes"]}
    if doc["last_node_id"] != max(ids):
        errs.append("last_node_id mismatch")
    lmax = max(l[0] for l in doc["links"])
    if doc["last_link_id"] != lmax:
        errs.append("last_link_id mismatch")
    if len({l[0] for l in doc["links"]}) != len(doc["links"]):
        errs.append("duplicate link ids")
    for l in doc["links"]:
        if l[1] not in ids or l[3] not in ids:
            errs.append("link %s references unknown node" % l[0])
    wlen = {"UNETLoader": 2, "CLIPLoader": 3, "VAELoader": 1, "LoadImage": 2,
            "VAEEncode": 0, "LoraLoaderModelOnly": 2, "Krea2EditModelPatch": 3,
            "EmptySD3LatentImage": 3, "Krea2EditGroundedEncode": 3, "KSampler": 7,
            "VAEDecode": 0, "SaveImage": 1}
    for n in doc["nodes"]:
        if len(n["widgets_values"]) != wlen[n["type"]]:
            errs.append("node %s (%s): widgets_values len %d != %d" %
                        (n["id"], n["type"], len(n["widgets_values"]), wlen[n["type"]]))
        if "widgets_values_named" in n:
            errs.append("node %s: widgets_values_named must NOT exist" % n["id"])
    # every link must point at a real slot
    for l in doc["links"]:
        src = next(n for n in doc["nodes"] if n["id"] == l[1])
        dst = next(n for n in doc["nodes"] if n["id"] == l[3])
        if l[2] >= len(src["outputs"]):
            errs.append("link %s: from_slot %d out of range on %s" % (l[0], l[2], src["type"]))
        if l[4] >= len(dst["inputs"]):
            errs.append("link %s: to_slot %d out of range on %s" % (l[0], l[4], dst["type"]))
    # no dangling link fields
    for n in doc["nodes"]:
        for i in n["inputs"]:
            if i["link"] is not None and [l for l in doc["links"]
                                          if l[0] == i["link"] and l[3] == n["id"] and l[4] == n["inputs"].index(i)] == []:
                errs.append("node %s input %s: link %s not found in links" % (n["id"], i["name"], i["link"]))
    for e in errs:
        print("SELF-CHECK FAIL:", e)
    if not errs:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=2)
        print("OK wrote %s (%d nodes, %d links) -> %s" % (path, len(doc["nodes"]), len(doc["links"]), path))
    return not errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--char", required=True, choices=list(CHARS))
    ap.add_argument("--ref", default=None, help="override the face reference filename")
    ap.add_argument("--out-dir", default=OUT_DIR)
    args = ap.parse_args()
    doc = build(args.char, args.ref)
    path = os.path.join(args.out_dir, "sheet_panels_%s.json" % args.char)
    os.makedirs(args.out_dir, exist_ok=True)
    ok = self_check(doc, path)
    if not ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
