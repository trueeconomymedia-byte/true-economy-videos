"""Runs on GitHub's servers (full internet). Downloads Ember's monthly electricity
release and saves a small file the scheduled runs can read from GitHub.
Output: data/ember/monthly_generation.csv  (Area, ISO3, Date, Fuel, TWh, Share_pct)"""
import csv, io, sys, urllib.request, collections
URL = "https://files.ember-energy.org/public-downloads/monthly_full_release_long_format.csv"
raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "true-economy-data"}), timeout=300).read().decode("utf-8")
rows = csv.DictReader(io.StringIO(raw))
print("columns:", rows.fieldnames)
out = collections.defaultdict(dict)
for r in rows:
    if r.get("Category") != "Electricity generation" or r.get("Subcategory") != "Fuel":
        continue
    k = (r["Area"], r.get("ISO 3 code", ""), r["Date"], r["Variable"])
    if r["Unit"] == "TWh": out[k]["twh"] = r["Value"]
    elif r["Unit"] == "%": out[k]["pct"] = r["Value"]
if not out:
    sys.exit("no rows matched - Ember changed the file layout")
with open("data/ember/monthly_generation.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["Area", "ISO3", "Date", "Fuel", "TWh", "Share_pct"])
    for (a, iso, d, v), x in sorted(out.items()):
        w.writerow([a, iso, d, v, x.get("twh", ""), x.get("pct", "")])
print("rows written:", len(out), "latest month:", max(k[2] for k in out))
