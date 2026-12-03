#!/usr/bin/env python3
"""MARKETS_MOVE "DAY CANDLES" CARD (user-approved 3 Dec 2026, Bitcoin -10% card). Standard card for every markets_move story
(Bitcoin, gold, silver, oil, FX pairs). STATIC (no animation), WHITE background (render with TE_BG_WHITE=1), headline spans the full width,
the chart is the day's 30-minute candles with only two labels: an OPEN price line (black dotted, gold tag, ink text) and a CLOSE price line
(dotted, red tag when the day is down / teal #249972 when up, white text) with trading-site price tags in Inter. No gridlines, axis or other text.
usage: python3 make_post_daycandles.py config.json
config.json: {"symbol":"BTC-USD","day":"2026-12-03","prev_close":58868.0,"line1":"Bitcoin falls {pct}% in a day,","line2":"its lowest since August 2024",
  "mark":"{pct}%","footer":"...","source":"Source: Yahoo Finance (BTC-USD, 30-minute candles, UTC day) · 3 Dec 2026","out":"/mnt/user-data/outputs/<slug>.svg","decimals":0}
env RIGHT=<x> writes the TikTok copy (<slug>-tt.svg): the candles AND tags end at card x=RIGHT (use 840) so there is more white space on the right and the same
candles are squeezed into less width (steeper look). Default 948. te_lib's save() also writes <slug>-feed.svg (logo flush right) for the Instagram/Facebook picture.
prev_close = the previous UTC-day close (verify against a second source); the day's candle open on Yahoo can differ slightly."""
import sys, os, json, urllib.request, datetime as dt
sys.path.insert(0, "/tmp"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_lib import *
import te_lib; te_lib.LOGO_TIKTOK_R = 948     # user 3 Dec: the logo sits flush bottom-right in the TikTok video too
cfg = json.load(open(sys.argv[1])); R = int(os.environ.get("RIGHT", 948)); dec = cfg.get("decimals", 0)
day = dt.datetime.fromisoformat(cfg["day"]).replace(tzinfo=dt.UTC); t0 = int(day.timestamp())
req = urllib.request.Request(f"https://query1.finance.yahoo.com/v8/finance/chart/{cfg['symbol']}?range=5d&interval=5m", headers={"User-Agent": "Mozilla/5.0"})
CACHE = "/tmp/daycandles_cache.json"      # env USE_CACHE=1 re-uses the first download so the Facebook/Instagram and TikTok files show the SAME close price
if os.environ.get("USE_CACHE") == "1" and os.path.exists(CACHE): d = json.load(open(CACHE))
else:
    d = json.load(urllib.request.urlopen(req, timeout=30))["chart"]["result"][0]; json.dump(d, open(CACHE, "w"))
q = d["indicators"]["quote"][0]
b = {}
for i, t in enumerate(d["timestamp"]):
    if t < t0 or t >= t0 + 86400 or q["close"][i] is None: continue
    k = (t - t0) // 1800; o, h, l, c_ = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
    if k not in b: b[k] = [o, h, l, c_]
    else: b[k][1] = max(b[k][1], h); b[k][2] = min(b[k][2], l); b[k][3] = c_
rows = [[k] + b[k] for k in sorted(b)]; assert len(rows) > 10, "not enough candles"
PREV = float(cfg["prev_close"]); NOW = rows[-1][4]; PCT = round(abs(NOW / PREV - 1) * 100); DOWN = NOW < PREV
fmt = lambda v: f"{v:,.{dec}f}"
c = Card(); fonts["ib"] = fonts["b"]
l1 = cfg["line1"].replace("{pct}", str(PCT)); l2 = cfg["line2"].replace("{pct}", str(PCT)); mark = cfg.get("mark", "{pct}%").replace("{pct}", str(PCT))
sz = min(fit("cb", l1, 200, 948), fit("cb", l2, 200, 948)); b1 = round(sz * 0.76) + 4; pitch = sz * 1.05
with c.group("title"):
    ln = l1 if mark in l1 else l2; by = b1 if ln is l1 else b1 + pitch
    c.rect(width("cb", ln[:ln.index(mark)], sz) - 6, by - sz * 0.74, width("cb", mark, sz) + 12, sz * 0.96, YEL, 1, 3)
    c.text(0, b1, l1, sz, INK, "cb"); c.text(0, b1 + pitch, l2, sz, INK, "cb")
top = b1 + pitch + 48; bot = 1192
HI = max(max(r[2] for r in rows), PREV); LO = min(min(r[3] for r in rows), PREV); pad = (HI - LO) * 0.03; HI += pad; LO -= pad
Y = lambda p: bot - (p - LO) / (HI - LO) * (bot - top)
M = 8; AX = 122; px = (R - AX - 2 * M) / 48; bw = px * 0.66; X = lambda k: M + k * px + px / 2
def tag(y, word, price, fill, tc="#FFFFFF"):
    h = 50; w = AX - 6; c.rect(R - w, y - h / 2, w, h, fill, 1, 4)
    c.text(R - w / 2, y - 4, word, 14, tc, "ib", "m"); c.text(R - w / 2, y + 17, price, 21, tc, "ib", "m")
CL = RED if DOWN else GREEN
with c.group("body"):
    c.line(M, Y(PREV), R - AX, Y(PREV), INK, 2, "2 5"); c.line(M, Y(NOW), R - AX, Y(NOW), CL, 2, "2 5")
    for k, o, h, l, cl in rows:
        col = GREEN if cl >= o else RED; x = X(k)
        c.rect(x - 1.5, Y(h), 3, Y(l) - Y(h), col); t, bb = Y(max(o, cl)), Y(min(o, cl)); c.rect(x - bw / 2, t, bw, max(bb - t, 3), col)
with c.group("toplabels"):
    tag(Y(PREV), "OPEN", fmt(PREV), YEL, INK); tag(Y(NOW), "CLOSE", fmt(NOW), CL)
c.footer(cfg["footer"]); c.source(cfg["source"])
out = cfg["out"]; 
if R < 948: out = out.replace(".svg", "-tt.svg")
c.save(out); print("candles", len(rows), "prev", PREV, "now", NOW, "pct", PCT)
