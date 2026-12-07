# Turn 908: replace the foreign FaceDetailer chain in test_h3_race3_S1_fresh.json
# with the AUTHOR'S NATIVE H3FaceRefine chain (wiring copied from
# h3_face_refine_pose_test.json — the proven Batch-4 #7 reference), plus a
# Stage-C finish: H3 latent upscale to 1080p + 2K. Step-numbered node titles.
import json, copy, os

F  = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\test_h3_race3_S1_fresh.json'
PT = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\h3_face_refine_pose_test.json'

d = json.load(open(F, encoding='utf-8'))
pt = json.load(open(PT, encoding='utf-8'))
ptn = {str(n['id']): n for n in pt['nodes']}

nodes = {str(n['id']): n for n in d['nodes']}

# ---------- guarantee complete outputs on copied shapes (object_info truth) ----------
OUTS = {
    'H3FaceTrackCrop':          [('crops', 'IMAGE'), ('transform', 'H3FACEXFORM'), ('preview', 'IMAGE'), ('report', 'STRING'), ('canvas_w', 'INT'), ('canvas_h', 'INT'), ('frame_count', 'INT')],
    'H3InjectVideoLatent':      [('av_latent', 'LATENT'), ('report', 'STRING')],
    'MiniMaxH3NativeAudioLock': [('model', 'MODEL'), ('av_latent', 'LATENT'), ('exact_audio', 'AUDIO')],
    'BasicGuider':              [('GUIDER', 'GUIDER')],
    'KSamplerSelect':           [('SAMPLER', 'SAMPLER')],
    'BasicScheduler':           [('SIGMAS', 'SIGMAS')],
    'RandomNoise':              [('NOISE', 'NOISE')],
    'SamplerCustomAdvanced':    [('output', 'LATENT'), ('denoised_output', 'LATENT')],
    'VAEDecode':                [('IMAGE', 'IMAGE')],
    'H3PerFrameDenoise':        [('av_latent', 'LATENT'), ('report', 'STRING'), ('model', 'MODEL')],
    'H3FaceStitch':             [('images', 'IMAGE')],
}
def ensure_outs(shape):
    t = shape.get('type')
    if t in OUTS:
        shape['outputs'] = [{'name': n, 'type': ty, 'links': None} for n, ty in OUTS[t]]
    return shape
for _id in ('2', '10', '13', '14', '15', '16', '17', '18', '19', '22', '31'):
    ensure_outs(ptn[_id])

# ---------- locate existing race-file nodes ----------
r2v = next(n for n in d['nodes'] if n.get('type') == 'MiniMaxH3ReferenceToVideo')
vhs = next(n for n in d['nodes'] if n.get('type') == 'VHS_VideoCombine')
dec = next(n for n in d['nodes'] if n.get('type') == 'VAEDecode' )
# VAEDecodeAudio
ada = next((n for n in d['nodes'] if n.get('type') == 'VAEDecodeAudio'), None)
vae = next(n for n in d['nodes'] if n.get('type') == 'VAELoader' and 'video' in str(n.get('widgets_values')))
avae = next(n for n in d['nodes'] if n.get('type') == 'VAELoader' and 'audio' in str(n.get('widgets_values')))
clip = next(n for n in d['nodes'] if n.get('type') == 'CLIPLoader')
sampler = next(n for n in d['nodes'] if n.get('type') == 'SamplerCustomAdvanced')
upl = next(n for n in d['nodes'] if n.get('type') == 'LatentUpscaleModelLoader')
ups = next(n for n in d['nodes'] if n.get('type') == 'MiniMaxH3LatentUpscaleWithModel')
ref = next(n for n in d['nodes'] if n.get('type') == 'H3RefineLatent')
sheet = next(n for n in d['nodes'] if n.get('id') == 123)
portrait = next(n for n in d['nodes'] if n.get('id') == 152)
# turbo subgraph instance: type is a UUID in definitions.subgraphs
sub_ids = {s['id'] for s in d.get('definitions', {}).get('subgraphs', [])}
subs = [n for n in d['nodes'] if n.get('type') in sub_ids]
turbo = None
for s in subs:
    if s['id'] != 22 and 'urbo' in str(s.get('title', '')):
        turbo = s
