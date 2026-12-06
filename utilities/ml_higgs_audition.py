"""Malayalam TTS audition — Higgs Audio v3 via TTS-Audio-Suite native engine (standalone, no ComfyUI).
usage: D:\tts-higgs\Scripts\python.exe ml_higgs_audition.py [--ref <ref.wav>] [--ref-text <transcript.txt>] [--out <dir>]
The pack implements the higgs_multimodal_qwen3 architecture natively (engines/higgs_audio_v3/native.py)
on a transformers-5 runtime (Qwen3 backbone), so no ComfyUI workflow and no D192 violation.
Pass 1: plain narration of two Kerala sentences. Pass 2 (with --ref): zero-shot clone in the reference voice.
"""
import argparse, importlib.util, sys, types
from pathlib import Path

import torch, soundfile as sf

SUITE = Path(r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\custom_nodes\TTS-Audio-Suite")
ENGINE_DIR = SUITE / "engines" / "higgs_audio_v3"
MODEL_DIR = Path(r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models\TTS\higgs_audio_v3")

SENTENCES = [
    "കേരളം ഈ വർഷം എസ്എസിൽസി ഫലത്തിൽ 99.07 ശതമാനം നേടി.",
    "പത്തനംതിട്ട ജില്ല 99.73 ശതമാനത്തോടെ ആദ്യ സ്ഥാനത്ത് എത്തി.",
]


def _stub_folder_paths():
    # The pack's downloader module imports ComfyUI's folder_paths at import time.
    # We pass model_path explicitly (weights already on disk), so a minimal stub
    # with the models_dir attribute satisfies the import without ComfyUI running.
    if "folder_paths" not in sys.modules:
        import os as _os
        fp = types.ModuleType("folder_paths")
        _models = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\models"
        fp.models_dir = _models
        fp.folder_names_and_paths = {"TTS": [[_os.path.join(_models, "TTS")], set()]}
        def _add(folder_type, path, is_default=True):
            entry = fp.folder_names_and_paths.setdefault(folder_type, [[], set()])
            if path not in entry[0]:
                entry[0].append(path)
        fp.add_model_folder_path = _add
        fp.get_system_user_directory = lambda name: _os.path.join(_os.path.expanduser("~"), ".tts_audio_suite")
        sys.modules["folder_paths"] = fp
    # The pack also imports its own utils package (utils.hf_download_logging) —
    # make the suite root importable so `import utils...` resolves.
    if str(SUITE) not in sys.path:
        sys.path.insert(0, str(SUITE))


def load_engine_pkg():
    _stub_folder_paths()
    spec = importlib.util.spec_from_file_location(
        "h3pkg", str(ENGINE_DIR / "__init__.py"), submodule_search_locations=[str(ENGINE_DIR)])
    mod = importlib.util.module_from_spec(spec)
    sys.modules["h3pkg"] = mod
    spec.loader.exec_module(mod)
    return importlib.import_module("h3pkg.higgs_audio_v3")


def tensor_to_wav(t, sr, path):
    t = t.detach().float().cpu()
    if t.ndim == 2:
        if t.shape[0] in (1, 2) and t.shape[1] > t.shape[0]:
            t = t[0] if t.shape[0] == 1 else t[:1].mean(0)
        else:
            t = t.T[:, 0] if t.shape[1] in (1, 2) else t[0]
    sf.write(str(path), t.numpy(), sr)
    print(f"wrote {path}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="", help="reference wav (mono 24k) for the clone pass")
    ap.add_argument("--ref-text", default="", help="word-exact transcript of the reference")
    ap.add_argument("--out", default=r"D:\models\shorts\remotion\out\ml_audition")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    hv = load_engine_pkg()
    eng = hv.HiggsAudioV3Engine(model_path=str(MODEL_DIR), device="cuda")

    for i, text in enumerate(SENTENCES):
        wav, sr = eng.generate(text, seed=7)
        tensor_to_wav(wav, sr, out / f"higgs_plain_s{i + 1}.wav")

    if args.ref:
        ref_wav = torch.load(args.ref) if args.ref.endswith(".pt") else None
        if ref_wav is None:
            import torchaudio
            w, sr0 = torchaudio.load(args.ref)
            ref_wav = w
        ref_text = Path(args.ref_text).read_text(encoding="utf-8") if args.ref_text else ""
        for i, text in enumerate(SENTENCES):
            wav, sr = eng.generate(text, reference_audio={"waveform": ref_wav, "sample_rate": sr0},
                                   reference_text=ref_text, seed=7)
            tensor_to_wav(wav, sr, out / f"higgs_clone_s{i + 1}.wav")
    eng.cleanup()
    print("HIGGS AUDITION DONE")


if __name__ == "__main__":
    main()