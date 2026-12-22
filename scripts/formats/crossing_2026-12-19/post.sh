#!/bin/bash
# posted pictures: headline band over the chart panel (Facebook ~0.93, native 4:5 for Instagram / TikTok)
cd "$(dirname "$0")"; O=${1:-/mnt/user-data/outputs}; N=anim_crossing_people-uk-births-vs-deaths-2026-12-19
echo '{"W":1080,"H":960,"B":40,"show_title":false}' > specs/P.json; echo '{"W":1080,"H":1172,"B":40,"show_title":false}' > specs/P-ig.json
for k in P P-ig; do python3 build.py specs/$k.json /tmp/w/$k.svg; python3 ../../caps_check.py /tmp/w/$k.svg; python3 ../../te_palette.py check /tmp/w/$k.svg; rsvg-convert -w 2160 /tmp/w/$k.svg -o /tmp/w/$k.png; done
T="The UK had 650,000 births and 650,000 deaths in 2025"
python3 ../../header_band.py /tmp/w/P.png $O/$N-fb.png --title "$T" --theme dark --pos top --corners round --long 2048
python3 ../../header_band.py /tmp/w/P-ig.png $O/$N-ig.png --title "$T" --theme dark --pos top --corners round
