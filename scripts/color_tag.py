#!/usr/bin/env python3
"""Make sure a finished video says which colour standard it uses (BT.709, standard brightness, limited range).
Usage: python3 color_tag.py FILE.mp4 [more.mp4 ...]     exit 0 = every file is labelled (fixed in place if it was not)
Why (28 Nov 2026): our files carried no colour label, so Facebook guessed per upload and showed some reels far too bright (as HDR)
or dull and grey. Every renderer now converts with the BT.709 matrix and writes the label; this script is the last check before a
file is hosted. A file with no label is re-labelled without re-encoding (h264_metadata), which is right for files made by the
current renderers. Run it on the FINAL file, after any re-encode."""
import subprocess, sys, os
def probe(f):
    o = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                 "stream=color_range,color_space,color_transfer,color_primaries", "-of", "default=nw=1", f]).decode()
    return dict(l.split("=", 1) for l in o.split() if "=" in l)
bad = 0
for f in sys.argv[1:]:
    p = probe(f); ok = p.get("color_space") == "bt709" and p.get("color_transfer") == "bt709" and p.get("color_primaries") == "bt709" and p.get("color_range") == "tv"
    if not ok:
        tmp = f + ".tag.mp4"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-map", "0", "-c", "copy", "-bsf:v",
                        "h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:video_full_range_flag=0",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-movflags", "+faststart", tmp], check=True)
        os.replace(tmp, f); p = probe(f); ok = p.get("color_space") == "bt709" and p.get("color_transfer") == "bt709" and p.get("color_primaries") == "bt709"
        print(("LABELLED " if ok else "FAILED ") + f, p)
    else: print("ok " + f, p)
    bad += not ok
sys.exit(1 if bad else 0)
