#!/bin/bash
cd "$(dirname "$0")"; O=${1:-/mnt/user-data/outputs}; N=anim_crossing_companies-amazon-overtakes-walmart-2026-12-30; mkdir -p /tmp/w
echo '{"W":1080,"H":960,"B":40,"show_title":false}' > specs/P.json; echo '{"W":1080,"H":1172,"B":40,"show_title":false}' > specs/P-ig.json
for k in P P-ig; do python3 build.py specs/$k.json /tmp/w/b$k.svg; python3 ../../caps_check.py /tmp/w/b$k.svg; python3 ../../te_palette.py check /tmp/w/b$k.svg; rsvg-convert -w 2160 /tmp/w/b$k.svg -o /tmp/w/b$k.png; done
T="Amazon now sells more than Walmart"
python3 ../../header_band.py /tmp/w/bP.png $O/$N-fb.png --title "$T" --theme dark --pos top --corners round --long 2048
python3 ../../header_band.py /tmp/w/bP-ig.png $O/$N-ig.png --title "$T" --theme dark --pos top --corners round