if turbo is None and len(subs) == 2:
    turbo = [s for s in subs if s['id'] != 22][0]
assert ada is not None, 'VAEDecodeAudio not found'
assert turbo is not None, 'turbo subgraph instance not found: %r' % [(s['id'], s.get('title')) for s in subs]
print('located: r2v=%s vhs=%s decode=%s audio=%s vae=%s avae=%s clip=%s sampler=%s upl=%s ups=%s ref=%s turbo=%s' % (
    r2v['id'], vhs['id'], dec['id'], ada['id'], vae['id'], avae['id'], clip['id'], sampler['id'], upl['id'], ups['id'], ref['id'], turbo['id']))

# r2v LATENT output slot + positive slot + width/height input slots
lat_slot = next(i for i, o in enumerate(r2v['outputs']) if 'LATENT' in o['name'].upper())
pos_slot = next(i for i, o in enumerate(r2v['outputs']) if o['name'] == 'positive')
w_in = next(i for i, x in enumerate(r2v['inputs']) if x['name'] == 'width')
h_in = next(i for i, x in enumerate(r2v['inputs']) if x['name'] == 'height')
ada_audio_slot = 0  # VAEDecodeAudio first output
ups_out = ups['outputs'][0]['name']
print('r2v slots: lat=%d pos=%d w_in=%d h_in=%d | ups out=%r' % (lat_slot, pos_slot, w_in, h_in, ups_out))

