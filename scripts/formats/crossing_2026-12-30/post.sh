#!/bin/bash
# posted pictures: black headline band over the chart panel (the series' 9 Dec / 19 Dec look); Facebook 2048 long side, Instagram 4:5 1080
cd "$(dirname "$0")"; O=${1:-/mnt/user-data/outputs}; N=anim_crossing_tech-more-mobile-subscriptions-than-people-2026-12-30; mkdir -p /tmp/w
echo '{"W":1080,"H":960,"B":40,"show_title":false}' > specs/P.json; echo '{"W":1080,"H":1172,"B":40,"show_title":false}' > specs/P-ig.json
for k in P P-ig; do python3 build.py specs/$k.json /tmp/w/$k.svg; python3 ../../caps_check.py /tmp/w/$k.svg; python3 ../../te_palette.py check /tmp/w/$k.svg; rsvg-convert -w 2160 /tmp/w/$k.svg -o /tmp/w/$k.png; done
T="The world has more mobile subscriptions than people"
python3 ../../header_band.py /tmp/w/P.png $O/$N-fb.png --title "$T" --theme dark --pos top --corners round --long 2048
python3 ../../header_band.py /tmp/w/P-ig.png $O/$N-ig.png --title "$T" --theme dark --pos top --corners round
