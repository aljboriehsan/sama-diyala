import * as THREE from "three";

export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const TOTAL = 36;
export const FOV = 30;

// المدن: الاسم العربي، العرض، الطول، جهة الاسم بالنسبة للنقطة
export type City = { name: string; lat: number; lon: number; dx: number; dy: number; anchor: "start" | "end" | "middle"; b: number };
export const BAGHDAD = { lat: 33.31, lon: 44.36 };
// الدفعات: كل 4–5 طائرات تنطلق معاً، والدفعة التالية بعد 1.7 ث (القريبة أولاً والبعيدة آخراً)
// dx وdy: موضع الاسم من النقطة؛ end = الاسم يسار النقطة، start = يمينها، middle = فوقها أو تحتها
export const CITIES: City[] = [
  { name: "الكويت", lat: 29.37, lon: 47.98, dx: 14, dy: 10, anchor: "start", b: 0 },
  { name: "المنامة", lat: 26.23, lon: 50.59, dx: 14, dy: 12, anchor: "start", b: 0 },
  { name: "عمّان", lat: 31.95, lon: 35.93, dx: 0, dy: 36, anchor: "middle", b: 0 },
  { name: "بيروت", lat: 33.89, lon: 35.5, dx: -14, dy: 0, anchor: "end", b: 0 },
  { name: "دبي", lat: 25.2, lon: 55.27, dx: 14, dy: 32, anchor: "start", b: 0 },
  { name: "الشارقة", lat: 25.35, lon: 55.42, dx: 14, dy: -20, anchor: "start", b: 1 },
  { name: "إسطنبول", lat: 41.01, lon: 28.98, dx: 0, dy: -26, anchor: "middle", b: 1 },
  { name: "أنقرة", lat: 39.93, lon: 32.86, dx: 14, dy: 10, anchor: "start", b: 1 },
  { name: "باكو", lat: 40.41, lon: 49.87, dx: 14, dy: -6, anchor: "start", b: 1 },
  { name: "مسقط", lat: 23.59, lon: 58.41, dx: 14, dy: 24, anchor: "start", b: 1 },
  { name: "القاهرة", lat: 30.04, lon: 31.24, dx: -14, dy: 22, anchor: "end", b: 2 },
  { name: "أنطاليا", lat: 36.9, lon: 30.7, dx: 0, dy: 38, anchor: "middle", b: 2 },
  { name: "سامسون", lat: 41.29, lon: 36.33, dx: 0, dy: -26, anchor: "middle", b: 2 },
  { name: "موسكو", lat: 55.76, lon: 37.62, dx: 0, dy: -26, anchor: "middle", b: 2 },
  { name: "كراتشي", lat: 24.86, lon: 67.0, dx: 14, dy: 14, anchor: "start", b: 2 },
  { name: "تونس", lat: 36.81, lon: 10.18, dx: 0, dy: 38, anchor: "middle", b: 3 },
  { name: "لاهور", lat: 31.55, lon: 74.34, dx: 14, dy: 22, anchor: "start", b: 3 },
  { name: "إسلام آباد", lat: 33.68, lon: 73.05, dx: -14, dy: -12, anchor: "end", b: 3 },
  { name: "نيودلهي", lat: 28.61, lon: 77.21, dx: 14, dy: 8, anchor: "start", b: 3 },
  { name: "مومباي", lat: 19.08, lon: 72.88, dx: -14, dy: 24, anchor: "end", b: 3 },
  { name: "أحمد آباد", lat: 23.02, lon: 72.57, dx: -14, dy: -6, anchor: "end", b: 4 },
  { name: "بكين", lat: 39.9, lon: 116.4, dx: -14, dy: -14, anchor: "end", b: 4 },
  { name: "غوانزو", lat: 23.13, lon: 113.26, dx: 0, dy: 38, anchor: "middle", b: 4 },
  { name: "كوالالمبور", lat: 3.14, lon: 101.69, dx: 0, dy: 38, anchor: "middle", b: 4 },
];
export const BATCHES = [3.9, 5.6, 7.3, 9.0, 10.7];
export const LABEL_HOLD = 3.3; // يبقى الاسم ظاهراً بعد الوصول ثم يخفت، وتبقى النقطة

