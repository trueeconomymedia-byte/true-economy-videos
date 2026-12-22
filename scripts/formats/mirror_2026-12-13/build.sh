#!/bin/bash
# $1 data.json  $2 outprefix  [$3 long]
set -e
TE_FOOTER=divider python3 /tmp/tev/scripts/make_mirror_totals.py "$1" "$2" >/dev/null
sed -i 's/font-family="Lora" font-size="50" font-weight="600"/font-family="PT Serif" font-size="50" font-weight="700"/g' "$2.svg"
if [ -n "$3" ]; then rsvg-convert -h "$3" "$2.svg" -o "$2.png"; else rsvg-convert "$2.svg" -o "$2.png"; fi
echo ok
