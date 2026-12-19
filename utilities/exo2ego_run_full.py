# -*- coding: utf-8 -*-
r"""
EXO2EGO ONE-CLICK RUNNER (author run, 06:00-18:00 IST window)
==============================================================
Adapted 1:1 from the 4090 handoff's production chain:
  reference_scripts/nganu_right_3x_full_orchestrator.py  (chunk loop + protected chain + assembly)
  reference_scripts/prepare_nganu_right_2x.py            (2x accelerate + per-chunk cuts + masks)
  reference_scripts/restore_rife.py                      (RIFE49 speed restore)
  reference_scripts/finalize.py                          (queue check + /free + original audio mux + verify)

You (author) provide:
  1. The clip is already in input\ (parava_middle_guy.mp4)
  2. ONE mask PNG in input\ :  EXO2EGO_mask.png
     - paint the PERSON WHITE (standard), everything else black/transparent
     - any resolution is fine (script resizes to 1280x768 and writes the pack's
       alpha convention: person = TRANSPARENT alpha-0 — LoadImage exports
       MASK = 1.0 - alpha (nodes.py L1772) and Exo2EgoPrepare seeds its tracker
       from torch.where(mask>0.5), so the person must be the transparent region)
     - optional per-chunk overrides: EXO2EGO_mask_c01.png / c02 / c03
  3. Run the .bat ONCE in the 06:00-18:00 IST window. Walk away.

Script does (all verified from the handoff's measured run, 4677.6s/13 chunks on 4090):
  accelerate 2x -> auto windows (73f, stride 51) -> per-chunk ComfyUI run with
  PROTECTED latent carry (ExoLoadAVLatent + ExoProtectedCarry + ExoProtectedRestore,
  seam verified by torch.equal on 7 latent frames) -> assembly (no gaps/no dups,
  frame count verified) -> RIFE49 restore to original length -> original audio mux
  -> ONE final MP4 in output\.

Resume-safe: status.json tracks verified parts; re-running reuses finished chunks.
D192 respected: THIS SCRIPT IS THE AUTHOR'S RUNNER — the agent does not queue prompts.
"""
import copy, json, os, sys, time, subprocess, traceback, importlib.util
from pathlib import Path

import requests

# ============================ CONFIG ============================
COMFY    = Path(r'E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI')
URL      = 'http://127.0.0.1:8188'
SOURCE   = COMFY / 'input' / 'parava_middle_guy.mp4'
PREFIX   = 'EXO2EGO_parava_protected'

SPEED    = 2          # 2x trick: generate at 2x speed, RIFE restores (his: "speed up before, slow down after")
CHUNK    = 73         # frames per window (his recipe)
STRIDE   = 51         # window stride (his recipe, overlap 22)
W, HPAD, PADTOP = 1280, 768, 24    # his pad geometry (output 1280x768, crop 720)
FINAL_W, FINAL_H = 1280, 720

TEMPLATE = Path(r'D:\models\vsCodeMcp\session_tmp\exo2ego_chunk1_api.json.api.bak')
JOB      = Path(r'D:\models\vsCodeMcp\session_tmp\exo2ego_parava_job')
STATUS   = JOB / 'status.json'

FFMPEG  = r'D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build\bin\ffmpeg.exe'
FFPROBE = r'D:\ffmpeg\ffmpeg-2025-08-25-git-1b62f9d3ae-full_build\bin\ffprobe.exe'
RIFE_CKPT = COMFY / 'custom_nodes' / 'ComfyUI-Frame-Interpolation' / 'ckpts' / 'rife' / 'rife49.pth'
RIFE_ARCH = COMFY / 'custom_nodes' / 'ComfyUI-Frame-Interpolation' / 'vfi_models' / 'rife' / 'rife_arch.py'

CLIENT_ID = 'exo2ego-parava-protected-1'
CHUNK_TIMEOUT_S = 60 * 60     # hard cap per chunk (his 4090 pace ~350-600s/chunk)
REQUIRED_FREE_VRAM_BYTES = 24 * 1024**3   # his proven environment (24GB 4090) — do not start under this
FORCE = '--force' in sys.argv
# ================================================================

import torch
from safetensors.torch import load_file
import numpy as np, cv2


def log(msg):
    print(msg, flush=True)


def write_status(data):
    JOB.mkdir(parents=True, exist_ok=True)
    tmp = STATUS.with_suffix('.tmp')
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    os.replace(tmp, STATUS)


def probe(path):
    z = subprocess.run([FFPROBE, '-v', 'error', '-select_streams', 'v:0',
                        '-show_entries', 'stream=nb_frames,width,height,r_frame_rate,duration', '-of', 'json', str(path)],
                       capture_output=True, text=True, check=True)
    return json.loads(z.stdout)['streams'][0]


def has_audio(path):
    z = subprocess.run([FFPROBE, '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv', str(path)],
                       capture_output=True, text=True, check=True)
    return 'audio' in z.stdout


