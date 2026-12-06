"""IndicF5 (ai4bharat) zero-shot clone audition — LOCAL model, MIT license, ML-native.

Stack: D:\models\ai-movie\envs\indicf5ml (py3.10, torch cu128, transformers 5.16.1)
Model: D:\models\ai-movie\models\IndicF5 (INF5Model, 1.34 GB safetensors, local)
API (model card): model(text, ref_audio_path=..., ref_text=...) -> 24 kHz audio

Smoke-test refs = the model's own example prompts + exact ref_text from the
README (Punjabi female, happy) — a cross-lingual clone test: Punjabi reference
voice speaking MALAYALAM target text (the Jaisal Cut use case).

Usage:
  python indicf5_audition.py                 # both Malayalam sentences, default ref
  python indicf5_audition.py --ref X.wav --ref-text "..."   # author ref (D387)
"""
import argparse
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

# torch.compile is a no-op passthrough in this stack (IndicF5 model.py wraps the
# vocoder in torch.compile; dynamo's fake-tensor pass breaks on torchaudio's
# MelSpectrogram filterbank -> "Tensor on device cpu is not on the expected
# device meta"). Identity compile = same math, no compiler.
import torch


def _identity_compile(*args, **kwargs):
    if args and callable(args[0]):
        return args[0]

    def deco(fn):
        return fn

    return deco


torch.compile = _identity_compile
torch._dynamo.config.disable = True

# torch 2.11's `torch._dynamo.disable` region routes torch.max/min through the
# prims backend; torchaudio 2.11's _create_triangular_filterbank mixes a 0-dim
# cpu tensor inside that region -> "Tensor on device cpu is not on the expected
# device meta". Identity disable = plain eager, no prims. (Proven both torch
# 2.11.0+cu128 + torchaudio 2.11.0+cu128.)
import torch._dynamo as _dynamo


def _identity_disable(*args, **kwargs):
    if args and callable(args[0]):
        return args[0]

    def deco(fn):
        return fn

    return deco


_dynamo.disable = _identity_disable

# torch 2.11 builtin max/min (prims-backed) crashes on torchaudio's
# `_create_triangular_filterbank` pattern `torch.max(torch.zeros(1), torch.min(a, b))`
# -> "Tensor on device cpu is not on the expected device meta". Numerically
# identical replacement using elementwise aten ops:
import torchaudio.functional as _taF


def _safe_triangular_fb(all_freqs, f_pts):
    f_diff = f_pts[1:] - f_pts[:-1]
    slopes = f_pts.unsqueeze(0) - all_freqs.unsqueeze(1)
    down_slopes = (-1.0 * slopes[:, :-2]) / f_diff[:-1]
    up_slopes = slopes[:, 2:] / f_diff[1:]
    return torch.minimum(down_slopes, up_slopes).clamp(min=0.0)


_taF._create_triangular_filterbank = _safe_triangular_fb
# melscale_fbanks resolves the name in its OWN module globals — patch the inner module too:
import torchaudio.functional.functional as _taF_inner

_taF_inner._create_triangular_filterbank = _safe_triangular_fb

# torch 2.11's new C++ istft (SpectralOps.cpp) has a "window overlap add min"
# NOLA check that misfires on this stack (standard Hann, trimmed envelope min
# 1.25, zero violations). The pure-Python reference implementation is
# BIT-IDENTICAL (verified 2026-12-06: max abs diff 0.0 vs native on 119k-sample
# output, incl. the exact checkpoint window values) and has no such check:
torch.istft = torch._refs.istft

MODEL_DIR = r"D:\models\ai-movie\models\IndicF5"
DEFAULT_REF = Path(r"D:\models\ai-movie\models\IndicF5\prompts\PAN_F_HAPPY_00001.wav")
DEFAULT_REF_TEXT = ("ਭਹੰਪੀ ਵਿੱਚ ਸਮਾਰਕਾਂ ਦੇ ਭਵਨ ਨਿਰਮਾਣ ਕਲਾ ਦੇ ਵੇਰਵੇ ਗੁੰਝਲਦਾਰ ਅਤੇ "
                    "ਹੈਰਾਨ ਕਰਨ ਵਾਲੇ ਹਨ, ਜੋ ਮੈਨੂੰ ਖੁਸ਼ ਕਰਦੇ ਹਨ।")
SENTENCES = [
    "കേരളത്തിന്റെ ചരിത്രം ആയിരം വർഷങ്ങൾക്ക് മുൻപേ തുടങ്ങിയതാണ്.",
    "ഇന്നും അത് തെളിഞ്ഞ വെള്ളവും പച്ച നിറത്തിന്റെയും ഓർമ്മയാണ്.",
]
OUT_DIR = Path(r"D:\models\shorts\remotion\out\ml_audition")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default=str(DEFAULT_REF))
    ap.add_argument("--ref-text", default=DEFAULT_REF_TEXT)
    ap.add_argument("--text", default=None, help="Custom text (overrides built-in sentences)")
    args = ap.parse_args()

    print("Loading IndicF5 (local, trust_remote_code) ...")
    from transformers import AutoModel
    model = AutoModel.from_pretrained(MODEL_DIR, trust_remote_code=True)
    print("Loaded.")

    # ROOT CAUSE FIX (proven 2026-12-06): transformers 5.16 fast-init
    # re-initializes EVERY parameter its own load_state_dict did not set — and
    # its own load sees only the `_orig_mod.`-prefixed checkpoint keys (all
    # UNEXPECTED), so it treats all 447 params as "newly initialized" and
    # overwrites whatever INF5Model.__init__ loaded. Verified 2026-12-06:
    # 447/447 loaded tensors differed from checkpoint (random-init values).
    # Loading AFTER from_pretrained returns is the safe order:
    import os as _os
    from safetensors.torch import load_file
    sd_path = _os.path.join(MODEL_DIR, "model.safetensors")
    sd = load_file(sd_path, device="cpu")
    sd = {k.replace("_orig_mod.", "", 1) if "_orig_mod." in k else k: v for k, v in sd.items()}
    missing, unexpected = model.load_state_dict(sd, strict=False)
    print(f"post-hoc weight load: {len(sd)} tensors (missing={len(missing)}, unexpected={len(unexpected)})")
    probe = model.ema_model.transformer.text_embed.text_blocks[0].grn.beta
    ref = sd["ema_model.transformer.text_embed.text_blocks.0.grn.beta"]
    win = model.vocoder.head.istft.window
    print(f"VERIFY grn.beta[0] match={torch.equal(probe, ref)} absmax={probe.abs().max().item():.6g}")
    print(f"VERIFY istft.window absmax={win.abs().max().item():.6g} (expect ~1.0)")
    if not torch.equal(probe, ref):
        raise RuntimeError("post-hoc load FAILED — weights still mismatched")

    texts = [args.text] if args.text else SENTENCES
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for i, text in enumerate(texts, 1):
        print(f"--- generating s{i}: {text[:60]}...")
        audio = model(text, ref_audio_path=args.ref, ref_text=args.ref_text)
        if isinstance(audio, (list, tuple)):
            audio = audio[0] if len(audio) else audio
        arr = np.asarray(audio)
        if arr.dtype == np.int16:
            arr = arr.astype(np.float32) / 32768.0
        out = OUT_DIR / f"indicf5_s{i}.wav"
        sf.write(str(out), arr.astype(np.float32), samplerate=24000)
        print(f"  -> {out} ({len(arr) / 24000:.1f}s)")
    print("INDICF5 AUDITION DONE")


if __name__ == "__main__":
    sys.exit(main())
