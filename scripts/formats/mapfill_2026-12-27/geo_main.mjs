// Japan's four main islands and the islands close to them (Okinawa, Ryukyu and Ogasawara chains left out so the main islands can be drawn large).
// node geo_main.mjs "Japan" W H OUT.path ATLAS.json LONMIN LONMAX LATMIN LATMAX
import fs from "fs"; import {feature} from "topojson-client"; import {geoMercator, geoPath, geoCentroid, geoArea} from "d3-geo";
const [name, W, H, out, atlas, a, b, c, d] = process.argv.slice(2);
const topo = JSON.parse(fs.readFileSync(atlas));
const f = feature(topo, topo.objects.countries).features.find(x => x.properties.name === name);
if (!f) { console.error("country not found"); process.exit(3); }
const polys = (f.geometry.type === "Polygon" ? [f.geometry.coordinates] : f.geometry.coordinates);
let tot = 0, kept = 0;
const keep = polys.filter(p => { const g = {type: "Polygon", coordinates: p}; const [x, y] = geoCentroid(g); const ar = geoArea(g); tot += ar; const k = x >= +a && x <= +b && y >= +c && y <= +d; if (k) kept += ar; return k; });
const g = {type: "Feature", geometry: {type: "MultiPolygon", coordinates: keep}};
fs.writeFileSync(out, geoPath(geoMercator().fitSize([+W, +H], g))(g)); console.log("ok", keep.length, "of", polys.length, "polygons, land area kept", (100 * kept / tot).toFixed(2) + "%");
