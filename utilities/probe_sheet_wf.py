import json, os
wf = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\special\H3_jaisal_v3_sheet_2stage.json'
w = json.load(open(wf, encoding='utf-8'))
nodes = {n['id']: n for n in w['nodes']}
print('=== link table ===')
for l in w['links']:
    if isinstance(l, dict):
        lid, fn, fs, tn, ts = l.get('id'), l.get('from_node'), l.get('from_slot'), l.get('to_node'), l.get('to_slot')
    else:
        lid, fn, fs, tn, ts = (l + [None] * 5)[:5]
    s, d = nodes.get(fn), nodes.get(tn)
    print(f"L{lid}: {fn} [{s.get('type') if s else '?'}] -> {tn} [{d.get('type') if d else '?'}] slot{ts}")
print('=== node 109 inputs ===')
for i in nodes[109]['inputs']:
    print(f"  {i['name']} ({i['type']}) link={i['link']}")
print('=== node 109 outputs ===')
for o in nodes[109]['outputs']:
    print(f"  {o['name']} links={o['links']}")
print('=== node 13 ref_image slots ===')
for i in nodes[13]['inputs']:
    if i['name'].startswith('ref_image'):
        print(f"  {i['name']} link={i['link']}")
print('=== TextGenerate class files ===')
root = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes'
hits = []
for dirpath, _, files in os.walk(root):
    for f in files:
        if f.endswith('.py'):
            p = os.path.join(dirpath, f)
            try:
                t = open(p, encoding='utf-8', errors='ignore').read()
            except Exception:
                continue
            if 'class TextGenerate' in t:
                hits.append((p, t))
for p, t in hits[:5]:
    print(p)
    idx = t.find('class TextGenerate')
    print('--- class head ---')
    print(t[idx:idx+1500])
