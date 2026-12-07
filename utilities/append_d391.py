import io
p = r'D:\models\vsCodeMcp\project-memory\DECISIONS.md'
t = io.open(p, encoding='utf-8').read()
marker = '## D390'
i = t.find(marker)
assert i > 0, 'D390 anchor not found'
entry = '''
## D391 — v3 sheet workflow = fully functional 2-stage config (Gemma layer SKIPPED) (2026-12-07 07:4x, author: "lets get the full working item … keep fully functional workflow for our testing purpose … do we need to download gemma model? if so, then lets skip that because we have gemma 31 not 26B … maybe we spill the vram")
- **Decision (author):** make `special\\H3_jaisal_v3_sheet_2stage.json` fully functional to see how the template works. The Gemma layer (nodes 77/78/79/124 = TextGenerate local-LLM analysis nodes, template-author's "Gemma" naming) = **SKIPPED** — it needs the template author's ~26B Gemma on a llama.cpp server (not installed; we have Gemma4-31B = a different model + writer-model boundary + VRAM spill if run concurrent with H3). **No download, no spill.**
- **Applied config (12-07, backup `*.bak-2026-12-07`):** ENABLE node 109 (Stage 2 Block — was bypassed = the "stage 2 inside the workflow" the author suspected missing). BYPASS: 22 (pose source — template file PS15022100122.jpg NOT in our input\\), 57/58/59 (optional prop/environment/extra-prop refs — template author's 3 sample files NOT in input\\), 77/78/79/124 (Gemma layer — skipped), 81/82/83 (Auto Gate semantic-ref passthroughs — no images to pass). The 4 concat nodes left open (88/89/90 string_b, 95 string_a) wired to node 137 ("Auto Text · Empty (for gated-off branches)" primitive = the template's own gating idiom). Validate = **0 errors, 4 harmless warnings** (109/108 IMAGE→IMAGE,MASK cosmetic; 86/87/25 unreachable = pruned, no effect).
- **Resulting runnable path:** Stage 1 (face node 16 `jaisal_portrait_00001_.png` + outfit node 21 `3c44f3cd….jpg` — both files present) → H3 3-view (13) → save 106 (`charsheet/H3_JAISAL_v3_3VIEW…`) + Stage 2 block (109) → 3PLUS1 panel sheet + final sheet (save prefixes `charsheet/H3_JAISAL_v3_STAGE2_3PLUS1` / `charsheet/H3_JAISAL_v3_SHEET_FINAL`).
- **FACT FLAGGED to author (creative = his call):** node 13's prompt still = the TEMPLATE AUTHOR's character description ("adult Korean man, navy business suit, 6 edit cells") — identity/clothing come from the ref images (16/21 = Jaisal), so the prompt/image mismatch is likely a contributor to the "plastic feel". Author to dictate/decide the prompt text.
- **Restore path:** original wiring in `.bak-2026-12-07` — when the author drops his own images into input\\ (prop/environment/extra-prop/pose) + decides on the Gemma LLM, un-bypass the corresponding nodes (22/57/58/59 + 77/78/79/124 + 81/82/83) and restore links 129/131/133/235 from the backup.
- **Status:** APPLIED + VALIDATED. Author runs (D192) — fresh tab.

'''
t = t[:i] + entry + t[i:]
io.open(p, 'w', encoding='utf-8').write(t)
print('D391 appended')
