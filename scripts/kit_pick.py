#!/usr/bin/env python3
"""Pick style kits for a run's no-rules drafts (R-Z experiments, J-M remixes). User 6 Dec 2026: drafts must come from curated kits,
not random colour choices. Only kits with status "approved" in playbook/league/kits.json are ever returned.

  python3 kit_pick.py <chart-type> <how-many> [--log SERIES] [--raw]
      chart-type: ranking | line | shares | comparison | flow | map | long-view | big-number | explainer | wealth | markets | people ...
  Prints one JSON kit per line. Kits whose "suits" list has the chart type come first; kits used least recently (kit_log.jsonl) come first
  within that, so looks rotate instead of repeating. --log records the picks for the series.
Each draft uses ONE kit for its whole picture: bg, ink, muted, grid, main/second/third/rest, accent, fonts, header, highlight, radius.
Layout and chart form still come from the research step; the kit only decides the look."""
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(HERE, "..", "playbook", "league")
kits = [k for k in json.load(open(os.path.join(L, "kits.json")))["kits"] if k["status"] == "approved"]
ct = sys.argv[1]; n = int(sys.argv[2]); logp = os.path.join(L, "kit_log.jsonl"); last = {}
if os.path.exists(logp):
    for i, line in enumerate(open(logp)):
        try: last[json.loads(line)["kit"]] = i
        except Exception: pass
kits.sort(key=lambda k: (0 if ct in k["suits"] else 1, last.get(k["id"], -1)))
pick = kits[:n]
# HOUSE RULES (user 16 Dec 2026): no-rules drafts now take their DATA colours from the True Economy palette and their HEADLINE font from the
# approved headline fonts. Background, ink, grid, header style and body fonts stay the kit's own. --raw prints the untouched kit (reference only).
if "--raw" not in sys.argv:
    sys.path.insert(0, HERE); from te_palette import house_kit
    _series = sys.argv[sys.argv.index("--log") + 1] if "--log" in sys.argv else ""
    _out = [house_kit(k, (_series + "-" + k["id"]) if _series else k["id"]) for k in pick]
else: _out = pick
for k in _out: print(json.dumps(k, ensure_ascii=False))
if "--log" in sys.argv:
    s = sys.argv[sys.argv.index("--log") + 1]
    with open(logp, "a") as f:
        for k in pick: f.write(json.dumps({"t": time.strftime("%Y-%m-%d %H:%M"), "series": s, "chart": ct, "kit": k["id"]}) + "\n")
