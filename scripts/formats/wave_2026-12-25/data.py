"""World Steel Association, million tonnes of crude steel a year (2025 World Steel in Figures 2026; 2000 Steel Statistical Yearbook 2005). Same numbers as post.json."""
import json, os
_p = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "post.json"))); _n = {"United States": "US", "Turkey": "Türkiye"}
A = {_n.get(k, k): v for k, v in _p["steel"]["2000"].items()}; B25 = {_n.get(k, k): v for k, v in _p["steel"]["2025"].items()}; WT0, WT1 = _p["world"]["2000"], _p["world"]["2025"]
ORD = sorted(B25, key=lambda n: -B25[n]); ORD0 = sorted(A, key=lambda n: -A[n])
FC = {"China": "#D94437", "US": "#3A6FC4", "Japan": "#EFA9A3", "India": "#DD7F2E", "Germany": "#E8B83A", "South Korea": "#B5CBE6", "Russia": "#1F2F63", "Brazil": "#2E8F6C", "Türkiye": "#9F130E", "UK": "#9C4A8C"}
