# Turn 913: PRODUCTION MODULE 2 = separate Refiner + Upscaler workflow (author's call:
# "refiners and upscalers can be separate workflow").
# Base = author's proven h3_face_refine_pose_test.json (native H3FaceRefine chain, 30 nodes)
# + Stage-4 finish (VAEEncode -> H3 latent upscale 1080p + 2K -> refine -> decode -> save),
# shapes copied from the validated S1_fresh build.
# Plug-and-play inputs: ONE video (any H3 clip with audio) + ref0 sheet + ref1 portrait + prompt.
import json, copy

PT  = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\h3_face_refine_pose_test.json'
S1  = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\test_h3_race3_S1_fresh.json'
OUT = r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\motion\h3_refine_upscale_production.json'

pt = json.load(open(PT, encoding='utf-8'))
d  = copy.deepcopy(pt)
s1 = json.load(open(S1, encoding='utf-8'))
s1n = {str(n['id']): n for n in s1['nodes']}

nodes = {str(n['id']): n for n in d['nodes']}

# ---------- S1_fresh race prompt (his approved blue-kit prompt) for the face-pass conditioning ----------
race_prompt = None
pnode = s1n.get('5406')
if pnode and pnode.get('widgets_values'):
    race_prompt = pnode['widgets_values'][0]
print('race prompt loaded:', bool(race_prompt), len(race_prompt or ''))

# ---------- shapes from the validated S1_fresh build ----------
VAEENC  = s1n['623']          # VAEEncode
UPSCALE = s1n['624']          # MiniMaxH3LatentUpscaleWithModel  inputs [model, samples]
REFINE  = s1n['625']          # H3RefineLatent                   inputs [upscaled, take]
DECODE  = s1n['626']          # VAEDecode
UPLDR   = s1n['600']          # LatentUpscaleModelLoader
VHSREF  = nodes['23']         # pose_test VHS save (shape + input order truth)
print('VHS 23 inputs:', [(i, x.get('name')) for i, x in enumerate(VHSREF.get('inputs', []))])
vhs_audio_in = next(i for i, x in enumerate(VHSREF['inputs']) if x['name'] == 'audio')
print('VHS audio input index:', vhs_audio_in)

next_link = max(l[0] for l in d['links']) + 1
new_nodes, new_links = [], []

def out_slot(node, idx, typ):
    outs = node.setdefault('outputs', [])
    while len(outs) <= idx:
        outs.append({'name': 'out%d' % (len(outs) + 1), 'type': typ, 'links': None})
    return outs[idx]

def add_link(fn, fs, tn, ts, typ):
    global next_link
    lid = next_link; next_link += 1
    d['links'].append([lid, fn, fs, tn, ts, typ])
    src = nodes[str(fn)] if str(fn) in nodes else next(n for n in new_nodes if n['id'] == fn)
    oo = out_slot(src, fs, typ)
    oo['links'] = oo.get('links') or []
    if lid not in oo['links']:
        oo['links'].append(lid)
    tgt = nodes[str(tn)] if str(tn) in nodes else next(n for n in new_nodes if n['id'] == tn)
    while len(tgt.get('inputs', [])) <= ts:
        tgt.setdefault('inputs', []).append({'name': 'in%d' % ts, 'type': typ, 'link': None})
    tgt['inputs'][ts]['link'] = lid
    return lid

def add_node(nid, shape, title, x, y, widgets=None, ins=None):
    n = copy.deepcopy(shape)
    n['id'] = nid
    n['pos'] = [x, y]
    n['title'] = title
    if widgets is not None:
        n['widgets_values'] = copy.deepcopy(widgets)
    n.pop('widgets_values_named', None)
    n['mode'] = 0
    n['flags'] = {}
    for i, inp in enumerate(n.get('inputs', [])):
        inp['link'] = None
    for o in n.get('outputs', []):
        o['links'] = None
    new_nodes.append(n)
    return n

# ---------- 1) single-video input: node 1 (VHS_LoadVideoPath) carries audio (out slot 2) ----------
n1  = nodes['1']
n9  = nodes['9']
n13 = nodes['13']
# find audio consumers of node 8 and their input slots
audio_consumers = [(l[3], l[4]) for l in d['links'] if l[1] == 8]
kill8 = {l[0] for l in d['links'] if l[1] == 8 or l[3] == 8}
d['nodes'] = [n for n in d['nodes'] if n['id'] != 8]
d['links'] = [l for l in d['links'] if l[0] not in kill8]
for n in d['nodes']:
    for o in n.get('outputs', []):
        if o.get('links'):
            o['links'] = [x for x in o['links'] if x not in kill8] or None
    for i in n.get('inputs', []):
        if i.get('link') in kill8:
            i['link'] = None
# re-wire: node1.audio -> each former node-8 consumer (ref_audio_0 on r2v + audio on AudioLock)
for tn, ts in audio_consumers:
    add_link(1, 2, tn, ts, 'AUDIO')
# frame_count (out slot 1) -> r2v length slot (auto-match any clip length)
length_in = next(i for i, x in enumerate(n9['inputs']) if x['name'] == 'length')
add_link(1, 1, 9, length_in, 'INT')
print('node 8 replaced by node1.audio (%d consumers) + frame_count->length@in%d' % (len(audio_consumers), length_in))

