// Region map for the Ranked map series: every atlas country inside a lon/lat box, projected to fit W x H (conic for Europe-like boxes).
// node geo_region.mjs W H lon0 lon1 lat0 lat1 OUT.json ATLAS.json  -> [{name, d, cx, cy, area}]  (cx, cy = largest-part centroid, area in px)
import fs from "fs"; import {feature} from "topojson-client"; import {geoConicConformal, geoPath, geoCentroid} from "d3-geo";
const [W, H, l0, l1, a0, a1, out, atlas] = process.argv.slice(2); const [w, h, lo0, lo1, la0, la1] = [W, H, l0, l1, a0, a1].map(Number);
const topo = JSON.parse(fs.readFileSync(atlas)); const fs_ = feature(topo, topo.objects.countries).features;
const box = {type: "MultiPoint", coordinates: [[lo0, la0], [lo1, la0], [lo0, la1], [lo1, la1], [(lo0 + lo1) / 2, la0], [(lo0 + lo1) / 2, la1]]};
const proj = geoConicConformal().rotate([-(lo0 + lo1) / 2, 0]).parallels([la0 + (la1 - la0) / 4, la1 - (la1 - la0) / 4]).fitSize([w, h], box).clipExtent([[0, 0], [w, h]]);
const P = geoPath(proj); const res = [];
for (const f of fs_) {
  const d = P(f); if (!d) continue; const b = P.bounds(f); if (b[1][0] < 0 || b[0][0] > w || b[1][1] < 0 || b[0][1] > h) continue;
  let big = f; if (f.geometry.type === "MultiPolygon") { let best = -1; for (const poly of f.geometry.coordinates) { const g = {type: "Feature", geometry: {type: "Polygon", coordinates: poly}}; const ar = P.area(g); if (ar > best) { best = ar; big = g; } } }
  const c = P.centroid(big); res.push({name: f.properties.name, d, cx: c[0], cy: c[1], area: P.area(f)});
}
fs.writeFileSync(out, JSON.stringify(res)); console.log("ok", res.length);
