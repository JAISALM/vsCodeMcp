# Round-4 C fix: linked forceInput widget entries need the `widget` marker
# (the shape the UI writes when a widget input is wired). Without it the
# frontend keeps the widget active -> 6-widget list on the generator ->
# the 5 widgets_values shift left (cfg <- "euler", sampler <- "simple").
import json

f = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\C_CCS_JAISAL.json"
j = json.load(open(f, encoding="utf-8-sig"))

targets = {1: ("reference_image",), 2: ("settings", "reference_image"), 3: ("settings", "reference_image")}
patched = 0
for n in j["nodes"]:
    if n["id"] in targets:
        for i in n["inputs"]:
            if i.get("link") and i.get("name") in targets[n["id"]] and "widget" not in i:
                i["widget"] = {"name": i["name"]}
                patched += 1
                print("marked:", n["id"], i["name"], "link", i["link"])

assert patched == 5, f"expected 5 marked entries, got {patched}"
json.dump(j, open(f, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("C file fixed: 5 linked widget inputs now carry the widget marker")