# ---------- 2) production defaults on the input + conditioning ----------
n1['widgets_values'][0] = 'AnimateDiff_00004.mp4'   # author's current "better" clip (11:59)
# prompt widget on r2v (pose_test shape: wv[0] = prompt)
if race_prompt:
    n9['widgets_values'][0] = race_prompt
print('defaults: video=AnimateDiff_00004.mp4 | prompt=%d chars | len widget stays %s (auto-linked now)' % (
    len(race_prompt or ''), n9['widgets_values'][3]))

# ---------- video VAE source (derive from node 9's vae input link — do NOT guess ids) ----------
vae_link = nodes['9']['inputs'][1]['link']
vae_src = next(l[1] for l in d['links'] if l[0] == vae_link)
assert str(vae_src) in nodes, 'video VAE source %s not found' % vae_src
print('video VAE source node:', vae_src, '(%s)' % nodes[str(vae_src)].get('type'))

# ---------- 3) STAGE 4: finish 1080p + 2K (after stitch node 22) ----------
X, Y0, DY = 1500, 100, 190
note210 = {
    'id': 210, 'type': 'Note', 'pos': [X, Y0 + 13*DY], 'size': [420, 170], 'flags': {},
    'mode': 0, 'inputs': [], 'outputs': [],
    'properties': {'Node name for S&R': 'Note'},
    'widgets_values': ['PRODUCTION MODULE 2 — REFINE + UPSCALE (separate workflow, plug-and-play)\n'
        'FEED node 1 = ANY generated H3 clip WITH AUDIO (default: AnimateDiff_00004.mp4 — your 11:59 "better" run).\n'
        'ref0 = character sheet (consistency) · ref1 = portrait (face) · prompt = the shot prompt.\n'
        'STAGE 3 (nodes 2-22) = native H3FaceRefine face fix @ base resolution (save = node 23).\n'
        'STAGE 4 (201-209) = H3 3d-conv latent upscale -> 1080p + 2K saves (audio = input clip audio).\n'
        'BYPASS stage 4 for a face-fix-only pass. Re-roll face pass = node 17 seed (42/fixed).'],
}
new_nodes.append(note210)

n200 = add_node(200, UPLDR, '4-0 H3 UPSCALER LOADER (3d-conv)', X, Y0 + 14*DY)
n201 = add_node(201, VAEENC, '4-1 ENCODE FACE-FIXED VIDEO', X, Y0 + 15*DY,
    ins=None)
add_link(22, 0, 201, 0, 'IMAGE')
add_link(vae_src, 0, 201, 1, 'VAE')
n202 = add_node(202, UPSCALE, '4-2 H3 UPSCALE -> 1080p', X, Y0 + 16*DY, widgets=[1920, 1080])
add_link(200, 0, 202, 0, 'LATENT_UPSCALE_MODEL')
add_link(201, 0, 202, 1, 'LATENT')
n203 = add_node(203, REFINE, '4-3 H3 REFINE LATENT (1080p)', X, Y0 + 17*DY)
add_link(202, 0, 203, 0, 'LATENT')
add_link(201, 0, 203, 1, 'LATENT')
n204 = add_node(204, DECODE, '4-4 DECODE 1080p', X, Y0 + 18*DY)
add_link(203, 0, 204, 0, 'LATENT')
add_link(vae_src, 0, 204, 1, 'VAE')
n205 = add_node(205, VHSREF, '4-5 SAVE 1080p MP4 (24fps + audio)', X, Y0 + 19*DY)
add_link(204, 0, 205, 0, 'IMAGE')
add_link(1, 2, 205, vhs_audio_in, 'AUDIO')
n206 = add_node(206, UPSCALE, '4-6 H3 UPSCALE -> 2K', X + 420, Y0 + 16*DY, widgets=[2560, 1440])
add_link(200, 0, 206, 0, 'LATENT_UPSCALE_MODEL')
add_link(201, 0, 206, 1, 'LATENT')
n207 = add_node(207, REFINE, '4-7 H3 REFINE LATENT (2K)', X + 420, Y0 + 17*DY)
add_link(206, 0, 207, 0, 'LATENT')
add_link(201, 0, 207, 1, 'LATENT')
n208 = add_node(208, DECODE, '4-8 DECODE 2K', X + 420, Y0 + 18*DY)
add_link(207, 0, 208, 0, 'LATENT')
add_link(vae_src, 0, 208, 1, 'VAE')
n209 = add_node(209, VHSREF, '4-9 SAVE 2K MP4 (24fps + audio)', X + 420, Y0 + 19*DY)
add_link(208, 0, 209, 0, 'IMAGE')
add_link(1, 2, 209, vhs_audio_in, 'AUDIO')

# ---------- 4) commit ----------
d['nodes'] = d['nodes'] + new_nodes
d['links'] = d['links'] + new_links
d['last_node_id'] = max(n['id'] for n in d['nodes'])
d['last_link_id'] = max(l[0] for l in d['links'])
for i, n in enumerate(d['nodes']):
    n['order'] = i
json.dump(d, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('BUILT: %s' % OUT)
print('nodes=%d links=%d last_node_id=%d last_link_id=%d' % (len(d['nodes']), len(d['links']), d['last_node_id'], d['last_link_id']))
