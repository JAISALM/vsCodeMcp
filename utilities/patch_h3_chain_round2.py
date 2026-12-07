# Round-2 fixes for the native face chain (validate oracle 2026-12-07 18:1x):
# 1) 613 (r2v face-pass): restore shared inputs (clip/prompt/length/vae/audio_vae/refs/audio)
#    with NEW links from the same sources 5428 uses (shared links must not be reused by id).
# 2) 624/628 (MiniMaxH3LatentUpscaleWithModel): input order is [model, samples] — swap.
# 3) 627/631 (VHS_VideoCombine): audio slot is index 7 (464 truth), not 1.
import json

F = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\test_h3_race3_S1_fresh.json'
d = json.load(open(F, encoding='utf-8'))
nodes = {str(n['id']): n for n in d['nodes']}
links_by_id = {l[0]: l for l in d['links']}
next_link = max(l[0] for l in d['links']) + 1

def out_slot(node, idx, typ):
    outs = node.setdefault('outputs', [])
    while len(outs) <= idx:
        outs.append({'name': 'out%d' % (len(outs) + 1), 'type': typ, 'links': None})
    return outs[idx]

def add_link(fn, fs, tn, ts, typ):
    global next_link
    lid = next_link; next_link += 1
    d['links'].append([lid, fn, fs, tn, ts, typ])
    src = nodes[str(fn)]
    oo = out_slot(src, fs, typ)
    oo['links'] = oo.get('links') or []
    if lid not in oo['links']:
        oo['links'].append(lid)
    tgt = nodes[str(tn)]
    while len(tgt.get('inputs', [])) <= ts:
        tgt.setdefault('inputs', []).append({'name': 'in%d' % ts, 'type': typ, 'link': None})
    tgt['inputs'][ts]['link'] = lid
    return lid

# ---------- fix 1: 613 shared inputs ----------
r2v = nodes['5428']
n613 = nodes['613']
restored = []
for idx, inp in enumerate(r2v['inputs']):
    lid = inp.get('link')
    if not lid:
        continue
    if idx in (2, 3):  # width/height -> TrackCrop canvas (already wired)
        continue
    src = links_by_id[lid]
    fn, fs = src[1], src[2]
    typ = inp['type']
    new = add_link(fn, fs, 613, idx, typ)
    restored.append((idx, inp['name'], fn, fs, new))
print('613 restored inputs:')
for r in restored:
    print('   in[%d] %-16s <- node %s slot %d (new link %d)' % r)

# ---------- fix 2: 624/628 swap model/samples ----------
for nid in ('624', '628'):
    n = nodes[nid]
    m = n['inputs'][0]['link']   # currently 623 (wrong)
    s = n['inputs'][1]['link']   # currently 600 (wrong)
    n['inputs'][0]['link'] = s
    n['inputs'][1]['link'] = m
    # fix the two link records' to_slot
    for l in d['links']:
        if l[0] == m:
            l[4] = 1
        elif l[0] == s:
            l[4] = 0
    print(nid, 'swapped: model<-600, samples<-623')

# ---------- fix 3: 627/631 audio at index 7 ----------
for nid in ('627', '631'):
    n = nodes[nid]
    # find the audio link currently (wrongly) at index 1
    a = n['inputs'][1]['link']
    n['inputs'][1]['link'] = None
    while len(n.get('inputs', [])) <= 7:
        n.setdefault('inputs', []).append({'name': 'in%d' % len(n['inputs']), 'type': 'AUDIO', 'link': None})
    n['inputs'][7]['name'] = 'audio'
    n['inputs'][7]['type'] = 'AUDIO'
    n['inputs'][7]['link'] = a
    for l in d['links']:
        if l[0] == a:
            l[4] = 7
    # ensure 464-style slot names exist for the converter (mirror 464 input names)
    v464 = nodes['464']
    for i, x in enumerate(n['inputs'][:len(v464['inputs'])]):
        if v464['inputs'][i].get('name'):
            x['name'] = v464['inputs'][i]['name']
            x['type'] = v464['inputs'][i]['type']
    print(nid, 'audio moved to index 7, input names mirrored from 464')

# ---------- commit ----------
d['last_link_id'] = max(l[0] for l in d['links'])
json.dump(d, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('PATCHED | last_link_id=%d total links=%d' % (d['last_link_id'], len(d['links'])))
