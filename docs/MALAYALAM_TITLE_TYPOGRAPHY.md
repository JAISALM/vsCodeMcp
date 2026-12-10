# Malayalam title typography — style rules (author-approved, 2026-12-10)

Reference final: `F:\pp_title_design\cartoon_vector\author_final_PP_dp.png`
(the author's own edit of the agent-built title; declared FINAL, see DECISIONS D430).
Round-crop verified: content max radius 392 px vs 512 px safe; content bbox
(158,344)-(899,684), width frac 0.72.

Rules distilled from comparing the author's final against the agent's flat and
vintage builds. Author's words: "this is how we should make typography in
malayalam, simple and elegant" — against the agent builds reading "dark and
verbiage".

## Principles

1. **One treatment per element.** Each glyph/prop gets exactly one surface
   treatment: a solid fill plus one soft offset shade. Never stack outline +
   offset shadow + hatch + cel-shade + pattern + emboss on the same element.
2. **High-key value.** Paper stays light cream; contours are thin sepia/brown,
   not heavy black; offset shadows are muted (dark green / sepia), never pure
   ink. Nothing in the composition may read "dark" at thumbnail size.
3. **Halo separation.** A thin cream/white contour around the whole title
   silhouette lifts it off a textured background. Separate by edge contrast,
   not by thickening outlines.
4. **Restrained margin ornament.** Decor (corner frame line-art, tiny floral
   asterisks, faint street sketches) is thin line-art, sparse, and lives in
   the margins. Ornament never competes with the word for weight.
5. **Whitespace is composition.** The title is a middle band with generous air
   above and below; margins carry the decoration so the center stays clean.
6. **Simplified iconography.** Props stay simple enough to read at 128 px:
   ringed-band snake (not diamond scales), striped-disc coin, plain arc ladder.
   Fewer details = elegance at profile size.
7. **Background is texture, not pattern.** The snakes-and-ladders board sits
   at ≤ ~15% contrast above the paper: a mood, not a second message.
8. **The glyph is the hero.** Letterforms stay clean and instantly readable;
   no effect may be strong enough to obscure the conjuncts.

## Mechanical rules for any future build

- Max **2** surface effects per element (fill + shade, OR fill + pattern).
- Contours: thin sepia stroke; reserve heavy black only for tiny accent details.
- Always render a cream halo ring (~4–6 px at 1024) around the title silhouette.
- Ornament: line-art only, margins only, ≤ 5 placements per canvas.
- Background/board contrast ceiling: ≤ 15% above paper value.
- Verify every design at a **128 px thumbnail** AND a round crop
  (content max radius ≤ 0.88 × crop radius) before calling it done.

## What failed (recorded so it is not repeated)

- Effect stacking per element (ink outline + black offset shadow + diagonal
  hatch + cel-shade + diamond scales + coin emboss) = visual verbiage; edges
  clog at small sizes.
- Low-key palette (black outlines, black shadows, corner vignette, prominent
  pastel board) = the whole frame reads dark; title merges with background.
- Ornament at subject weight (sunburst rays, sparkles, dashed coin rings)
  competes with the word instead of framing it.