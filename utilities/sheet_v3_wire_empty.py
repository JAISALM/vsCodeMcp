import json
wf = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\special\H3_jaisal_v3_sheet_2stage.json'
w = json.load(open(wf, encoding='utf-8'))
nodes = {n['id']: n for n in w['nodes']}
src = nodes[137]
print('node 137:', src['type'], '| value:', src.get('widgets_values'), '| title:', src.get('title'))
# sanity: 137 must be a string primitive with an (ideally empty) value
assert src['type'] in ('PrimitiveString', 'PrimitiveStringMultiline'), src['type']

# find max link id
max_link = max(l[0] for l in w['links'])
new_ids = [max_link + 1, max_link + 2, max_link + 3, max_link + 4]

targets = [(88, 'string_b'), (89, 'string_b'), (90, 'string_b'), (95, 'string_a')]
for (nid, fname), lid in zip(targets, new_ids):
    n = nodes[nid]
    idx = next(i for i, inp in enumerate(n['inputs']) if inp['name'] == fname)
    old_link = n['inputs'][idx]['link']
    if old_link:
        w['links'] = [l for l in w['links'] if l[0] != old_link]
        print(f'removed old link {old_link} (from bypassed node)')
    n['inputs'][idx]['link'] = lid
    w['links'].append([lid, 137, 0, nid, idx, 'STRING'])
    print(f'link {lid}: 137 -> {nid}.{fname} (slot {idx})')

w['last_link_id'] = max(w.get('last_link_id', 0), new_ids[-1])
print('last_link_id ->', w['last_link_id'])
json.dump(w, open(wf, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('saved')
