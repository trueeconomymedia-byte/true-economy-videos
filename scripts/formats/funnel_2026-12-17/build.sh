#!/bin/bash
# Premier 17 Dec 2026: video + pictures. The picture's Gas/Electricity mouth labels are nudged right so "Gas" clears the funnel's curved edge.
set -e
D=$(dirname $(readlink -f $0)); O=/mnt/user-data/outputs; S=funnel-energy-bill
ffmpeg -v error -y -i /tmp/loop.wav -af volume=-1.5dB /tmp/loop15.wav
AUDIO=/tmp/loop15.wav python3 $D/../../funnel_video.py $D/data.json $O $S --secs 7.0667 --paper no
python3 $D/../../funnel_picture.py $D/data.json $O/$S-pic
python3 - <<'P'
import re
p='/mnt/user-data/outputs/funnel-energy-bill-pic.svg';s=open(p).read()
n=0
for a in ('>£1,149<','>Gas<'):
    s,k=re.subn(r'<text x="98\.0"([^>]*)'+a,r'<text x="140.0"\1'+a,s);n+=k
assert n==2,n
open(p,'w').write(s)
P
# Chromium, because rsvg shifts right-aligned labels by a few px above 1080 wide
python3 $D/shot.py $O/$S-pic.svg $O/$S-pic-fb.png 1638 2048
python3 $D/shot.py $O/$S-pic.svg $O/$S-pic-ig.png 1080 1350
