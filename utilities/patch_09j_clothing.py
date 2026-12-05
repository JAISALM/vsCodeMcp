# 09j clothing-consistency tweak (author-named 2026-12-05):
# "we can remove the silhouttes and add clothing if needed? so that it
#  can stay consistent with characters"
# -> node 555 prompt: forbid silhouette panels + add a dedicated flat
#    clothing detail close-up inheriting the same garments as the body views.
import json

f = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\09j_QWEN21_JAISAL_sheet.json"
j = json.load(open(f, encoding="utf-8-sig"))

OLD = "Include a dedicated detail close-up of the crest emblem alone on a royal blue background, and a turnaround row (front, side, back) all wearing the complete kit. Photoreal high-end studio photography."
NEW = ("Include a dedicated detail close-up of the crest emblem alone on a royal blue background, and a turnaround row (front, side, back) all wearing the complete kit. "
       "NO silhouette panels, NO flat or black silhouette figures anywhere in the sheet. "
       "Include a dedicated clothing detail close-up on the royal blue background: the jersey laid flat showing the front with the crest, the track pants laid flat, and the boots side by side - the EXACT same garments, colors and fabric as the body views, so the clothing stays consistent with the character. "
       "Photoreal high-end studio photography.")

hit = False
for n in j["nodes"]:
    if n["id"] == 555:
        w = n["widgets_values"]
        assert OLD in w[0], "OLD prompt text not found"
        w[0] = w[0].replace(OLD, NEW)
        hit = True
assert hit, "node 555 not found"
json.dump(j, open(f, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("09j prompt updated (no silhouettes + flat clothing detail close-up)")
