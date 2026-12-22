// Country outline as an SVG path, fitted to W x H (Mercator). Used by make_mapfill.py.  node geo_path.mjs "<country name>" W H OUT.path [ATLAS.json]
import fs from "fs"; import {feature} from "topojson-client"; import {geoMercator, geoPath} from "d3-geo";
const [name, W, H, out, atlas] = process.argv.slice(2);
const topo = JSON.parse(fs.readFileSync(atlas));
const f = feature(topo, topo.objects.countries).features.find(d => d.properties.name === name);
if (!f) { console.error("country not found: " + name); process.exit(3); }
fs.writeFileSync(out, geoPath(geoMercator().fitSize([+W, +H], f))(f)); console.log("ok", name);