# ---------- backup ----------
bak = F + '.bak-908'
if not os.path.exists(bak):
    json.dump(d, open(bak, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('backup:', bak)

# ---------- kill foreign chain: 601 602 603 604 605 606 607 ----------
KILL = {601, 602, 603, 604, 605, 606, 607}
kill_ids = set()
for l in d['links']:
    if l[1] in KILL or l[3] in KILL:
        kill_ids.add(l[0])
d['nodes'] = [n for n in d['nodes'] if n['id'] not in KILL]
d['links'] = [l for l in d['links'] if l[0] not in kill_ids]
for n in d['nodes']:
    for o in n.get('outputs', []):
        if o.get('links'):
            o['links'] = [x for x in o['links'] if x not in kill_ids] or None
    for i in n.get('inputs', []):
        if i.get('link') in kill_ids:
            i['link'] = None
print('killed nodes %s + %d links' % (sorted(KILL), len(kill_ids)))

# ---------- id/link allocation ----------
used_ids = {n['id'] for n in d['nodes']}
next_link = max((l[0] for l in d['links']), default=0) + 1

def out_slot(node, idx, typ):
    """get-or-create output slot idx (guards against empty outputs lists)"""
    outs = node.setdefault('outputs', [])
    while len(outs) <= idx:
        outs.append({'name': 'out%d' % (len(outs) + 1), 'type': typ, 'links': None})
    return outs[idx]
new_nodes = []
new_links = []

def add_node(nid, shape, title, x, y, widgets=None, ins_links=None, outs=None):
    """ins_links: dict input_index -> (from_node, from_slot, type)"""
    global next_link
    n = copy.deepcopy(shape)
    n['id'] = nid
    n['pos'] = [x, y]
    n['title'] = title
    n['widgets_values'] = copy.deepcopy(widgets) if widgets is not None else n.get('widgets_values')
    n.pop('widgets_values_named', None)
    n['mode'] = 0
    n['flags'] = {}
    # inputs: keep shape order; apply links
    for i, inp in enumerate(n.get('inputs', [])):
        if i in (ins_links or {}):
            fn, fs, typ = ins_links[i]
            lid = next_link; next_link += 1
            n['inputs'][i]['link'] = lid
            new_links.append([lid, fn, fs, nid, i, typ])
            # register on source output
            src = next(nn for nn in list(d['nodes']) + new_nodes if nn['id'] == fn)
            oo = out_slot(src, fs, typ)
            oo['links'] = oo.get('links') or []
            if lid not in oo['links']:
                oo['links'].append(lid)
        else:
            n['inputs'][i]['link'] = None
    # outputs: clear links (filled as consumers are added)
    for o in n.get('outputs', []):
        o['links'] = None
    new_nodes.append(n)
    return n

def raw_link(fn, fs, tn, ts, typ):
    """link from an EXISTING node fn.fs to a NEW node tn.ts (already allocated)"""
    global next_link
    lid = next_link; next_link += 1
    new_links.append([lid, fn, fs, tn, ts, typ])
    src = next(nn for nn in d['nodes'] if nn['id'] == fn)
    oo = out_slot(src, fs, typ)
    oo['links'] = oo.get('links') or []
    if lid not in oo['links']:
        oo['links'].append(lid)
    tgt = next((nn for nn in new_nodes if nn['id'] == tn), None) or next(nn for nn in d['nodes'] if nn['id'] == tn)
    while len(tgt.get('inputs', [])) <= ts:
        tgt.setdefault('inputs', []).append({'name': 'in%d' % ts, 'type': typ, 'link': None})
    tgt['inputs'][ts]['link'] = lid

def link_new(nf, sf, nt, st, typ):
    """link between two NEW nodes"""
    global next_link
    lid = next_link; next_link += 1
    new_links.append([lid, nf, sf, nt, st, typ])
    src = next(nn for nn in new_nodes if nn['id'] == nf)
    oo = src['outputs'][sf]
    oo['links'] = oo.get('links') or []
    if lid not in oo['links']:
        oo['links'].append(lid)
    tgt = next(nn for nn in new_nodes if nn['id'] == nt)
    tgt['inputs'][st]['link'] = lid

def note(nid, text, x, y):
    n = {
        'id': nid, 'type': 'Note', 'pos': [x, y], 'size': [360, 150], 'flags': {},
        'order': None, 'mode': 0, 'inputs': [], 'outputs': [],
        'properties': {'Node name for S&R': 'Note'},
        'widgets_values': [text],
    }
    new_nodes.append(n)

X = 1500
Y0 = 100
DY = 190

# ============ STAGE 3: NATIVE FACE FIX ============
note(901, 'STAGE 3 — FACE FIX (native ComfyUI-H3-FaceRefine, wiring per h3_face_refine_pose_test.json)\n'
          'Track+crop the face per-frame -> inject into a fresh H3 pass (canvas size, 4-step turbo @0.45, '
          'per-frame face denoise 0.8/0.35) -> decode -> stitch face back onto the base clip.\n'
          'BYPASS this whole stage (right-click > bypass) for shots that do not need face correction.', X, Y0)

n610 = add_node(610, ptn['2'], '3-1 TRACK + CROP FACE (per-frame)', X, Y0 + DY,
    ins_links={0: (dec['id'], 0, 'IMAGE')})
n611 = add_node(611, ptn['10'], '3-2 INJECT CROPS -> AV LATENT', X, Y0 + 2*DY,
    ins_links={2: (vae['id'], 0, 'VAE')})
link_new(610, 0, 611, 1, 'IMAGE')                      # crops
# r2v face-pass conditioning (clone of the race r2v node)
n613 = add_node(613, r2v, '3-3 H3 CONDITIONING (face pass)', X, Y0 + 3*DY,
    ins_links={w_in: (610, 4, 'INT'), h_in: (610, 5, 'INT')})
link_new(613, lat_slot, 611, 0, r2v['outputs'][lat_slot]['type'])   # empty AV latent -> inject
n614 = add_node(614, ptn['13'], '3-4 LOCK AUDIO (lipsync)', X, Y0 + 4*DY,
    ins_links={0: (turbo['id'], 0, 'MODEL'), 2: (avae['id'], 0, 'VAE'), 3: (ada['id'], 0, 'AUDIO')})
link_new(611, 0, 614, 1, 'H3AVLATENT' if 'H3' in str(ptn['10']['outputs'][0]['type']) else ptn['10']['outputs'][0]['type'])
n615 = add_node(615, ptn['31'], '3-5 PER-FRAME FACE DENOISE (0.8/0.35)', X, Y0 + 5*DY,
    ins_links={0: (614, 0, 'MODEL'), 1: (614, 1, ptn['13']['outputs'][1]['type']),
               2: (610, 1, ptn['2']['outputs'][1]['type'])})
n616 = add_node(616, ptn['14'], '3-6 GUIDER', X, Y0 + 6*DY,
    ins_links={0: (615, 2, 'MODEL'), 1: (613, pos_slot, r2v['outputs'][pos_slot]['type'])})
n617 = add_node(617, ptn['16'], '3-7 SCHEDULER (4 steps @ 0.45)', X, Y0 + 7*DY,
    ins_links={0: (615, 2, 'MODEL')})
n618 = add_node(618, ptn['15'], '3-8 SAMPLER er_sde', X, Y0 + 8*DY)
n619 = add_node(619, ptn['17'], '3-9 NOISE (re-roll = change this seed)', X, Y0 + 9*DY)
n620 = add_node(620, ptn['18'], '3-10 SAMPLE FACE PASS', X, Y0 + 10*DY,
    ins_links={0: (619, 0, ptn['17']['outputs'][0]['type']),
               1: (616, 0, ptn['14']['outputs'][0]['type']),
               2: (618, 0, ptn['15']['outputs'][0]['type']),
               3: (617, 0, ptn['16']['outputs'][0]['type']),
               4: (615, 0, ptn['31']['outputs'][0]['type'])})
n621 = add_node(621, ptn['19'], '3-11 DECODE CROPS', X, Y0 + 11*DY,
    ins_links={0: (620, 0, ptn['18']['outputs'][0]['type']), 1: (vae['id'], 0, 'VAE')})
n622 = add_node(622, ptn['22'], '3-12 STITCH FACE BACK (face_only)', X, Y0 + 12*DY,
    ins_links={0: (dec['id'], 0, 'IMAGE'), 1: (621, 0, 'IMAGE'), 2: (610, 1, ptn['2']['outputs'][1]['type'])})

# ============ STAGE 4: FINISH 1080p + 2K ============
note(902, 'STAGE 4 — FINISH (H3 3d-conv latent upscale, native pair)\n'
          'Repaired video -> encode -> H3 latent upscale -> 1080p save + 2K save (original audio).\n'
          'BYPASS one branch if a shot only needs one target size.', X, Y0 + 13*DY)
n623 = add_node(623, {'id': 0, 'type': 'VAEEncode', 'pos': [0, 0], 'size': [210, 46], 'flags': {},
    'inputs': [{'name': 'pixels', 'type': 'IMAGE', 'link': None},
               {'name': 'vae', 'type': 'VAE', 'link': None}],
    'outputs': [{'name': 'LATENT', 'type': 'LATENT', 'links': None}],
    'properties': {'Node name for S&R': 'VAEEncode'}},
    '4-1 ENCODE REPAIRED VIDEO', X, Y0 + 14*DY,
    ins_links={0: (622, 0, ptn['22']['outputs'][0]['type']), 1: (vae['id'], 0, 'VAE')})
lat_type = 'LATENT'
n624 = add_node(624, ups, '4-2 H3 UPSCALE -> 1080p', X, Y0 + 15*DY,
    widgets=[1920, 1080], ins_links={0: (623, 0, lat_type), 1: (upl['id'], 0, upl['outputs'][0]['type'])})
n625 = add_node(625, ref, '4-3 H3 REFINE LATENT (1080p)', X, Y0 + 16*DY,
    ins_links={0: (624, 0, lat_type), 1: (623, 0, lat_type)})
n626 = add_node(626, ptn['19'], '4-4 DECODE 1080p', X, Y0 + 17*DY,
    ins_links={0: (625, 0, lat_type), 1: (vae['id'], 0, 'VAE')})
vhs_shape = copy.deepcopy(vhs)
n627 = add_node(627, vhs_shape, '4-5 SAVE 1080p MP4 (24fps + audio)', X, Y0 + 18*DY,
    ins_links={0: (626, 0, 'IMAGE'), 1: (ada['id'], 0, 'AUDIO')})
# rename prefix on the two saves
for n in (n627,):
    wv = n.get('widgets_values')
    if isinstance(wv, list):
        for i, v in enumerate(wv):
            if isinstance(v, str) and 'AnimateDiff' in v:
                n['widgets_values'][i] = v.replace('AnimateDiff', 'H3Race_S1_1080p')
    if isinstance(n.get('widgets_values_named'), dict):
        for k in list(n['widgets_values_named'].keys()):
            if 'prefix' in k.lower() and isinstance(n['widgets_values_named'][k], str) and 'AnimateDiff' in n['widgets_values_named'][k]:
                n['widgets_values_named'][k] = n['widgets_values_named'][k].replace('AnimateDiff', 'H3Race_S1_1080p')
n628 = add_node(628, ups, '4-6 H3 UPSCALE -> 2K', X + 420, Y0 + 15*DY,
    widgets=[2560, 1440], ins_links={0: (623, 0, lat_type), 1: (upl['id'], 0, upl['outputs'][0]['type'])})
n629 = add_node(629, ref, '4-7 H3 REFINE LATENT (2K)', X + 420, Y0 + 16*DY,
    ins_links={0: (628, 0, lat_type), 1: (623, 0, lat_type)})
n630 = add_node(630, ptn['19'], '4-8 DECODE 2K', X + 420, Y0 + 17*DY,
    ins_links={0: (629, 0, lat_type), 1: (vae['id'], 0, 'VAE')})
n631 = add_node(631, vhs_shape, '4-9 SAVE 2K MP4 (24fps + audio)', X + 420, Y0 + 18*DY,
    ins_links={0: (630, 0, 'IMAGE'), 1: (ada['id'], 0, 'AUDIO')})
for n in (n631,):
    wv = n.get('widgets_values')
    if isinstance(wv, list):
        for i, v in enumerate(wv):
            if isinstance(v, str) and 'AnimateDiff' in v:
                n['widgets_values'][i] = v.replace('AnimateDiff', 'H3Race_S1_2K')
    if isinstance(n.get('widgets_values_named'), dict):
        for k in list(n['widgets_values_named'].keys()):
            if 'prefix' in k.lower() and isinstance(n['widgets_values_named'][k], str) and 'AnimateDiff' in n['widgets_values_named'][k]:
                n['widgets_values_named'][k] = n['widgets_values_named'][k].replace('AnimateDiff', 'H3Race_S1_2K')

# ---------- base-save rewires (stage A checkpoint) ----------
# 464 (existing VHS): images <- base decode (189)
dec_in = next(i for i, x in enumerate(vhs['inputs']) if x['name'] == 'images')
audio_in = next(i for i, x in enumerate(vhs['inputs']) if x['name'] == 'audio')
raw_link(dec['id'], 0, vhs['id'], dec_in, 'IMAGE')
# 189 (base decode): samples <- base sampler output
dec_samples_in = next(i for i, x in enumerate(dec['inputs']) if x['name'] == 'samples')
raw_link(sampler['id'], 0, dec['id'], dec_samples_in, sampler['outputs'][0]['type'])

# ---------- commit ----------
d['nodes'] = d['nodes'] + new_nodes
d['links'] = d['links'] + new_links
d['last_node_id'] = max([n['id'] for n in d['nodes']])
d['last_link_id'] = max(l[0] for l in d['links'])
# orders: keep simple sequential
for i, n in enumerate(d['nodes']):
    n['order'] = i
json.dump(d, open(F, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('BUILT: +%d nodes, +%d links | total nodes=%d links=%d | last_node_id=%d last_link_id=%d' % (
    len(new_nodes), len(new_links), len(d['nodes']), len(d['links']), d['last_node_id'], d['last_link_id']))
