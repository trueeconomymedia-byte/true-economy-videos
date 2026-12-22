for l in $(python3 /tmp/tev/scripts/look_check.py env price_of | grep -v FAMILY); do export $l; done
