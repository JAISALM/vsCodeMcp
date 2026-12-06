# -*- coding: utf-8 -*-
"""IndicF5 debug: localize where the flat-output comes from.

Stage checks:
  1. ref audio load/normalize
  2. text -> token ids (vocab coverage)
  3. CFM.sample (ODE) -> mel stats
  4. vocoder.decode -> waveform stats (pre-normalization)
Run with the indicf5ml venv.
"""
import sys
import numpy as np
import soundfile as sf
import torch

# ---- same env patches as indicf5_audition.py ----
def _identity_compile(*args, **kwargs):
    if args and callable(args[0]):
        return args[0]
    def deco(fn):
        return fn
    return deco

torch.compile = _identity_compile
torch._dynamo.config.disable = True
import torch._dynamo as _dynamo
_dynamo.disable = _identity_compile

import torchaudio.functional as _taF

def _safe_triangular_fb(all_freqs, f_pts):
    f_diff = f_pts[1:] - f_pts[:-1]
    slopes = f_pts.unsqueeze(0) - all_freqs.unsqueeze(1)
    down_slopes = (-1.0 * slopes[:, :-2]) / f_diff[:-1]
    up_slopes = slopes[:, 2:] / f_diff[1:]
    return torch.minimum(down_slopes, up_slopes).clamp(min=0.0)

_taF._create_triangular_filterbank = _safe_triangular_fb
import torchaudio.functional.functional as _taF_inner
_taF_inner._create_triangular_filterbank = _safe_triangular_fb

torch.istft = torch._refs.istft
# ---- end patches ----

MODEL_DIR = r"D:\models\ai-movie\models\IndicF5"
REF = MODEL_DIR + r"\prompts\PAN_F_HAPPY_00001.wav"
REF_TEXT = "ਭਹੰਪੀ ਵਿੱਚ ਸਮਾਰਕਾਂ ਦੇ ਭਵਨ ਨਿਰਮਾਣ ਕਲਾ ਦੇ ਵੇਰਵੇ ਗੁੰਝਲਦਾਰ ਅਤੇ ਹੈਰਾਨ ਕਰਨ ਵਾਲੇ ਹਨ, ਜੋ ਮੈਨੂੰ ਖੁਸ਼ ਕਰਦੇ ਹਨ।"
GEN_TEXT = "കേരളത്തിന്റെ ചരിത്രം ആയിരം വർഷങ്ങൾക്ക് മുൻപേ തുടങ്ങിയതാണ്."

print("== load model")
from transformers import AutoModel
model = AutoModel.from_pretrained(MODEL_DIR, trust_remote_code=True)
dev = next(model.ema_model.parameters()).device
print("ema_model device:", dev, "cuda available:", torch.cuda.is_available())
print("== ref audio")
ref, sr = sf.read(REF, always_2d=True)
audio = torch.from_numpy(ref.T.copy()).float()
print("ref shape", tuple(audio.shape), "sr", sr, "rms", float(torch.sqrt(torch.mean(torch.square(audio)))))
target_rms = 0.1
rms = torch.sqrt(torch.mean(torch.square(audio)))
if rms < target_rms:
    audio = audio * target_rms / rms
if sr != 24000:
    import torchaudio
    audio = torchaudio.transforms.Resample(sr, 24000)(audio)
audio = audio.to(dev)

print("== text tokens")
from f5_tts.infer.utils_infer import convert_char_to_pinyin
tok = convert_char_to_pinyin([REF_TEXT + GEN_TEXT])
print("token type:", type(tok))
if isinstance(tok, (list, tuple)):
    if hasattr(tok[0], "item"):
        t = [int(x) for x in tok]
        print("len:", len(t), "first 20:", t[:20])
        print("min", min(t), "max", max(t), "unique", len(set(t)), "neg(-1) count", t.count(-1))
        # vocab size check
        emb = model.ema_model.transformer.text_embed.text_embed
        print("text_embed rows:", emb.weight.shape)
    else:
        print("len:", len(tok), "first:", str(tok[:3]))
else:
    print("value:", str(tok)[:200])

print("== sample (steps=4)")
from f5_tts.infer.utils_infer import hop_length
ref_audio_len = audio.shape[-1] // hop_length
ref_text_len = len(REF_TEXT.encode("utf-8"))
gen_text_len = len(GEN_TEXT.encode("utf-8"))
duration = ref_audio_len + int(ref_audio_len / max(ref_text_len, 1) * gen_text_len / 1.0)
print("ref_audio_len", ref_audio_len, "duration", duration)
with torch.inference_mode():
    generated, _ = model.ema_model.sample(
        cond=audio, text=[REF_TEXT + GEN_TEXT], duration=duration,
        steps=4, cfg_strength=2.0, sway_sampling_coef=-1,
    )
generated = generated.to(torch.float32)
mel = generated[:, ref_audio_len:, :]          # (B, T, n_mel)
print("generated full shape:", tuple(generated.shape))
print("mel (gen part) shape:", tuple(mel.shape))
m = mel[0]
print("mel min", float(m.min()), "max", float(m.max()), "std", float(m.std()))
print("mel unique count:", int(m.unique().numel()))
if m.unique().numel() < 50:
    print("mel values:", [float(x) for x in m.unique()][:20])
# time-axis variance (is it constant over time?)
tv = m.std(dim=1)  # per-mel-bin std over time
fv = m.std(dim=0)  # per-frame std over mels
print("per-mel-bin std over time: mean", float(tv.mean()), "max", float(tv.max()))
print("per-frame std over mels:   mean", float(fv.mean()), "max", float(fv.max()))

print("== decode")
mel_in = mel.permute(0, 2, 1)  # (B, n_mel, T)
wave = model.vocoder.decode(mel_in)
w = wave.squeeze()
print("wave shape", tuple(w.shape), "min", float(w.min()), "max", float(w.max()), "std", float(w.std()))
print("wave unique count:", int(w.unique().numel()))
