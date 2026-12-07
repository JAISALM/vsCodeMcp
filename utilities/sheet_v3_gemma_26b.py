import json
wf = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\special\H3_jaisal_v3_sheet_2stage.json'
w = json.load(open(wf, encoding='utf-8'))
nodes = {n['id']: n for n in w['nodes']}

# 1. node 25 (CLIPLoader, mode already 0) -> point at the 26B gemma
n25 = nodes[25]
print('before:', n25['widgets_values'])
n25['widgets_values'] = ["Gemma4-26B-A4B-Uncensored-HauhauCS-Balanced-Q4_K_M.gguf", "stable_diffusion", "default"]
print('after: ', n25['widgets_values'])

# 2. un-bypass the 11 nodes
for nid in (77, 78, 79, 124, 81, 82, 83, 22, 57, 58, 59):
    nodes[nid]['mode'] = 0
    print(f'node {nid} -> mode 0 (enabled)')

# 3. links: drop my empty-string links, restore the template's 4
for lid in (272, 273, 274, 275):
    w['links'] = [l for l in w['links'] if l[0] != lid]
restore = [
    [129, 81, 0, 88, 1, 'STRING'],
    [131, 82, 0, 89, 1, 'STRING'],
    [133, 83, 0, 90, 1, 'STRING'],
    [235, 124, 0, 95, 0, 'STRING'],
]
for l in restore:
    w['links'].append(l)
for lid, nid, slot in ((129, 88, 1), (131, 89, 1), (133, 90, 1), (235, 95, 0)):
    inp = nodes[nid]['inputs'][slot]
    assert inp['link'] in (272, 273, 274, 275), (lid, inp['link'])
    inp['link'] = lid
    print(f'restored link {lid}: {lid} -> node {nid} slot {slot} ({inp["name"]})')

json.dump(w, open(wf, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('saved; last_link_id =', w.get('last_link_id'))
