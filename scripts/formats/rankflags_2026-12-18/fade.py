"""Stronger fade for a finished Ranked flags SVG: bar colour follows RANK (ties share a shade), full dark -> main -> light range.
python3 fade.py IN.svg DATA.json OUT.svg [family]"""
import sys, re, json; sys.path.insert(0, "/tmp/tev/scripts"); import te_palette as P
s = open(sys.argv[1]).read(); rows = sorted(json.load(open(sys.argv[2]))["rows"], key=lambda r: -r["value"]); lt, mn, dk = P.FAMILIES[sys.argv[4] if len(sys.argv) > 4 else "green"]
h = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]; mix = lambda a, b, t: "#%02X%02X%02X" % tuple(round(x + (y - x) * t) for x, y in zip(h(a), h(b)))
vals = [r["value"] for r in rows]; n = len(rows); it = iter(rows)
def f(m):
    t = vals.index(next(it)["value"]) / (n - 1); return m.group(1) + (mix(dk, mn, t / .3) if t < .3 else mix(mn, lt, (t - .3) / .7)) + '"/>'
s, k = re.subn(r'(<rect x="[\d.]+" y="[\d.]+" width="[\d.]+" height="2\d\.\d" fill=")#[0-9A-F]{6}"/>', f, s); assert k == n, k
open(sys.argv[3], "w").write(s); print("ok", k)