def camera_first_valid():
    """Ground-truth trackability signal: the camera stage's own valid[] array.
    Returns the first frame index where valid is True, or None if no camera output exists yet.

    Measured 12-19 (failed run, output/exo2ego/exo2ego_da28da4ce6a6ce8e/.../camera/ego_cameras.npz):
    the Mbappe clip's opening frames are a tiny bottom-left sliver -> head fitting gets 0 samples ->
    ego_c2w[0,0] is NaN -> valid[0]=False -> render stage raises at stages.py:155
    ('The first selected frame needs a valid camera for the lattice anchor'). The ONLY reliable
    'is this frame trackable' signal is the camera stage's valid[] (saved stages.py:129, loaded
    stages.py:152). The output folder name is a CONTENT HASH (nodes.py _video_name =
    'exo2ego_'+sha256(frames+shape)[:16]), so it cannot be derived from the chunk filename — glob
    the most recent camera output instead. Measured on the failed run: valid shape (1,73),
    first_valid=9, 31/73 valid, ego_c2w[0,0] NaN."""
    import glob as _glob
    cands = _glob.glob(str(COMFY / 'output' / 'exo2ego' / '*' / '*' / 'camera' / 'ego_cameras.npz'))
    if not cands:
        return None
    latest = max(cands, key=os.path.getmtime)
    try:
        d = np.load(latest)
        v = d['valid']
        row = v[0] if v.ndim == 2 else v
        idx = np.where(row)[0]
        return int(idx[0]) if len(idx) else None
    except Exception:
        return None


def server_up():
    try:
        r = requests.get(URL + '/system_stats', timeout=10)
        return r.ok, r.json()
    except Exception as e:
        return False, str(e)


def preflight_assets():
    """Verify every pack asset file the stages need, BEFORE any chunk is queued.

    Measured 12-19 08:08 (run-4): the body stage crashed mid-run on a missing asset
    (models/exo2ego/body/sam3/sam3.pt — the resolver common.asset('body') expects the
    weights under a `body/` subdirectory). This gate lists EVERY required file and fails
    in 2 s with the complete missing set, so 'file not found mid-run' becomes a
    preflight failure with the exact list."""
    mf = COMFY / 'models' / 'exo2ego'
    required = [
        'body/sam3/sam3.pt',
        'body/sam-3d-body-dinov3/model.ckpt',
        'body/sam-3d-body-dinov3/model_config.yaml',
        'body/sam-3d-body-dinov3/assets/mhr_model.pt',
        'body/moge-2-vitl-normal/model.pt',
        'body-models/smplx/SMPLX_NEUTRAL.npz',
        'pi3x/model.safetensors',
        'pi3x/config.json',
        'moge-2-vitl-normal/model.pt',
        'h3/minimax_h3_ref2va_pruned_int8_convrot.safetensors',
        'h3/minimax_h3_video_vae_int8_convrot.safetensors',
        'h3/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors',
    ]
    det = COMFY / 'models' / 'detection'
    required_det = ['sam3d_body_SMPLX_NEUTRAL.npz', 'sam3d_body_mhr_model.pt']
    missing = [str(mf / r) for r in required if not (mf / r).exists()]
    missing += [str(det / r) for r in required_det if not (det / r).exists()]
    if missing:
        raise RuntimeError(
            'PACK ASSETS MISSING (run-4 class of failure, caught in preflight):\n  - '
            + '\n  - '.join(missing)
            + '\nACTION: place the files, or link them — the resolver common.asset() expects '
            'models/exo2ego/body/{sam3,sam-3d-body-dinov3}, models/exo2ego/body-models/smplx, '
            'models/detection/{sam3d_body_SMPLX_NEUTRAL.npz,sam3d_body_mhr_model.pt} (SETUP LOG item 17)')
    log(f'pack assets OK ({len(required) + len(required_det)}/{len(required) + len(required_det)} stage files present)')


def server_start_info():
    """(pid, epoch_seconds) of the process LISTENING on :8188 — else (None, None).

    Measured 12-19 07:48: Python holds custom-node code IN MEMORY from server start;
    patching pack/engine files on disk does NOT affect an already-running server (the
    run-2 traceback proved it: file line 102 = 'try:' while the OLD unpatched line executed).
    This gate turns that class of failure from a 60 s mid-run crash into a 2 s preflight
    with the exact action to take."""
    ps = (
        "$c = Get-NetTCPConnection -LocalPort 8188 -State Listen -ErrorAction SilentlyContinue | Select-Object -First 1; "
        "if ($c) { $p = Get-CimInstance Win32_Process -Filter ('ProcessId=' + $c.OwningProcess); "
        "Write-Output ([string]$p.ProcessId + '|' + $p.CreationDate.ToString('o')) }"
    )
    try:
        r = subprocess.run(['powershell', '-NoProfile', '-Command', ps], capture_output=True, text=True, timeout=25)
        line = next((l.strip() for l in r.stdout.splitlines() if '|' in l), None)
        if not line:
            return None, None
        pid_s, created = line.split('|', 1)
        import datetime as _dt
        return int(pid_s), _dt.datetime.fromisoformat(created).timestamp()
    except Exception:
        return None, None


