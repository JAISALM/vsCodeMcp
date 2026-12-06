"""Malayalam TTS audition — ai4bharat/indic-parler-tts, local model dir.
usage: D:\tts-ml\Scripts\python.exe ml_parler_audition.py <model_dir> <out_dir>
Generates two sentences in two narrator descriptions; concatenates per voice.
Run AFTER: HF gate agree + download (hf download ai4bharat/indic-parler-tts).
"""
import sys, subprocess, wave, struct
from pathlib import Path
import torch, soundfile as sf

MODEL = sys.argv[1] if len(sys.argv) > 1 else r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\TTS\indic-parler-tts"
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else r"D:\models\shorts\remotion\out\ml_audition")
OUT.mkdir(parents=True, exist_ok=True)

SENTENCES = [
    "കേരളം ഈ വർഷം എസ്എസിൽസി ഫലത്തിൽ 99.07 ശതമാനം നേടി.",
    "പത്തനംതിട്ട ജില്ല 99.73 ശതമാനത്തോടെ ആദ്യ സ്ഥാനത്ത് എത്തി.",
]
DESCRIPTIONS = {
    "warmfemale": "A warm female narrator speaks at a moderate, steady pace in a quiet studio, clear Malayalam accent.",
    "malesteady": "A calm male narrator speaks at a measured, steady pace in a quiet studio, clear Malayalam accent.",
}

from transformers import pipeline

pipe = pipeline("text-to-speech", model=MODEL, device="cuda", torch_dtype=torch.float16)

for tag, desc in DESCRIPTIONS.items():
    parts = []
    for i, text in enumerate(SENTENCES):
        out = pipe(text, prompt_description=desc)
        p = OUT / f"parler_{tag}_s{i + 1}.wav"
        sf.write(str(p), out["audio"], out["sampling_rate"])
        parts.append(p)
        print(f"wrote {p}")
    # concatenate per voice with 0.6s silence between sentences (ffmpeg concat)
    joined = OUT / f"parler_{tag}.wav"
    silence = OUT / f"_sil_{tag}.wav"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                    "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.6", str(silence)], check=True)
    lst = OUT / f"_list_{tag}.txt"
    lst.write_text("\n".join(f"file '{p.as_posix()}'" for p in
                             [parts[0], silence, parts[1]]), encoding="ascii")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat",
                    "-safe", "0", "-i", str(lst), "-ar", "24000", "-ac", "1", str(joined)], check=True)
    print(f"JOINED {joined}")
print("PARLER AUDITION DONE")