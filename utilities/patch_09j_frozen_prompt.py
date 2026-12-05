# 09j: freeze the author-pasted PE expansion as a static prompt (node 600).
# Bypass: 555(PE)->558->459 replaced by 600(PrimitiveStringMultiline)->459 slot 0.
# PE chain (555->558) stays wired so the maker can still be run/previewed for the next character.
import json

FROZEN = """1. OVERALL CANVAS & GLOBAL RENDERING STYLE: Create one production-ready character design sheet in a 3:2 landscape composition on a warm off-white paper canvas, framed by a thin ink-black border inset 3% from every edge with small signature-gradient corner ticks carrying a diagonal band running royal blue to pure white. Divide the sheet into seven zones separated by hairline light warm gray dividers: Zone A left metadata column at x 0-18%, Zone B central hero view at x 18-62%, Zone C top-right turnaround row in the right block y 8-30%, Zone D mid-right action panel in the right block y 30-62%, Zone E bottom-left silhouette study in the lower-left quadrant, Zone F bottom-center expression study in the lower-middle strip, Zone G bottom-right detail close-up grid occupying the remaining lower-right area. Render every figure and object as high-end live-action photography with accurate human anatomy, natural skin pores and woven fabric texture, zero illustrated and zero animated qualities; only the central hero panel may carry a deep royal blue backdrop echoing the crest reference ground color with faint white dust particles. Keep one cohesive closed palette across all zones: ink black primary text, warm dark gray secondary text, warm off-white paper containers with light warm gray hairline borders, plus the single signature gradient royal blue to pure white reused consistently for the title underline, header dot icons, swatch rings and panel corner ticks.

2. LEFT METADATA COLUMN (Zone A): Set the hero title at the top of this column as "JAISAL" in high-contrast Didone display serif with ink-black fill and a thin royal-blue-to-white gradient underline; directly below set the caption "HUMAN DESIGN SHEET" in small letter-spaced uppercase sans-serif warm dark gray. Below a signature-gradient divider, stack three identity rows, each left-aligned with a small circular icon, an uppercase label and an uppercase value: hair icon with label "HAIR STYLE" and value "SHOULDER-LENGTH CURLY WAVES"; eye icon with label "EYE COLOR" and value "WARM BROWN"; stubble icon with label "FACIAL HAIR" and value "LIGHT UPPER-LIP STUBBLE". Under the rows place one horizontal row of three circular material swatches with thin royal-blue gradient borders: a dark brown hair swatch labeled "DARK BROWN HAIR", a medium tan skin swatch labeled "MEDIUM TAN SKIN", a royal blue fabric swatch labeled "ROYAL BLUE FABRIC" in regular small ink-black sans-serif.

3. CENTRAL HERO VIEW (Zone B): Render one dominant full-body figure of JAISAL standing on the deep royal blue hero backdrop, feet shoulder-width apart with weight settled evenly, head level facing the camera with a calm neutral expression matching the reference portrait. Restate every identity lock in full: shoulder-length dark brown curly hair with loose center-parted fringe and frizzy edge strands; warm brown round eyes; medium tan skin tone; light stubble across upper lip and chin; and the team kit exactly per spec: plain royal blue short-sleeve soccer jersey with no front patterns and no front numbers, the monochrome clenched raised-fist crest (solid white fill, black outline lines, thin black separator lines across knuckles and forearm inside a thin white circle) copied exactly from the reference emblem panel placed on the left chest, matching royal blue track pants with a single white stripe down each side, and clean white football boots. Light the figure with a cinematic rig: soft key light from the upper front left modeling the face, a cool rim highlight tracing the hair and shoulder against the blue backdrop, warm fill keeping shadows open. Centered caption "CENTRAL HERO VIEW" in medium-bold letter-spaced uppercase sans-serif warm dark gray preceded by a royal-blue-to-white gradient dot.

4. TOP-RIGHT TURNAROUND ROW (Zone C): Header in quotes "TURNAROUND ROW" with gradient dot; below it three full-body neutral views of the same figure at identical scale, feet planted on a thin ink-gray baseline with soft gray oval contact shadow, arranged front to back: front view showing the crest on the left chest and relaxed arms, clean side profile showing the hair volume and body silhouette, back view showing the jersey name "JAISAL" centered across the upper back; each view labeled with a centered quoted caption "FRONT VIEW", "SIDE VIEW", "BACK VIEW" in small ink-black sans-serif. Keep all proportions identical between views: same shoulder width, same leg length, same hair mass.

5. MID-RIGHT ACTION PANEL (Zone D): Header in quotes "ACTION POSE REFERENCE" with gradient dot; arrange three bust-level detail views in rounded-corner light warm gray tiles stacked vertically: tile one a heroic low-angle shot with chin lifted 15 degrees, rim light separating the curls from the background and the jersey fabric catching sheen on its folds; tile two an overhead high-angle shot with head tilted down, fringe casting shadow over the forehead; tile three the characteristic state of intense focused gaze with lips set in a neutral line and raised chin. Centered quoted captions "LOW ANGLE SHOT", "OVERHEAD HIGH ANGLE", "INTENSE GAZE" beneath each tile in small ink-black sans-serif.

6. BOTTOM-LEFT SILHOUETTE STUDY (Zone E): Header in quotes "SILHOUETTE STUDY" with gradient dot; draw three solid ink-black silhouettes of the figure preserving the exact outline with zero interior detail, arranged in a triangular composition with the profile view largest at center: frontal silhouette showing the hair mass and shoulder arc, pure side profile showing nose, chin, mouth and head mass behind the neck, rear silhouette showing layered hair and shoulder edges with a royal-blue-tinted rim highlight allowed only here. Tiny centered quoted labels "FRONTAL", "PROFILE", "REAR" beneath each shape.

7. BOTTOM-CENTER EXPRESSION STUDY (Zone F): Three compact head studies on a shared baseline keeping the exact eye shape and face proportions of the reference portrait: neutral study with calm closed mouth, relaxed brows and level gaze captioned "NEUTRAL"; surprised study with wide round eyes, raised brows and an open O-shaped mouth captioned "SURPRISED"; smiling study with open-mouth grin, curved happy eyes and lifted cheeks captioned "SMILING"; each tiny centered quoted label in small ink-black sans-serif on the warm off-white tile.

8. BOTTOM-RIGHT DETAIL CLOSE-UP GRID (Zone G): Header in quotes "DETAIL CLOSE-UPS" with gradient dot; six rounded-corner square tiles in two rows of three, each an extreme macro render centered on the warm off-white tile: tile one eye macro showing brown iris gradient, dark lash strokes and a round white catchlight at upper left captioned "WARM BROWN IRIS GRADIENT"; tile two hair macro showing individual dark curly strands with layered highlights captioned "DARK BROWN CURLY HAIR STRANDS"; tile three crest emblem macro copied exactly from the reference panel: monochrome clenched raised fist, solid white fill, black outline lines, thin black separator lines across knuckles and forearm inside a thin white circle on royal blue ground captioned "MONOCHROME WHITE CREST WITH BLACK OUTLINE"; tile four jersey fabric weave with sheen on fold ridges and gray gradient in creases captioned "ROYAL BLUE JERSEY FABRIC WEAVE"; tile five track pants fabric with elastic waistband and single white side stripe captioned "ROYAL BLUE TRACK PANTS WITH WHITE SIDE STRIPE"; tile six facial profile edge macro showing nose bridge, lip line and jaw contour captioned "NOSE BRIDGE, LIP LINE AND JAW CONTOUR".

9. TYPOGRAPHY HIERARCHY & PALETTE DISCIPLINE: Reserve the high-contrast Didone display serif exclusively for the hero title "JAISAL"; set every section header in medium-bold letter-spaced uppercase sans-serif warm dark gray with a royal-blue-to-white gradient dot icon; set all labels, values and captions in regular small ink-black sans-serif, left-aligned within columns or centered under tiles. Reuse the single signature gradient royal blue to pure white for the title underline, header dots, swatch borders and panel corner ticks only. Keep every container warm off-white with light warm gray hairline borders; keep the closed palette strictly ink black, warm dark gray, warm off-white paper, light warm gray hairlines plus the signature gradient; place the royal blue hero backdrop exclusively in Zone B.

10. IDENTITY PRESERVATION CONSTRAINTS: Preserve the exact visible design of JAISAL from the reference image across all views and tiles: same shoulder-length dark curly hair with loose fringe, same warm brown eye color AND identical round eye shape, same light stubble, same medium tan skin tone, same kit with crest copied exactly on the left chest and white name "JAISAL" across the upper back; do not redesign, beautify, age-shift, simplify, add accessories; keep the photorealistic live-action medium throughout. Negative block: no extra character and no extra object, no identity species wardrobe material drift, no inconsistent markings, no changed proportions, no missing extremities, no duplicated limbs, no merged views, no overlapping panels, no logo and no watermark beyond the specified rendered text; every rendered text string must appear exactly as quoted above in English with exact spelling and capitalization."""

f = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI\user\default\workflows\movies\sheets\09j_QWEN21_JAISAL_sheet.json"
j = json.load(open(f, encoding="utf-8-sig"))

# sanity: link 985 = 558 -> 459 slot 0 (the PE prompt feed)
l985 = [l for l in j["links"] if l[0] == 985]
assert l985 and l985[0][1:] == [558, 0, 459, 0, "STRING"], f"link 985 unexpected: {l985}"

# remove PE feed link 985; add frozen-prompt link 999: node 600 -> 459 slot 0
j["links"] = [l for l in j["links"] if l[0] != 985]
j["links"].append([999, 600, 0, 459, 0, "STRING"])

# 459 slot 0 (prompt) now fed by 999
n459 = next(n for n in j["nodes"] if n["id"] == 459)
assert n459["inputs"][0]["name"] == "prompt", n459["inputs"][0]
n459["inputs"][0]["link"] = 999

# 558 PreviewAny: no longer feeds 459
n558 = next(n for n in j["nodes"] if n["id"] == 558)
for o in n558.get("outputs", []):
    if 985 in (o.get("links") or []):
        o["links"] = [x for x in o["links"] if x != 985]

# new node 600 = frozen prompt
assert not any(n["id"] == 600 for n in j["nodes"])
j["nodes"].append({
    "id": 600,
    "type": "PrimitiveStringMultiline",
    "pos": [22, 2560],
    "size": [420, 420],
    "flags": {},
    "order": 14,
    "mode": 0,
    "inputs": [],
    "outputs": [{"localized_name": "STRING", "name": "STRING", "type": "STRING", "links": [999]}],
    "properties": {"Node name for S&R": "PrimitiveStringMultiline"},
    "widgets_values": [FROZEN],
})
j["last_node_id"] = max(j.get("last_node_id", 0), 600)
j["last_link_id"] = max(j.get("last_link_id", 0), 999)
json.dump(j, open(f, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("09j: frozen prompt wired (node 600 -> 459 slot 0, link 999); PE maker 555->558 kept for preview")
print("frozen prompt length:", len(FROZEN))
