"""OICA, million motor vehicles built a year (Germany: cars only in both years). Same numbers as post.json."""
import json, os
_p = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "post.json"))); _n = {"United States": "US"}
A = {_n.get(k, k): v for k, v in _p["veh"]["2000"].items()}; B25 = {_n.get(k, k): v for k, v in _p["veh"]["2025"].items()}; WT0, WT1 = _p["world"]["2000"], _p["world"]["2025"]
ORD = sorted(B25, key=lambda n: -B25[n]); ORD0 = sorted(A, key=lambda n: -A[n])
FC = {"China": "#D94437", "US": "#3A6FC4", "Japan": "#EFA9A3", "India": "#DD7F2E", "Germany": "#1F2F63", "South Korea": "#B5CBE6", "Mexico": "#B5D9CB", "Brazil": "#2E8F6C", "Spain": "#9F130E", "UK": "#9C4A8C"}