def preflight():
    ok, info = server_up()
    if not ok:
        raise RuntimeError(f'ComfyUI not reachable at {URL}: {info}')
    q = requests.get(URL + '/queue', timeout=10).json()
    if q.get('queue_running') or q.get('queue_pending'):
        raise RuntimeError('ComfyUI queue is NOT empty — wait for it to drain (or cancel your UI jobs) before starting.')
    dev = info.get('devices', [{}])[0]
    free = int(dev.get('vram_free', 0))
    log(f'VRAM free: {free/1024**3:.1f} GB (required >= {REQUIRED_FREE_VRAM_BYTES/1024**3:.0f} GB)')
    if free < REQUIRED_FREE_VRAM_BYTES and not FORCE:
        raise RuntimeError(
            f'VRAM free {free/1024**3:.1f} GB < {REQUIRED_FREE_VRAM_BYTES/1024**3:.0f} GB. Close Brain + heavy Brave tabs '
            f'(they hold ~26 GB right now), then re-run. Pass --force to override at your own risk (VRAM thrash = the failure mode we already hit).')
    # D493 window check (Asia/Kolkata 06:00-18:00)
    import zoneinfo
    now = time.strftime('%H:%M', time.localtime())  # machine is IST
    h = int(now.split(':')[0])
    if not (6 <= h < 18) and not FORCE:
        raise RuntimeError(f'Current time {now} IST is outside the 06:00-18:00 run window (D493). Pass --force to override.')
    # template integrity (D291: assert, don't assume)
    t = json.loads(TEMPLATE.read_text(encoding='utf-8'))
    need = {'3', '4', '5', '7', '8', '9', '10', '12', '14', '18', '21', '27', '29', '32', '38', '39', '40', '49', '60', '61', '62', '90'}
    missing = need - set(t.keys())
    if missing:
        raise RuntimeError(f'Template missing nodes: {sorted(missing)}')
    if t['32']['inputs'].get('person_mask') != ['60', 1]:
        raise RuntimeError(f'Node 32 person_mask not wired to LoadImage MASK: {t["32"]["inputs"].get("person_mask")}')
    if not RIFE_CKPT.exists() or not RIFE_ARCH.exists():
        raise RuntimeError('RIFE assets missing (rife49.pth / rife_arch.py)')
    # SERVER CODE FRESHNESS (measured 12-19 07:48: run-2 crashed on code the SERVER had in memory
    # from BEFORE the on-disk patch — Python keeps custom-node code until the server restarts).
    pid, started = server_start_info()
    if pid:
        pack_files = [
            COMFY / 'custom_nodes/ComfyUI-Exo2Ego/nodes.py',
            COMFY / 'custom_nodes/ComfyUI-Exo2Ego/third_party/engine/EgoX/datasets/davis/video.py',
            COMFY / 'custom_nodes/ComfyUI-Exo2Ego/src/casual_exo2ego/common.py',
        ]
        newest = max(p.stat().st_mtime for p in pack_files if p.exists())
        if newest > started + 60:
            raise RuntimeError(
                'SERVER IS RUNNING STALE PACK CODE: the ComfyUI server (PID '
                f'{pid}, started {time.strftime("%H:%M:%S", time.localtime(started))}) predates an on-disk '
                f'pack/engine patch (newest pack file changed {time.strftime("%H:%M:%S", time.localtime(newest))}). '
                'Python keeps custom-node code in memory from server start — patching files alone does NOT '
                'apply to an already-running server. ACTION: restart ComfyUI (close + relaunch the app), '
                'then re-run this .bat. Nothing else needs to change.')
        log(f'server code freshness OK (PID {pid}, started {time.strftime("%H:%M:%S", time.localtime(started))}, newest pack file {time.strftime("%H:%M:%S", time.localtime(newest))})')
    else:
        log('NOTE: could not determine :8188 server start time — freshness gate skipped')
    preflight_assets()
    log('PREFLIGHT OK (server up, queue empty, VRAM ok, template intact, RIFE assets present, pack assets complete)')


