"""Runs on GitHub's servers (full internet). For every data/requests/<id>.json without data/fetched/<id>/status.json,
downloads each https URL listed and saves it to data/fetched/<id>/. Request file: {"urls": ["https://...csv", ...], "why": "..."}
Files only - nothing downloaded is ever run. Max 60 MB per file."""
import json, os, glob, urllib.request, urllib.parse, re, time
for req in sorted(glob.glob("data/requests/*.json")):
    rid = os.path.splitext(os.path.basename(req))[0]; out = f"data/fetched/{rid}"
    if os.path.exists(f"{out}/status.json"): continue
    os.makedirs(out, exist_ok=True); status = {"request": rid, "files": [], "fetched_at": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())}
    try: urls = json.load(open(req)).get("urls", [])
    except Exception as ex: urls = []; status["error"] = f"bad request file: {ex}"
    for n, u in enumerate(urls, 1):
        ent = {"url": u}
        try:
            if not u.startswith("https://"): raise ValueError("https only")
            for attempt in range(3):              # FRED sometimes answers 404/5xx for a moment: try again after a pause
                try:
                    r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (true-economy-data)"}), timeout=180)
                    data = r.read(60 * 1024 * 1024 + 1); break
                except Exception:
                    if attempt == 2: raise
                    time.sleep(15)
            if len(data) > 60 * 1024 * 1024: raise ValueError("over 60 MB")
            name = re.sub(r"[^A-Za-z0-9._-]", "_", os.path.basename(urllib.parse.urlparse(u).path) or "file")[:80]
            fn = f"{n:02d}-{name}"; open(f"{out}/{fn}", "wb").write(data)
            ent.update(ok=True, file=fn, bytes=len(data), content_type=r.headers.get("Content-Type", ""))
        except Exception as ex:
            ent.update(ok=False, error=str(ex)[:300])
        status["files"].append(ent); print(rid, ent)
    json.dump(status, open(f"{out}/status.json", "w"), indent=1)