export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const easeInOut = (x: number) => {
  x = clamp(x);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
export const easeOut = (x: number) => 1 - Math.pow(1 - clamp(x), 3);
export const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
export const seg = (t: number, a: number, b: number) => clamp((t - a) / (b - a));

// نقطة على كرة نصف قطرها 1 بنفس إسقاط SphereGeometry في three
export const ll2v = (lat: number, lon: number, r = 1) => {
  const la = (lat * Math.PI) / 180;
  const lo = (lon * Math.PI) / 180;
  return new THREE.Vector3(Math.cos(lo) * Math.cos(la) * r, Math.sin(la) * r, -Math.sin(lo) * Math.cos(la) * r);
};

export const CAMZ = 10;
export const camera = (() => {
  const c = new THREE.PerspectiveCamera(FOV, W / H, 0.01, 100);
  c.position.set(0, 0, CAMZ);
  c.lookAt(0, 0, 0);
  c.updateMatrixWorld();
  c.updateProjectionMatrix();
  return c;
})();

export type GlobeState = { lat: number; lon: number; dist: number; y: number };

// حالة الكرة عبر الزمن (الثواني على الفويس أوفر)
export const T = {
  pullStart: 3.6,
  pullEnd: 12.4,
  endStart: 17.5,
  endDone: 19.2,
};
const S0: GlobeState = { lat: 33.0, lon: 43.8, dist: 1.97, y: 0 };
const S1: GlobeState = { lat: 33.0, lon: 43.8, dist: 1.8, y: 0 };
const S2: GlobeState = { lat: 33, lon: 61, dist: 6.3, y: -0.38 };
const S3: GlobeState = { lat: 32, lon: 64, dist: 6.0, y: -0.38 };
// الختام: الكرة تنزل فيصير أعلاها أفقاً عند y≈1480
const horizonY = (dist: number, target: number) => {
  let lo = -3, hi = 0;
  for (let i = 0; i < 40; i++) {
    const gy = (lo + hi) / 2;
    const pos = new THREE.Vector3(0, gy, CAMZ - dist);
    let top = Infinity;
    for (let k = 0; k <= 400; k++) {
      const th = (k / 400) * Math.PI;
      const p = new THREE.Vector3(0, Math.sin(th), Math.cos(th)).add(pos);
      const n = p.clone().sub(pos);
      if (n.dot(camera.position.clone().sub(p)) < 0) continue;
      const q = p.project(camera);
      top = Math.min(top, ((1 - q.y) / 2) * H);
    }
    if (top < target) hi = gy; else lo = gy;
  }
  return (lo + hi) / 2;
};
const ED = 2.7;
const EY = horizonY(ED, 1480);
const S4: GlobeState = { lat: -32, lon: 42, dist: ED, y: EY };
const S5: GlobeState = { lat: -32, lon: 50, dist: ED, y: EY };

const mix = (a: GlobeState, b: GlobeState, p: number): GlobeState => ({
  lat: lerp(a.lat, b.lat, p),
  lon: lerp(a.lon, b.lon, p),
  dist: lerp(a.dist, b.dist, p),
  y: lerp(a.y, b.y, p),
});

export const globeState = (t: number): GlobeState => {
  if (t < T.pullStart) return mix(S0, S1, easeOut(t / T.pullStart));
  if (t < T.pullEnd) {
    const p = easeInOut(seg(t, T.pullStart, T.pullEnd));
    // الابتعاد أبطأ في أوله: المسافة تتبع منحنى أسّياً حتى يبقى الإحساس بالسرعة ثابتاً
    const d = S1.dist * Math.pow(S2.dist / S1.dist, p);
    return { ...mix(S1, S2, p), dist: d };
  }
  if (t < T.endStart) return mix(S2, S3, seg(t, T.pullEnd, T.endStart));
  if (t < T.endDone) return mix(S3, S4, easeInOut(seg(t, T.endStart, T.endDone)));
  return mix(S4, S5, seg(t, T.endDone, TOTAL));
};

export const globeTransform = (s: GlobeState) => {
  const euler = new THREE.Euler((s.lat * Math.PI) / 180, (-(90 + s.lon) * Math.PI) / 180, 0, "XYZ");
  const pos = new THREE.Vector3(0, s.y, CAMZ - s.dist);
  return { euler, pos };
};

export type Proj = { x: number; y: number; visible: boolean; depth: number };
export const makeProjector = (s: GlobeState) => {
  const { euler, pos } = globeTransform(s);
  const C = camera.position;
  return (local: THREE.Vector3): Proj => {
    const p = local.clone().applyEuler(euler).add(pos);
    // هل تحجبها الكرة؟
    const d = p.clone().sub(C);
    const L = d.length();
    d.divideScalar(L);
    const oc = C.clone().sub(pos);
    const b = oc.dot(d);
    const c = oc.lengthSq() - 1;
    const disc = b * b - c;
    let visible = true;
    if (disc > 0) {
      const t0 = -b - Math.sqrt(disc);
      if (t0 > 0 && t0 < L - 1e-4) visible = false;
    }
    const n = p.clone().project(camera);
    return { x: ((n.x + 1) / 2) * W, y: ((1 - n.y) / 2) * H, visible, depth: L };
  };
};

// قوس الرحلة: دائرة عظمى مرفوعة عن السطح
export const arcPoint = (a: THREE.Vector3, b: THREE.Vector3, s: number) => {
  const ang = a.angleTo(b);
  const sin = Math.sin(ang);
  const p = a
    .clone()
    .multiplyScalar(Math.sin((1 - s) * ang) / sin)
    .add(b.clone().multiplyScalar(Math.sin(s * ang) / sin));
  const h = (0.03 + 0.22 * ang) * Math.sin(Math.PI * s);
  return p.normalize().multiplyScalar(1 + h);
};

// مواعيد الرحلات: دفعات متتالية، والمدة حسب المسافة
const A0 = ll2v(BAGHDAD.lat, BAGHDAD.lon);
const counters = [0, 0, 0, 0, 0];
export const FLIGHTS = CITIES.map((c) => {
  const B = ll2v(c.lat, c.lon);
  const ang = A0.angleTo(B);
  const start = BATCHES[c.b] + counters[c.b]++ * 0.12;
  const dur = 2.3 + 2.6 * Math.min(1, ang / 1.1);
  return { city: c, A: A0, B, ang, start, end: start + dur };
});
