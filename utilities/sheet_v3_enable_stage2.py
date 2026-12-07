import json, shutil, os
wf = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\special\H3_jaisal_v3_sheet_2stage.json'
bak = wf + '.bak-2026-12-07'
if not os.path.exists(bak):
    shutil.copy2(wf, bak)
    print('backup created:', bak)
else:
    print('backup already exists:', bak)
w = json.load(open(wf, encoding='utf-8'))
BYPASS = {22, 57, 58, 59, 77, 78, 79, 81, 82, 83, 124}
ENABLE = {109}
for n in w['nodes']:
    if n['id'] in BYPASS and n['mode'] != 2:
        print(f"node {n['id']} [{n['type']}] mode {n['mode']} -> 2 (bypass): {n.get('title','')}")
        n['mode'] = 2
    elif n['id'] in ENABLE and n['mode'] != 0:
        print(f"node {n['id']} [{n['type']}] mode {n['mode']} -> 0 (ENABLE): {n.get('title','')}")
        n['mode'] = 0
json.dump(w, open(wf, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('saved', wf)
