// يصدّر حلقات اليابسة (Natural Earth 1:10m) إلى JSON بسيط لتوليد خامة الكرة
const topo = require("topojson-client");
const w = require("world-atlas/land-10m.json");
const land = topo.feature(w, w.objects.land);
const rings = [];
for (const f of land.features ?? [land]) {
  const g = f.geometry;
  const polys = g.type === "Polygon" ? [g.coordinates] : g.coordinates;
  for (const p of polys) rings.push(p.map((r) => r.map(([a, b]) => [+a.toFixed(4), +b.toFixed(4)])));
}
require("fs").writeFileSync(process.argv[2], JSON.stringify(rings));
console.log(rings.length, "polygons");