def _head_trim(acc, stem, nb):
    """Head-trim gate: the camera stage's valid[] is the ONLY ground-truth 'is this frame trackable'
    signal. If the first valid frame is > 0, the clip's opening is degenerate (tiny sliver -> head
    fitting gets 0 samples -> ego_c2w NaN -> render stage raises at stages.py:155 'The first selected
    frame needs a valid camera for the lattice anchor'). Re-cut the accelerated clip dropping frames
    0..SKIP-1 into a SEPARATE trimmed file. Delete stale chunk cuts + reset status.json so the changed
    content re-chunks cleanly. Measured 12-19: SKIP=9 (camera valid[] first_valid=9, 31/73 valid,
    ego_c2w[0,0] NaN).

    IDEMPOTENCY (re-run safety): the trimmed clip is checked FIRST, by deterministic name, BEFORE
    camera_first_valid() is consulted. On a re-run the camera npz on disk is from the ALREADY-TRIMMED
    chunk video, so camera_first_valid() would read 0 and wrongly hand back the UNTRIMMED clip —
    desyncing acc_nb from the chunk cuts (which were made from the trimmed clip) and corrupting the
    assembly trims. Reusing the existing trimmed file by name avoids that entirely."""
    trimmed = COMFY / 'input' / f'{stem}_2x_24fps_ht.mp4'
    if trimmed.exists():
        info = probe(trimmed)
        if (info.get('width') == W and info.get('height') == 720 and info.get('r_frame_rate') == '24/1'):
            log(f'HEAD-TRIM reuse: {trimmed.name} ({info.get("nb_frames")} f, head-trimmed)')
            return trimmed, int(info['nb_frames'])
    skip = camera_first_valid()
    if skip is None or skip <= 0:
        return acc, nb
    # Re-cut: drop frames 0..skip-1, retime to start at 0. Same codec params as the accelerate step.
    vf = f"trim=start_frame={skip},setpts=PTS-STARTPTS"
    r = subprocess.run([FFMPEG, '-hide_banner', '-loglevel', 'error', '-y', '-i', str(acc),
                        '-vf', vf,
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(trimmed)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('Head-trim failed: ' + (r.stderr or r.stdout)[-2000:])
    info = probe(trimmed)
    new_nb = int(info['nb_frames'])
    log(f'HEAD-TRIM: dropped first {skip} degenerate frames (camera valid[] first_valid={skip}) -> {trimmed.name} = {new_nb} f @24fps')
    # Delete stale chunk cuts + reset status.json (the accelerated clip changed).
    # Chunk cuts live in COMFY/input as {PREFIX}_cNN.mp4 (step_chunks_cuts L368-370) and are NOT
    # re-cut while they exist (L371-372 reuse guard), so they MUST be deleted here.
    for c in (COMFY / 'input').glob(f'{PREFIX}_c*.mp4'):
        c.unlink()
    if STATUS.exists():
        STATUS.unlink()
    return trimmed, new_nb


def step_accelerate():
    """2x speed-up of the source (his prepare): select every 2nd frame, retime to 24fps, audio atempo=2."""
    stem = SOURCE.stem
    acc = COMFY / 'input' / f'{stem}_2x_24fps.mp4'
    src = probe(SOURCE)
    expected_nb = int(round(float(src.get('duration', 0)) * 24 / SPEED)) or (int(src['nb_frames']) // SPEED)
    if acc.exists():
        info = probe(acc)
        if (info.get('width') == W and info.get('height') == 720 and info.get('r_frame_rate') == '24/1'
                and int(info.get('nb_frames', 0)) == expected_nb):
            log(f'ACCELERATE reuse: {acc.name} ({info.get("nb_frames")} f @24fps)')
            return _head_trim(acc, stem, int(info['nb_frames']))
        log('Existing accelerated file is stale (wrong fps or frame count) — regenerating.')
        acc.unlink()
    # Exact 2x: fps=24 (250->240 exact resample, pts = k/24 s) + settb=1/24 (timebase represents 1/24s)
    # + select every 2nd (keeps even pts: 0,2,4,...,238 units) + setpts=PTS/2 -> 0,1,2,...,119 units
    # (exact integers, frame0 = 0.0 s, zero jitter). 120 f @24fps = 5.0 s = exactly half the 10 s source.
    # (The 25fps timebase 1/25 CANNOT represent 24fps steps — truncation produced the earlier 25/1 artifact;
    #  the N-counter variant produced a +1/24 offset — PTS/2 is exact by construction.)
    vf = f"fps=24,settb=1/24,select=not(mod(n\\,2)),setpts=PTS/2,scale={W}:720:flags=lanczos"
    r = subprocess.run([FFMPEG, '-hide_banner', '-loglevel', 'error', '-y', '-i', str(SOURCE),
                        '-vf', vf, '-af', 'atempo=2',
                        '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', str(acc)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('Accelerate failed: ' + (r.stderr or r.stdout)[-2000:])
    info = probe(acc)
    if info.get('r_frame_rate') != '24/1':
        raise RuntimeError(f'Accelerated video is not 24fps: {info}')
    nb = int(info['nb_frames'])
    log(f'ACCELERATE done: {acc.name} = {nb} f @24fps ({nb/24:.2f}s), 1280x720 (source was {int(SOURCE.stat().st_size)/1024**2:.1f} MB, 250 f @25fps)')
    return _head_trim(acc, stem, nb)


def mask_for(i, total):
    """Pick the author's mask for chunk i (per-chunk file wins; else the single mask)."""
    inp = COMFY / 'input'
    per = inp / f'EXO2EGO_mask_c{i:02d}.png'
    single = inp / 'EXO2EGO_mask.png'
    return per if per.exists() else single


def step_masks(total):
    """Convert author's white-person mask(s) to the pack's alpha convention. LoadImage exports
    MASK = 1.0 - alpha (nodes.py L1772) and Exo2EgoPrepare seeds its tracker from torch.where(
    mask>0.5) -> selects alpha < 0.5, so the PERSON must be the TRANSPARENT (alpha-0) region
    inside the 24..744 content band; background + padding stay OPAQUE (alpha-255)."""
    inp = COMFY / 'input'
    outnames = {}
    for i in range(1, total + 1):
        src = mask_for(i, total)
        if not src.exists():
            raise RuntimeError(
                f'Missing mask for chunk {i}. Provide ONE mask at {inp}\\EXO2EGO_mask.png '
                f'(paint the PERSON white, rest black/transparent) or per-chunk EXO2EGO_mask_c{i:02d}.png')
        img = cv2.imread(str(src), cv2.IMREAD_UNCHANGED)
        if img is None or img.shape[0] < 64 or img.shape[1] < 64:
            raise RuntimeError(f'Mask unreadable or too small: {src.name}')
        if img.ndim == 3 and img.shape[2] == 4:
            a = img[:, :, 3].astype(np.float32) / 255.0
            person = (a < 0.5)  # transparent = person (author's photo-cutout with alpha)
        else:
            bgr = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) if (img.ndim == 3 and img.shape[2] == 3) else img
            person = bgr > 32  # ANY non-black region = person — white-on-black canvas, photo cutout +
                               # black fill (dark red jersey ~66 gray), fill noise stays <32
        if not person.any():
            raise RuntimeError(f'Mask {src.name}: no person region found (keep the person visible, fill the rest BLACK)')
        person = cv2.resize((person * 255).astype(np.uint8), (W, HPAD), interpolation=cv2.INTER_NEAREST) > 32
        # Largest connected component (his prepare's own logic: masks.npz -> largest CC) — kills stray noise
        n_cc, labels, stats, _ = cv2.connectedComponentsWithStats(person.astype(np.uint8), 8)
        if n_cc > 2:
            largest = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
            person = labels == largest
        content = person[PADTOP:HPAD - PADTOP, :]   # the 720-row content band (rows 24..744)
        if not content.any():
            raise RuntimeError(f'Mask {src.name}: person lies outside the 24..744 content band — paint it inside the frame body')
        # person_mask polarity (CORRECTED 12-19, root-caused): LoadImage (nodes.py L1772) exports
        # MASK = 1.0 - alpha (the INVERSE of alpha), and Exo2EgoPrepare seeds its tracker from
        # torch.where(mask>0.5) -> that selects where alpha < 0.5, i.e. the TRANSPARENT region.
        # So the PERSON must be the TRANSPARENT (alpha-0) region; background + padding stay OPAQUE
        # (alpha-255 -> MASK=0 -> never selected). The earlier "person=alpha-255" polarity made
        # mask>0.5 select the BACKGROUND -> full-frame seed_box -> camera verify failure.
        rgba = np.zeros((HPAD, W, 4), dtype=np.uint8)
        rgba[:, :, 3] = 255  # background + padding opaque (MASK=0, not selected)
        rgba[PADTOP:HPAD - PADTOP, :, 3] = np.where(content, 0, 255).astype(np.uint8)  # person transparent (MASK=1, selected)
        out = inp / f'EXO2EGO_packmask_c{i:02d}.png'
        if not cv2.imwrite(str(out), rgba):
            raise RuntimeError('Mask write failed')
        outnames[i] = out.name
        log(f'MASK c{i:02d}: {src.name} -> {out.name} (person px={int(person[PADTOP:HPAD-PADTOP,:].sum())})')
    return outnames


def step_chunks_cuts(acc, total):
    """Per-chunk 73f cuts (his prepare: trim + tpad-clone tail + pad 1280x768), from the 1280x720 accelerated video."""
    inp = COMFY / 'input'
    for i in range(1, total + 1):
        out = inp / f'{PREFIX}_c{i:02d}.mp4'
        if out.exists():
            continue
        start = (i - 1) * STRIDE
        vf = (f"trim=start_frame={start}:end_frame={start+CHUNK},setpts=PTS-STARTPTS,"
              f"tpad=stop_mode=clone:stop_duration=3,pad={W}:{HPAD}:0:{PADTOP}:black")
        r = subprocess.run([FFMPEG, '-hide_banner', '-loglevel', 'error', '-n', '-i', str(acc),
                            '-vf', vf, '-frames:v', str(CHUNK), '-an', '-c:v', 'libx264', '-preset', 'veryfast',
                            '-crf', '16', '-pix_fmt', 'yuv420p', str(out)],
                           capture_output=True, text=True)
        if r.returncode != 0 or not out.exists():
            raise RuntimeError(f'Chunk cut {i} failed: ' + (r.stderr or r.stdout)[-1500:])
        info = probe(out)
        if info.get('nb_frames') != str(CHUNK) or info.get('width') != W or info.get('height') != HPAD:
            raise RuntimeError(f'Chunk cut {i} bad: {info}')
    log(f'CHUNK CUTS ready: {total} x {CHUNK}f @1280x{HPAD} in input\\')


def graph_for(i, prev, masks, template):
    g = copy.deepcopy(template)
    tag = f'{PREFIX}_c{i:02d}'
    g['38']['inputs']['file'] = f'{PREFIX}_c{i:02d}.mp4'
    g['60']['inputs']['image'] = masks[i]
    g['12']['inputs']['filename_prefix'] = tag
    g['90']['inputs']['filename_prefix'] = tag
    if prev:
        g['91'] = {'class_type': 'ExoLoadAVLatent', 'inputs': {'filename': Path(prev).name}}
        g['170'] = {'class_type': 'ExoProtectedCarry', 'inputs': {'conditioning': ['49', 0],
                                                                  'target_latent': ['49', 1],
                                                                  'source_latent': ['91', 0],
                                                                  'context_frames': 22}}
        g['14']['inputs']['conditioning'] = ['170', 0]
        g['9']['inputs']['latent_image'] = ['170', 1]
        g['171'] = {'class_type': 'ExoProtectedRestore', 'inputs': {'sampled_latent': ['9', 0],
                                                                    'protected_latent': ['170', 1],
                                                                    'source_latent': ['91', 0],
                                                                    'context_frames': 22}}
        g['90']['inputs']['latent'] = ['171', 0]
    return g


def validate_part(video, latent, prev):
    info = probe(video)
    if info.get('nb_frames') != str(CHUNK) or info.get('width') != W or info.get('height') != HPAD:
        raise RuntimeError('Unexpected chunk output ' + str(info))
    current = load_file(str(latent), device='cpu')
    if prev:
        prior = load_file(str(prev), device='cpu')
        if not torch.equal(prior['video'][:, :, -7:], current['video'][:, :, :7]):
            raise RuntimeError('PROTECTED latent overlap does not match (seam broken)')
    return info


def step_chunks(total, masks, acc_nb):
    state = {'state': 'running', 'total': total, 'started': time.strftime('%Y-%m-%d %H:%M:%S'), 'parts': [], 'server': URL}
    if STATUS.exists():
        old = json.loads(STATUS.read_text(encoding='utf-8'))
        if old.get('state') == 'complete':
            log('Already complete: ' + str(old.get('final')))
            return old
        if old.get('prompt_id'):
            raise RuntimeError('Previous run has an unresolved prompt; inspect queue/history before resuming.')
        # MERGE onto the fresh defaults, never replace: a stale/old-schema status file
        # (e.g. state=failed with no 'parts' key) must not drop required keys (measured 12-19:
        # stale file -> state=old -> KeyError 'parts' on the first chunk).
        known = {k: v for k, v in old.items() if k in state}
        if 'total' in known and known['total'] != total:
            log(f'WARN: stale status total={known["total"]} != {total} — ignoring its parts (schema/clip changed)')
            known.pop('total')
        state.update(known)
        state['state'] = 'running'
        state['parts'] = [p for p in (old.get('parts') or []) if isinstance(p, dict) and p.get('video') and p.get('latent')]
        if state['parts']:
            log(f'RESUME: reusing {len(state["parts"])}/{total} verified part(s) from previous status')
    template = json.loads(TEMPLATE.read_text(encoding='utf-8'))
    prev = None
    lat_dir = COMFY / 'output' / 'exo2ego_protected_latents'

    for i in range(1, total + 1):
        if i <= len(state['parts']):
            rec = state['parts'][i - 1]
            validate_part(rec['video'], rec['latent'], prev)
            prev = rec['latent']
            log(f'REUSE {i:02d}/{total}')
            continue
        tag = f'{PREFIX}_c{i:02d}'
        g = graph_for(i, prev, masks, template)
        JOB.mkdir(parents=True, exist_ok=True)
        (JOB / f'workflow_{i:02d}.json').write_text(json.dumps(g, ensure_ascii=False, indent=2), encoding='utf-8')
        log(f'START {i:02d}/{total}  (source frames {(i-1)*STRIDE}..{min((i-1)*STRIDE+CHUNK-1, acc_nb-1)})  begin {time.strftime("%H:%M:%S")}')
        began = time.time()

        response = requests.post(URL + '/prompt', json={'prompt': g, 'client_id': CLIENT_ID}, timeout=30)
        response.raise_for_status()
        result = response.json()
        if 'prompt_id' not in result:
            raise RuntimeError(f'Prompt rejected: {result}')
        pid = result['prompt_id']
        state.update(part=i, prompt_id=pid)
        write_status(state)
        log(f'prompt queued: {pid}')

        deadline = time.time() + CHUNK_TIMEOUT_S
        while True:
            time.sleep(10)
            if time.time() > deadline:
                raise RuntimeError(f'Chunk {i} exceeded {CHUNK_TIMEOUT_S//60} min — aborting (see ComfyUI UI/logs)')
            history = requests.get(URL + f'/history/{pid}', timeout=30)
            history.raise_for_status()
            hist = history.json()
            if pid not in hist:
                continue
            data = hist[pid]
            status = data.get('status', {})
            if status.get('status_str') != 'success':
                raise RuntimeError(f'Comfy prompt failed: {json.dumps(status, ensure_ascii=False)[:5000]}')
            outputs = data.get('outputs', {}).get('12', {}).get('gifs', [])
            if len(outputs) != 1:
                raise RuntimeError('Missing video in prompt history: ' + str(outputs))
            video = Path(outputs[0]['fullpath'])
            break

        latents = sorted(lat_dir.glob(tag + '_*.safetensors'), key=lambda p: p.stat().st_mtime_ns) if lat_dir.exists() else []
        if not latents:
            raise RuntimeError(f'No saved latent for {tag}')
        latent = latents[-1]
        validate_part(video, latent, prev)
        state['parts'].append({'part': i, 'start': (i - 1) * STRIDE, 'video': str(video), 'latent': str(latent),
                               'seconds': round(time.time() - began, 1), 'prompt_id': pid})
        state.pop('prompt_id', None)
        write_status(state)
        prev = str(latent)
        log(f'COMPLETE {i:02d}/{total}  seconds={time.time()-began:.1f}  seam={"verified" if i > 1 else "n/a"}')

    log(f'ALL {total} PARTS COMPLETE — assembling.')
    return state


def assembly_trims(total, acc_nb):
    """Chunk-local frame ranges covering EXACTLY the accelerated length, no gaps, no duplicates.
    Exact-tiling algebra (strict sequential: each source frame taken exactly once):
      c1    : local 0..50                          (51f)
      middl : local 0..50                          (51f each; local 0..21 = protected copy, verified
                                                     torch.equal to the prior chunk's tail by validate_part)
      last  : local 0..(n_last-1), n_last = acc_nb - (total-1)*51  (its real length before padding)
    Verified totals: 125f/3 chunks -> 51+51+23=125 · 450f/9 -> 51*8+42=450 (the handoff's own case) · 674f/13 -> 51*12+62=674.
    Uses select=between(n,a,b) — inclusive frame indices, no trim-semantics ambiguity."""
    if total == 1:
        ranges = [(1, 0, acc_nb - 1)]
    else:
        ranges = []
        for i in range(1, total + 1):
            if i < total:
                a, b = 0, STRIDE - 1
            else:
                n_last = acc_nb - (total - 1) * STRIDE
                a, b = 0, n_last - 1
            ranges.append((i, a, b))
    total_out = sum(b - a + 1 for _, a, b in ranges)
    if total_out != acc_nb:
        raise RuntimeError(f'Assembly arithmetic broken: {ranges} -> {total_out} != {acc_nb}')
    for i, a, b in ranges:
        if not (0 <= a <= b < CHUNK and 0 <= a < CHUNK):
            raise RuntimeError(f'Range out of chunk bounds: chunk {i} local {a}..{b}')
    return ranges


def step_assemble(state, acc_nb):
    out = COMFY / 'output' / f'{PREFIX}_full.mp4'
    if out.exists():
        info = probe(out)
        if info.get('nb_frames') == str(acc_nb):
            log(f'ASSEMBLE reuse: {out.name}')
            return out
        raise RuntimeError('Existing assembly has unexpected frame count: ' + str(info))
    ranges = assembly_trims(state['total'], acc_nb)
    cmd = [FFMPEG, '-hide_banner', '-loglevel', 'error', '-y']
    for rec in state['parts']:
        cmd += ['-i', rec['video']]
    cmd += ['-i', str(SOURCE)]
    filters = []
    for idx, (i, a, b) in enumerate(ranges):
        filters.append(f"[{idx}:v]select='between(n\\,{a}\\,{b})',setpts=PTS-STARTPTS[v{idx}]")
    filters.append(''.join(f'[v{x}]' for x in range(state['total'])) +
                   f"concat=n={state['total']}:v=1:a=0,crop={FINAL_W}:{FINAL_H}:0:{PADTOP}[vout]")
    filters.append(f"[{state['total']}:a]apad[aout]")
    final = COMFY / 'output' / f'{PREFIX}_full.mp4'
    tmp = COMFY / 'output' / f'{PREFIX}_full.partial.mp4'
    cmd += ['-filter_complex', ';'.join(filters), '-map', '[vout]', '-map', '[aout]',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-b:a', '192k', '-t', f'{acc_nb/24:.6f}', '-movflags', '+faststart', str(tmp)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('Assembly failed: ' + (r.stderr or r.stdout)[-3000:])
    info = probe(tmp)
    if info.get('nb_frames') != str(acc_nb) or info.get('width') != FINAL_W or info.get('height') != FINAL_H:
        raise RuntimeError('Invalid assembled output: ' + str(info))
    tmp.replace(final)
    log(f'ASSEMBLE done: {final.name} = {acc_nb} f @24fps ({acc_nb/24:.2f}s @2x speed), {FINAL_W}x{FINAL_H} — verified')
    return final


def step_rife(accel_assembled, acc_nb):
    n_out = acc_nb * SPEED
    out = COMFY / 'output' / f'{PREFIX}_RIFE49.mp4'
    if out.exists():
        info = probe(out)
        if info.get('nb_frames') == str(n_out):
            log(f'RIFE reuse: {out.name}')
            return out
        raise RuntimeError('Existing RIFE output has unexpected frame count: ' + str(info))
    tmp = COMFY / 'output' / f'{PREFIX}_RIFE49.partial.mp4'
    if not RIFE_ARCH.exists() or not RIFE_CKPT.exists():
        raise RuntimeError('RIFE assets missing')
    spec = importlib.util.spec_from_file_location('rife_arch_standalone', str(RIFE_ARCH))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    model = mod.IFNet(arch_ver='4.7').eval().to('cuda')
    model.load_state_dict(torch.load(str(RIFE_CKPT), map_location='cuda', weights_only=True))
    capture = cv2.VideoCapture(str(accel_assembled))
    if not capture.isOpened():
        raise RuntimeError('Cannot open assembled video')

    def read_frame():
        ok, im = capture.read()
        if not ok:
            raise RuntimeError('Unexpected end of assembled video')
        rgb = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        return torch.from_numpy(np.ascontiguousarray(rgb)).permute(2, 0, 1).unsqueeze(0).to('cuda', dtype=torch.float32) / 255.0

    a, b = read_frame(), read_frame()
    current = 0
    args = [FFMPEG, '-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24',
            '-s', f'{FINAL_W}x{FINAL_H}', '-r', '24', '-i', 'pipe:0', '-an', '-c:v', 'libx264', '-preset',
            'veryfast', '-crf', '16', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', str(tmp)]
    p = subprocess.Popen(args, stdin=subprocess.PIPE)
    begin = time.monotonic()
    try:
        with torch.inference_mode():
            for n in range(n_out):
                x = n / float(SPEED)
                idx = int(x)
                alpha = x - idx
                while current < idx:
                    a, b = b, (read_frame() if current + 2 < acc_nb else b)
                    current += 1
                if alpha < 0.00001:
                    im = a
                else:
                    im = model(a, b, alpha, [8, 4, 2, 1], False, True, False)
                rgb = (im[0].clamp(0, 1).mul(255).byte().permute(1, 2, 0).cpu().numpy())
                p.stdin.write(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR).tobytes())
                if (n + 1) % 50 == 0 or n == n_out - 1:
                    log(f'RIFE {n+1}/{n_out} elapsed {time.monotonic()-begin:.1f}s')
        p.stdin.close()
        code = p.wait()
        if code != 0:
            raise RuntimeError(f'ffmpeg exited {code}')
        info = probe(tmp)
        if info.get('nb_frames') != str(n_out) or info.get('width') != FINAL_W or info.get('height') != FINAL_H:
            raise RuntimeError('Invalid RIFE output: ' + str(info))
        tmp.replace(out)
        log(f'RIFE done: {out.name} = {n_out} f @24fps ({n_out/24:.2f}s original length) — verified')
        return out
    finally:
        capture.release()
        if p.poll() is None:
            try:
                p.stdin.close()
            except Exception:
                pass
            p.terminate()
            p.wait()


def step_finalize(rife_out, n_final):
    out = COMFY / 'output' / f'{PREFIX}_final.mp4'
    if out.exists():
        raise RuntimeError('Final already exists: ' + str(out))
    q = requests.get(URL + '/queue', timeout=10).json()
    if q.get('queue_running') or q.get('queue_pending'):
        raise RuntimeError('ComfyUI busy; cannot finalize safely.')
    requests.post(URL + '/free', json={'unload_models': True, 'free_memory': True}, timeout=10).raise_for_status()
    log('Released cached model weights (ComfyUI stays open).')
    if not has_audio(SOURCE):
        raise RuntimeError('Source has no audio stream (expected one).')
    cmd = [FFMPEG, '-hide_banner', '-loglevel', 'error', '-n', '-i', str(rife_out), '-i', str(SOURCE),
           '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-af', 'apad', '-c:a', 'aac', '-b:a', '192k',
           '-t', f'{n_final/24:.6f}', '-movflags', '+faststart', str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError('Final mux failed: ' + (r.stderr or r.stdout)[-2000:])
    data = json.loads(subprocess.run([FFPROBE, '-v', 'error', '-show_entries',
                                     'stream=codec_type,width,height,r_frame_rate,nb_frames', '-of', 'json', str(out)],
                                    capture_output=True, text=True, check=True).stdout)
    video = [s for s in data['streams'] if s['codec_type'] == 'video']
    audio = [s for s in data['streams'] if s['codec_type'] == 'audio']
    if len(video) != 1 or len(audio) != 1 or video[0].get('width') != FINAL_W or video[0].get('height') != FINAL_H \
            or video[0].get('nb_frames') != str(n_final) or video[0].get('r_frame_rate') != '24/1':
        raise RuntimeError('Invalid final output: ' + str(data))
    log(f'FINAL VERIFIED: {out} = {n_final} f @24fps ({n_final/24:.2f}s), {FINAL_W}x{FINAL_H}, video+audio')
    return out


def main():
    state = {'state': 'running', 'started': time.strftime('%Y-%m-%d %H:%M:%S')}
    write_status(state)
    log('=' * 72)
    log('EXO2EGO ONE-CLICK RUN  (4090 handoff recipe, verbatim)')
    log(f'clip: {SOURCE.name} | 2x trick | 73f windows stride 51 | DMD8 + CodecOPSD66 + ego + sage')
    log('=' * 72)
    preflight()
    acc, acc_nb = step_accelerate()
    total = (acc_nb - CHUNK + STRIDE - 1) // STRIDE + 1
    log(f'WINDOWS: {total} (accelerated length {acc_nb} f)')
    masks = step_masks(total)
    step_chunks_cuts(acc, total)
    state = step_chunks(total, masks, acc_nb)
    assembled = step_assemble(state, acc_nb)
    rife_out = step_rife(assembled, acc_nb)
    final = step_finalize(rife_out, acc_nb * SPEED)
    state.update(state='complete', final=str(final), completed=time.strftime('%Y-%m-%d %H:%M:%S'))
    state.pop('part', None)
    write_status(state)
    log('=' * 72)
    log(f'COMPLETE FINAL: {final}')
    log('=' * 72)


if __name__ == '__main__':
    try:
        main()
    except Exception:
        log('FAILED ' + traceback.format_exc())
        try:
            st = json.loads(STATUS.read_text(encoding='utf-8')) if STATUS.exists() else {}
            st['state'] = 'failed'
            st['error'] = traceback.format_exc()
            write_status(st)
        except Exception:
            pass
        sys.exit(1)
