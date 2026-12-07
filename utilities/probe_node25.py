import json
wf = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\special\H3_jaisal_v3_sheet_2stage.json'
w = json.load(open(wf, encoding='utf-8'))
nodes = {n['id']: n for n in w['nodes']}
for nid in (25, 77, 78, 79, 124, 22, 57, 58, 59):
    n = nodes[nid]
    print(f"--- node {nid} ({n['type']}): mode={n.get('mode')}")
    print("  widgets_values:", json.dumps(n.get('widgets_values'), ensure_ascii=False)[:400])
    print("  inputs:", [(i.get('name'), i.get('link')) for i in n.get('inputs', [])][:14])
# links 272-275 (mine) + 129/131/133/235 (original) presence
for lid in (129, 131, 133, 235, 272, 273, 274, 275):
    found = [l for l in w['links'] if l[0] == lid]
    print(f"link {lid}:", found[0] if found else "ABSENT")
