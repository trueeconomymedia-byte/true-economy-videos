"""SIPRI Military Expenditure Database (Apr 2026), billion US$ at constant 2024 prices, 2000 and 2025. Same numbers as post.json."""
import json, os
_p = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "post.json"))); _n = {"United States": "US"}
A = {_n.get(k, k): v for k, v in _p["milex"]["2000"].items()}; B25 = {_n.get(k, k): v for k, v in _p["milex"]["2025"].items()}; WT0, WT1 = _p["world"]["2000"], _p["world"]["2025"]
ORD = sorted(B25, key=lambda n: -B25[n]); ORD0 = sorted(A, key=lambda n: -A[n])
FC = {"US": "#3A6FC4", "China": "#D94437", "Russia": "#C3CFEC", "Germany": "#1F2F63", "India": "#DD7F2E", "UK": "#9C4A8C", "Saudi Arabia": "#2E8F6C", "Ukraine": "#E8B83A", "France": "#B5CBE6", "Japan": "#EFA9A3"}
