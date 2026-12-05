# Stage the latest 09j sheet (output\charsheet\QWEN21_JAISAL_*.png) into input\ as
# QWEN21_JAISAL_sheet.png — the ref that test_h3_run_09j_sheet.json (and future H3 ref tests)
# load via LoadImage node 149. Picks the NEWEST file by mtime (re-runs overwrite cleanly).
# Run:  & "E:\comfyUi_latest\ComfyUI_windows_portable\python_embeded\python.exe" "D:\models\vsCodeMcp\utilities\stage_09j_sheet.py"
import glob, os, shutil, sys

ROOT = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI"
srcs = glob.glob(os.path.join(ROOT, "output", "charsheet", "QWEN21_JAISAL_*.png"))
if not srcs:
    print("NO SHEET FOUND in output\\charsheet — run 09j_QWEN21_JAISAL_sheet first (fresh tab).")
    sys.exit(1)
src = max(srcs, key=os.path.getmtime)
dst = os.path.join(ROOT, "input", "QWEN21_JAISAL_sheet.png")
shutil.copyfile(src, dst)
print("staged: %s -> %s (%d bytes)" % (src, dst, os.path.getsize(dst)))
