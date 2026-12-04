#!/usr/bin/env python3
"""NEW "STOCK MARKET TODAY" CARD (new style, PREVIEW 3 Dec 2026; replaces make_mkts.py ONLY once the user approves it). Same look as the markets_move day-candles card:
static, WHITE (render with TE_BG_WHITE=1), full-width serif headline whose key number is the DOLLAR amount the S&P 500 gained/lost (user rule 9 Nov: money, never points/%),
the S&P 500's 15-minute candles for the 9:30-16:00 New York session with the OPEN (previous close, black dotted + gold tag) and CLOSE (red/teal tag) price lines,
and underneath the "Around the world" grid with the SIX indexes (Nasdaq, Dow, FTSE 100, Nikkei 225, Kospi, Hang Seng) as flag + name + % (teal up / red down, Inter).
usage: python3 make_post_stockday.py config.json   (config: base = path to fetch_mkts.py output /tmp/base.json, line1, line2, mark, footer, source, out, symbol default ^GSPC)
env RIGHT=840 -> TikTok copy (<slug>-tt.svg): chart, tags and grid end at x=840."""
import sys, os, json, urllib.request, datetime as dt
from zoneinfo import ZoneInfo
sys.path.insert(0, "/tmp"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from te_lib import *
import te_lib; te_lib.LOGO_TIKTOK_R = 948
cfg = json.load(open(sys.argv[1])); base = json.load(open(cfg.get("base", "/tmp/base.json"))); R = int(os.environ.get("RIGHT", 948))
NY = ZoneInfo("America/New_York"); sd = dt.date.fromisoformat(base["session_date"])
t0 = int(dt.datetime(sd.year, sd.month, sd.day, 9, 30, tzinfo=NY).timestamp()); t1 = int(dt.datetime(sd.year, sd.month, sd.day, 16, 0, tzinfo=NY).timestamp())
sym = cfg.get("symbol", "^GSPC")
req = urllib.request.Request(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=5d&interval=5m", headers={"User-Agent": "Mozilla/5.0"})
CACHE = "/tmp/stockday_cache.json"
if os.environ.get("USE_CACHE") == "1" and os.path.exists(CACHE): d = json.load(open(CACHE))
else: d = json.load(urllib.request.urlopen(req, timeout=30))["chart"]["result"][0]; json.dump(d, open(CACHE, "w"))
q = d["indicators"]["quote"][0]; b = {}
for i, t in enumerate(d["timestamp"]):
    if t < t0 or t >= t1 or q["close"][i] is None: continue
    k = (t - t0) // 900; o, h, l, c_ = q["open"][i], q["high"][i], q["low"][i], q["close"][i]
    if k not in b: b[k] = [o, h, l, c_]
    else: b[k][1] = max(b[k][1], h); b[k][2] = min(b[k][2], l); b[k][3] = c_
rows = [[k] + b[k] for k in sorted(b)]; assert len(rows) > 10, "not enough candles"
PREV = rows[0][1]; PCLOSE = base["sp_prev"]; NOW = base["sp_close"]; UP = NOW >= PCLOSE; CL = GREEN if UP else RED
c = Card(); fonts["ib"] = fonts["b"]; fonts["isb"] = fonts["sb"]
l1, l2, mark = cfg["line1"], cfg["line2"], cfg["mark"]
sz = min(fit("cb", l1, 200, 948), fit("cb", l2, 200, 948)); b1 = round(sz * 0.76) + 4; pitch = sz * 1.05
with c.group("title"):
    ln = l1 if mark in l1 else l2; by = b1 if ln is l1 else b1 + pitch
    c.rect(width("cb", ln[:ln.index(mark)], sz) - 6, by - sz * 0.74, width("cb", mark, sz) + 12, sz * 0.96, YEL, 1, 3)
    c.text(0, b1, l1, sz, INK, "cb"); c.text(0, b1 + pitch, l2, sz, INK, "cb")
top = b1 + pitch + 44; bot = 840
HI = max(max(r[2] for r in rows), PREV); LO = min(min(r[3] for r in rows), PREV); pad = (HI - LO) * 0.05; HI += pad; LO -= pad
Y = lambda p: bot - (p - LO) / (HI - LO) * (bot - top)
M = 8; AX = 122; N = 26; px = (R - AX - 2 * M) / N; bw = px * 0.62; X = lambda k: M + k * px + px / 2
def tag(y, word, price, fill, tc="#FFFFFF"):
    h = 50; w = AX - 6; c.rect(R - w, y - h / 2, w, h, fill, 1, 4)
    c.text(R - w / 2, y - 4, word, 14, tc, "ib", "m"); c.text(R - w / 2, y + 17, price, 21, tc, "ib", "m")
with c.group("body"):
    c.line(M, Y(PREV), R - AX, Y(PREV), INK, 2, "2 5"); c.line(M, Y(NOW), R - AX, Y(NOW), CL, 2, "2 5")
    for k, o, h, l, cl in rows:
        col = GREEN if cl >= o else RED; x = X(k)
        c.rect(x - 1.5, Y(h), 3, Y(l) - Y(h), col); t, bb = Y(max(o, cl)), Y(min(o, cl)); c.rect(x - bw / 2, t, bw, max(bb - t, 3), col)
with c.group("toplabels"):
    c.text(M, top + 4, "S&P 500 · 15-minute candles", 22, GREY, "im" if "im" in fonts else "isb")
    yo, yc = Y(PREV), Y(NOW)
    if abs(yo - yc) < 58:
        mid = (yo + yc) / 2; d = 29
        yo, yc = (mid - d, mid + d) if yo <= yc else (mid + d, mid - d)
    tag(yo, "OPEN", f"{PREV:,.0f}", YEL, INK); tag(yc, "CLOSE", f"{NOW:,.0f}", CL)
# ---- around the world: six indexes, 3 x 2, no boxes
gy = bot + 60
with c.group("world"):
    c.text(0, gy, "Around the world", 22, GREY, "im" if "im" in fonts else "isb")
    cw = (R - 8) / 3
    for i, (name, pc, code, _) in enumerate(base["world"][:6]):
        cx0 = 8 + (i % 3) * cw; cy0 = gy + 56 + (i // 3) * 112; col = GREEN if pc >= 0 else RED
        c.flag(cx0 + 22, cy0 + 22, 22, code)
        c.text(cx0 + 56, cy0 + 30, name, 24, INK, "isb")
        c.text(cx0, cy0 + 84, f"{pc:+.2f}%".replace("-", "−"), 40, col, "ib")
c.footer(cfg["footer"]); c.source(cfg["source"])
out = cfg["out"]
if R < 948: out = out.replace(".svg", "-tt.svg")
c.save(out); print("candles", len(rows), "prev", PREV, "close", NOW)
