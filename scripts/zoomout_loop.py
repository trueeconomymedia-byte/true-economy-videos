#!/usr/bin/env python3
"""ZOOM OUT (sample, user 11 Dec 2026: "micro vs the macro" - a scary short-term move, then zoom out until it is a blip on the long line).
  python3 zoomout_loop.py DATA.json OUT.mp4 [--secs 8] [--paper auto|yes|no]
DATA: {"title_short": "Stocks just had a bad week", "title_long": "Now zoom out to 10 years", "series": [["2016-12-12", 2256.96], ...],
       "short_days": 5, "unit": "", "name": "S&P 500", "source": "Source: FRED (S&P Dow Jones Indices), Stooq", "end_note": "..."}
1080x1920, 30 fps, everything inside Instagram's 4:5 centre (y 285-1635). Timeline: hold on the short window (red, falling, big % change),
smooth zoom out (span grows on a log scale, y-range follows), hold on the long view (blue line, red tail = the short window, ring on
"today", long % change), quick zoom back in so the loop joins up."""
import sys, os, json, math, random, subprocess, datetime
import cairocffi as cairo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from te_headline import pick as hpick
a = sys.argv[1:]; opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
D = json.load(open(a[0])); OUT = a[1]; SECS = float(opt("--secs", 8)); FPS = 30; N = int(SECS * FPS)
S = [(datetime.date.fromisoformat(d), float(v)) for d, v in D["series"]]; n = len(S); K = int(D.get("short_days", 5))
W, H = 1080, 1920; TOP, BOT = 285, 1635
INK, GREY, BLUE, RED, GREEN = (0.08, 0.08, 0.08), (0.36, 0.36, 0.36), (0.212, 0.439, 0.816), (0.851, 0.267, 0.216), (0.141, 0.6, 0.447)
PM = opt("--paper", "auto"); PAPER = (random.SystemRandom().random() < 0.5) if PM == "auto" else PM in ("yes", "1")
paper = cairo.ImageSurface.create_from_png(os.path.join(HERE, "..", "assets_public", "True-Economy_card-paper_1080x1920.png")) if PAPER else None
hp, hfam = hpick("zoomout"); HW = cairo.FONT_WEIGHT_NORMAL if hfam in ("DM Serif Display", "Gloock") else cairo.FONT_WEIGHT_BOLD
def ease(t): return t * t * t * (t * (6 * t - 15) + 10)       # smootherstep
# timeline (seconds): hold short 0-1.6, zoom 1.6-4.6, hold long 4.6-7.2, back 7.2-8
def zoom_at(s):
    s = s * 8.0 / SECS
    if s < 1.6: return 0.0
    if s < 4.6: return ease((s - 1.6) / 3.0)
    if s < 7.2: return 1.0
    return 1.0 - ease((s - 7.2) / 0.8)
CX0, CX1, CY0, CY1 = 130, 1010, 640, 1360      # plot area
pct = lambda a_, b_: (b_ / a_ - 1) * 100
short_chg = pct(S[-K - 1][1], S[-1][1]); long_chg = pct(S[0][1], S[-1][1])
def window(z):
    span = math.exp(math.log(K + 1) + (math.log(n) - math.log(K + 1)) * z); i0 = max(0, n - 1 - span)
    lo_i = int(i0); vals = [v for _, v in S[lo_i:]]; lo, hi = min(vals), max(vals); pad = (hi - lo) * 0.12 or 1
    return i0, n - 1, lo - pad, hi + pad
def text(c, x, y, s, size, col, anchor="l", fam="Inter", w=cairo.FONT_WEIGHT_BOLD, alpha=1.0):
    c.select_font_face(fam, cairo.FONT_SLANT_NORMAL, w); c.set_font_size(size); xb, yb, ew, eh, xa, ya = c.text_extents(s)
    dx = {"l": 0, "c": -ew / 2 - xb, "r": -ew - xb}[anchor]
    c.set_source_rgba(*col, alpha); c.move_to(x + dx, y); c.show_text(s); return ew
