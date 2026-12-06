// Country outline as an SVG path fitted to W x H (Mercator), MAINLAND ONLY: drops far-away overseas parts (French Guiana, Reunion,
// Alaska/Hawaii, Canaries...) and specks. Keeps every part with at least 0.3% of the largest part's area that lies within 1,600 km of it.
// node geo_main.mjs "<country name>" W H OUT.path ATLAS.json [whole]   ("whole" = keep everything, like geo_path.mjs)
import fs from "fs"; import {feature} from "topojson-client"; import {geoMercator, geoPath, geoArea, geoCentroid, geoDistance} from "d3-geo";
const [name, W, H, out, atlas, whole] = process.argv.slice(2);
const topo = JSON.parse(fs.readFileSync(atlas));
let f = feature(topo, topo.objects.countries).features.find(d => d.properties.name === name);
if (!f) { console.error("country not found: " + name); process.exit(3); }
if (!whole && f.geometry.type === "MultiPolygon") {
  const ps = f.geometry.coordinates.map(c => ({c, g: {type: "Polygon", coordinates: c}}));
  ps.forEach(p => { p.a = geoArea(p.g); p.ct = geoCentroid(p.g); });
  const big = ps.reduce((a, b) => (b.a > a.a ? b : a));
  const keep = ps.filter(p => p.a >= 0.003 * big.a && geoDistance(p.ct, big.ct) * 6371 <= 1600);
  f = {type: "Feature", properties: f.properties, geometry: {type: "MultiPolygon", coordinates: keep.map(p => p.c)}};
}
fs.writeFileSync(out, geoPath(geoMercator().fitSize([+W, +H], f))(f)); console.log("ok", name);
