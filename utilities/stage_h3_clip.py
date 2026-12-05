# Stage a race clip from output\ into input\ for the face-refiner pass
# (h3_face_refine_pose_test.json node 1 = input\test_h3_race_15s.mp4, node 8 audio combo = same filename).
# Copies the NEWEST matching mp4 by mtime. Usage:
#   python stage_h3_clip.py                (default prefix: test_h3_race_15s)
#   python stage_h3_clip.py test_C_race_15s (the Route C twin)
import glob, os, sys, shutil

ROOT = r"E:\comfyUi_latest\ComfyUI_windows_portable\ComfyUI"
prefix = sys.argv[1] if len(sys.argv) > 1 else "test_h3_race_15s"
srcs = glob.glob(os.path.join(ROOT, "output", prefix + "_*.mp4"))
if not srcs:
    print("NO CLIP FOUND for prefix '%s' in output\\ — run that workflow first." % prefix)
    sys.exit(1)
src = max(srcs, key=os.path.getmtime)
dst = os.path.join(ROOT, "input", "test_h3_race_15s.mp4")
shutil.copyfile(src, dst)
print("staged: %s -> %s (%d bytes)" % (src, dst, os.path.getsize(dst)))
print("NEXT: in h3_face_refine_pose_test node 8 (VHS_LoadAudioUpload) pick 'test_h3_race_15s.mp4' from the audio combo, then queue.")