def fmt_date(d, span):
    return d.strftime("%a %d %b") if span < 15 else (d.strftime("%b %Y") if span < 600 else d.strftime("%Y"))
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
if opt("--audio"): cmd += ["-stream_loop", "-1", "-i", opt("--audio"), "-shortest", "-c:a", "aac", "-b:a", "192k"]
cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT + ".tmp.mp4"]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
for f in range(N):
    z = zoom_at(f / FPS); i0, i1, lo, hi = window(z)
    c = cairo.Context(surf)
    if PAPER: c.set_source_surface(paper, 0, 0); c.paint()
    else: c.set_source_rgb(0.98, 0.969, 0.941); c.paint()
    # titles cross-fade with the zoom
    ta = max(0, 1 - z * 2); tb = max(0, z * 2 - 1)
    for t_, al in ((D["title_short"], ta), (D["title_long"], tb)):
        if al > 0.01: text(c, W / 2, TOP + 110, t_, 64, INK, "c", hfam, HW, al)
    text(c, W / 2, TOP + 170, f'{D["name"]}, daily close', 28, GREY, "c", "Inter", cairo.FONT_WEIGHT_NORMAL)
    # big change figure
    if ta > 0.01: text(c, W / 2, TOP + 290, f"{short_chg:+.1f}% in {K} days", 72, RED if short_chg < 0 else GREEN, "c", alpha=ta)
    if tb > 0.01: text(c, W / 2, TOP + 290, f"{long_chg:+.0f}% in {round((S[-1][0] - S[0][0]).days / 365.25)} years", 72, GREEN if long_chg > 0 else RED, "c", alpha=tb)
    X = lambda i: CX0 + (CX1 - CX0) * (i - i0) / (i1 - i0); Y = lambda v: CY1 - (CY1 - CY0) * (v - lo) / (hi - lo)
    # grid + y labels
    stp = 10 ** math.floor(math.log10((hi - lo) / 3)); stp *= 5 if (hi - lo) / stp > 15 else (2 if (hi - lo) / stp > 6 else 1)
    g = math.ceil(lo / stp) * stp
    while g < hi:
        c.set_source_rgba(*INK, 0.10); c.set_line_width(1.5); c.move_to(CX0, Y(g)); c.line_to(CX1, Y(g)); c.stroke()
        text(c, CX0 - 14, Y(g) + 8, f"{g:,.0f}", 22, GREY, "r", "Inter", cairo.FONT_WEIGHT_NORMAL); g += stp
    # x labels: 3 dates
    span = i1 - i0
    for q in (0.0, 0.5, 1.0):
        ii = int(round(i0 + span * q)); ii = min(n - 1, max(0, ii))
        text(c, X(ii), CY1 + 40, fmt_date(S[ii][0], span), 22, GREY, {0.0: "l", 0.5: "c", 1.0: "r"}[q], "Inter", cairo.FONT_WEIGHT_NORMAL)
    c.save(); c.rectangle(CX0, CY0 - 20, CX1 - CX0, CY1 - CY0 + 40); c.clip()
    lw = 7 - 3.5 * z
    def path(a0, a1):
        c.new_path(); first = True
        for i in range(max(0, int(i0) - 1), a1 + 1):
            if i < a0: continue
            x, y = X(i), Y(S[i][1]); (c.move_to if first else c.line_to)(x, y); first = False
    # fill under the long line
    path(0, n - 1); c.line_to(X(n - 1), CY1); c.line_to(X(max(0, int(i0) - 1)), CY1); c.close_path()
    c.set_source_rgba(*BLUE, 0.10 * z); c.fill()
    c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    path(0, n - 1 - K); c.set_source_rgb(*BLUE); c.set_line_width(lw); c.stroke()
    path(n - 1 - K, n - 1); c.set_source_rgb(*RED); c.set_line_width(lw + 1); c.stroke()
    c.restore()
    # today marker
    x, y = X(n - 1), Y(S[-1][1]); c.set_source_rgb(*RED); c.arc(x, y, 9, 0, 2 * math.pi); c.fill()
    if tb > 0.01:
        c.set_source_rgba(*INK, tb); c.set_line_width(3); c.arc(x, y, 30, 0, 2 * math.pi); c.stroke()
        text(c, x - 40, y - 46, "this week", 26, INK, "r", alpha=tb)
    text(c, 60, BOT - 40, D["source"], 19, GREY, "l", "Inter", cairo.FONT_WEIGHT_NORMAL)
    surf.flush(); p.stdin.write(bytes(surf.get_data()))
p.stdin.close(); p.wait(); os.replace(OUT + ".tmp.mp4", OUT); print("ok", OUT, "paper" if PAPER else "flat", hfam)
