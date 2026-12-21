/* Scroll-driven 3D tour of Shri Ram Enclave. Built from the traced plot geometry (same data as the plot explorer).
   Homes, trees and the surrounding neighbourhood are illustrative, drawn for scale and clarity only. */
import * as THREE from "../vendor/three/three.module.min.js";
import { mergeGeometries } from "../vendor/three/BufferGeometryUtils.js";

const clamp = (v, a, b) => Math.min(b, Math.max(a, v)), lerp = (a, b, t) => a + (b - a) * t, smooth = t => t * t * (3 - 2 * t);
const rng = seed => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const inside = (pt, poly) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [xi, yi] = poly[i], [xj, yj] = poly[j]; if ((yi > pt[1]) !== (yj > pt[1]) && pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi) + xi) c = !c; } return c; };
const segDist = (px, pz, ax, az, bx, bz) => { const dx = bx - ax, dz = bz - az, l = dx * dx + dz * dz || 1e-9, t = clamp(((px - ax) * dx + (pz - az) * dz) / l, 0, 1); return Math.hypot(px - (ax + t * dx), pz - (az + t * dz)); };
const lerpAngle = (a, b, t) => { let d = ((b - a + 540) % 360) - 180; return a + d * t; };

export async function mount(root) {
  const stick = root.querySelector(".story-stick"), host = root.querySelector(".story-cv");
  const cards = [...root.querySelectorAll(".sc")], N = cards.length;
  const pin = root.querySelector(".story-pin"), bar = root.querySelector(".tl-fill"), dots = [...root.querySelectorAll(".tl button")];
  const sbn = root.querySelector(".sbig b"), sbu = root.querySelector(".sbig span"), sbr = root.querySelector(".sbr");
  const data = await fetch("/assets/data/shri-ram-enclave-plots-v1.json").then(r => r.json());

  /* ---------- renderer (throws when WebGL is unavailable; the loader handles that) ---------- */
  const renderer = new THREE.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
  const small = Math.min(innerWidth, innerHeight) < 600;
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, small ? 1.5 : 1.75));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  const canvas = renderer.domElement; canvas.addEventListener("webglcontextlost", e => { e.preventDefault(); root.classList.remove("story-on"); root.classList.add("story-nogl"); }); canvas.style.cssText = "display:block;width:100%;height:100%"; canvas.setAttribute("aria-hidden", "true"); host.appendChild(canvas);

  /* ---------- world ---------- */
  const S = 1 / data.meta.pxPerFt, plots = data.plots;
  let x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9;
  for (const p of plots) for (const [x, y] of p.polygon) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
  y0 = Math.min(y0, data.mainRoad.y[0]); x0 = Math.min(x0, data.mainRoad.x[0]); x1 = Math.max(x1, data.mainRoad.x[1]);
  const CX = (x0 + x1) / 2, CY = (y0 + y1) / 2, HW = (x1 - x0) * S / 2, HD = (y1 - y0) * S / 2;
  const P = (x, y) => [(x - CX) * S, (y - CY) * S];
  const shapeOf = pts => new THREE.Shape(pts.map(([x, y]) => { const [wx, wz] = P(x, y); return new THREE.Vector2(wx, -wz); }));
  const flat = (g, y) => { g.rotateX(-Math.PI / 2); g.translate(0, y, 0); return g; };
  const prep = (g, color) => { if (g.index) g = g.toNonIndexed(); g.deleteAttribute("uv"); const c = new THREE.Color(color), n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = c.r; a[i * 3 + 1] = c.g; a[i * 3 + 2] = c.b; } g.setAttribute("color", new THREE.BufferAttribute(a, 3)); return g; };
  const vc = () => new THREE.MeshLambertMaterial({ vertexColors: true });
  const lam = c => new THREE.MeshLambertMaterial({ color: c });

  const scene = new THREE.Scene(); const SKY = "#f3e5cc"; scene.background = new THREE.Color(SKY); scene.fog = new THREE.Fog(SKY, 2600, 7800);
  const camera = new THREE.PerspectiveCamera(30, 1, 10, 14000);
  scene.add(new THREE.HemisphereLight(0xfff1dc, 0xd8c3a0, 2.0));
  const sun = new THREE.DirectionalLight(0xffdfb0, 2.7); sun.position.set(-620, 520, 360); sun.castShadow = true;
  const sc = sun.shadow.camera; sc.left = -HW * 1.15; sc.right = HW * 1.15; sc.top = HD * 1.2; sc.bottom = -HD * 1.2; sc.near = 50; sc.far = 2400;
  sun.shadow.mapSize.set(small ? 1024 : 2048, small ? 1024 : 2048); sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.5; scene.add(sun);
  const add = (geo, mat, o = {}) => { const m = new THREE.Mesh(geo, mat); Object.assign(m, o); scene.add(m); return m; };

  /* ground, site pad, tail */
  add(flat(new THREE.CircleGeometry(9000, 64), -0.4), lam("#f1e3c8"), { receiveShadow: true });
  add(flat(new THREE.ShapeGeometry(shapeOf(data.site.boundary)), -0.15), lam("#e6ebc9"), { receiveShadow: true });
  add(flat(new THREE.ShapeGeometry(shapeOf(data.site.tail)), -0.1), lam("#e9dcc0"), { receiveShadow: true });

  /* roads + a list of road segments (world) used to find which side of a plot faces the street */
  const segs = [], roadGeos = [];
  const pushSegs = ring => { for (let i = 0; i < ring.length; i++) { const a = P(...ring[i]), b = P(...ring[(i + 1) % ring.length]); segs.push([a[0], a[1], b[0], b[1]]); } };
  for (const r of data.roads) for (const poly of r.polygons) { const sh = shapeOf(poly[0]); sh.holes = poly.slice(1).map(h => shapeOf(h)); roadGeos.push(flat(new THREE.ShapeGeometry(sh), 0.05)); pushSegs(poly[0]); poly.slice(1).forEach(pushSegs); }
  if (roadGeos.length) add(mergeGeometries(roadGeos, false), lam("#6b6571"), { receiveShadow: true });
  const mr = data.mainRoad, [mx0, mz0] = P(mr.x[0], mr.y[0]), [mx1, mz1] = P(mr.x[1], mr.y[1]);
  { const g = new THREE.PlaneGeometry(mx1 - mx0, mz1 - mz0); flat(g, 0.06); g.translate((mx0 + mx1) / 2, 0, (mz0 + mz1) / 2); add(g, lam("#5c5662"), { receiveShadow: true }); pushSegs([[mr.x[0], mr.y[0]], [mr.x[1], mr.y[0]], [mr.x[1], mr.y[1]], [mr.x[0], mr.y[1]]]); }

  /* ---------- plots (colour = size) ---------- */
  const H = 1.3, plotGeos = [], world = [];
  for (const p of plots) {
    const ptsW = p.polygon.map(([x, y]) => P(x, y)); let cx = 0, cz = 0; ptsW.forEach(([x, z]) => { cx += x; cz += z; }); cx /= ptsW.length; cz /= ptsW.length;
    const inr = Math.max(6, (p.inradiusPx || 20) * S), f = clamp(1 - 0.9 / inr, 0.88, 0.97);
    const inset = ptsW.map(([x, z]) => [cx + (x - cx) * f, cz + (z - cz) * f]);
    const sh = new THREE.Shape(inset.map(([x, z]) => new THREE.Vector2(x, -z)));
    const g = new THREE.ExtrudeGeometry(sh, { depth: H, bevelEnabled: false }); g.rotateX(-Math.PI / 2);
    plotGeos.push(prep(g, p.color)); world.push({ p, pts: ptsW, inset, cx, cz });
  }
  add(mergeGeometries(plotGeos, false), vc(), { receiveShadow: true, castShadow: false });

  /* ---------- illustrative homes ---------- */
  const R = rng(20261221), houseGeos = [], treeGeos = [];
  const WALLS = ["#f6e7cc", "#efd0a8", "#e8b894", "#fbf3e3", "#e7c7b0", "#dfe6cf", "#f0dcc0"], ACC = ["#8a3a2a", "#b4532f", "#5a3d6b", "#2f6f73"];
  const box = (w, h, d, x, y, z, color) => { const g = new THREE.BoxGeometry(w, h, d); g.translate(x, y, z); return prep(g, color); };
  const tree = (x, z, sc2 = 1) => { const th = 4 * sc2; const t = new THREE.CylinderGeometry(.5 * sc2, .7 * sc2, th, 5); t.translate(x, H + th / 2, z); treeGeos.push(prep(t, "#7a5a3c")); const c = new THREE.IcosahedronGeometry(3.6 * sc2, 0); c.translate(x, H + th + 2.6 * sc2, z); treeGeos.push(prep(c, ["#86ad6c", "#9cc07a", "#6f9a5f", "#8fb36f"][(R() * 4) | 0])); };
  const homes = new Map();
  for (const w of world) {
    const { p, pts, inset } = w; if (p.areaSqYd < 55) continue;
    /* frame along the longest edge */
    let best = 0, ang = 0; for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]); if (l > best) { best = l; ang = Math.atan2(b[1] - a[1], b[0] - a[0]); } }
    const ux = Math.cos(ang), uz = Math.sin(ang), vx = -uz, vz = ux; let umin = 1e9, umax = -1e9, vmin = 1e9, vmax = -1e9;
    for (const [x, z] of inset) { const u = x * ux + z * uz, v = x * vx + z * vz; umin = Math.min(umin, u); umax = Math.max(umax, u); vmin = Math.min(vmin, v); vmax = Math.max(vmax, v); }
    const toW = (u, v) => [u * ux + v * vx, u * uz + v * vz], um = (umin + umax) / 2, vm = (vmin + vmax) / 2;
    const sides = [{ ax: "v", s: -1, pt: toW(um, vmin), n: [-vx, -vz] }, { ax: "v", s: 1, pt: toW(um, vmax), n: [vx, vz] }, { ax: "u", s: -1, pt: toW(umin, vm), n: [-ux, -uz] }, { ax: "u", s: 1, pt: toW(umax, vm), n: [ux, uz] }];
    let fr = sides[0], fd = 1e9; for (const sd of sides) { let m = 1e9; for (const sg of segs) m = Math.min(m, segDist(sd.pt[0], sd.pt[1], ...sg)); if (m < fd) { fd = m; fr = sd; } }
    const depth = fr.ax === "v" ? vmax - vmin : umax - umin, width = fr.ax === "v" ? umax - umin : vmax - vmin; if (depth < 16 || width < 12) continue;
    const floors = p.areaSqYd >= 150 ? (R() < .75 ? 2 : 1) : (R() < .42 ? 2 : 1);
    let hd = clamp(depth * .58, 12, 36), hw = clamp(width - 7, 10, 38), ok = false, C = null;
    for (let k = 0; k < 4 && !ok; k++) {
      const fc = (fr.ax === "v" ? (fr.s > 0 ? vmax : vmin) : (fr.s > 0 ? umax : umin)) - fr.s * (6 + hd / 2), oc = fr.ax === "v" ? um : vm;
      C = fr.ax === "v" ? toW(oc, fc) : toW(fc, oc);
      const rr = [[-hw / 2, -hd / 2], [hw / 2, -hd / 2], [hw / 2, hd / 2], [-hw / 2, hd / 2]], fw = fr.n, rt = [fw[1], -fw[0]];
      ok = rr.every(([a, b]) => inside([C[0] + rt[0] * a + fw[0] * b, C[1] + rt[1] * a + fw[1] * b], inset));
      if (!ok) { hw *= .88; hd *= .9; }
    }
    if (!ok) continue;
    const wall = WALLS[(R() * WALLS.length) | 0], acc = ACC[(R() * ACC.length) | 0], fh = 10.5, Hh = fh * floors, parts = [];
    parts.push(box(hw, Hh, hd, 0, H + Hh / 2, 0, wall));
    parts.push(box(hw + .9, 1.5, hd + .9, 0, H + Hh + .75, 0, "#fff6e6"));
    parts.push(box(hw * .3, 6.5, hd * .3, -hw * .25, H + Hh + 1.5 + 3.25, -hd * .2, wall));
    parts.push(box(3.2, 6.6, .5, hw * .22, H + 3.3, hd / 2 + .15, acc));
    parts.push(box(4.4, 3.8, .5, -hw * .22, H + 5.6, hd / 2 + .15, "#51607e"));
    if (floors === 2) { parts.push(box(hw * .5, .7, 3.4, 0, H + fh, hd / 2 + 1.7, "#fff6e6")); parts.push(box(4.4, 4.2, .5, -hw * .22, H + fh + 5.2, hd / 2 + .15, "#51607e")); parts.push(box(3.4, 4.2, .5, hw * .22, H + fh + 5.2, hd / 2 + .15, "#51607e")); }
    const phi = Math.atan2(fr.n[0], fr.n[1]), m = new THREE.Matrix4().makeRotationY(phi).setPosition(C[0], 0, C[1]);
    const hg = mergeGeometries(parts, false); hg.applyMatrix4(m); houseGeos.push(hg); homes.set(p.plotNumber, { C, phi, Hh });
    /* back-yard tree */
    const back = depth - 6 - hd; if (back > 9 && R() < .6) { const fc2 = (fr.ax === "v" ? (fr.s > 0 ? vmin : vmax) : (fr.s > 0 ? umin : umax)) + fr.s * (back * .35); const oc2 = (fr.ax === "v" ? um : vm) + (R() - .5) * width * .5; const t = fr.ax === "v" ? toW(oc2, fc2) : toW(fc2, oc2); if (inside(t, inset)) tree(t[0], t[1], .8 + R() * .4); }
  }
  /* street trees along the 30 ft road */
  { const bnd = data.site.boundary; for (let py = 190; py < 1110; py += 54) for (const sx of [-1, 1]) { const px = 902 + sx * 36; if (!inside([px, py], bnd)) continue; if (plots.some(p => inside([px, py], p.polygon))) continue; const [wx, wz] = P(px, py); tree(wx, wz, 1.1); } }
  if (houseGeos.length) add(mergeGeometries(houseGeos, false), vc(), { castShadow: true, receiveShadow: true });
  if (treeGeos.length) add(mergeGeometries(treeGeos, false), vc(), { castShadow: true });

  /* surrounding neighbourhood (illustrative blocks) */
  { const g = [], Rn = rng(77); let n = 0; while (n < 520) { const a = Rn() * 6.283, r = 650 + Rn() * 2600, x = Math.cos(a) * r * 1.2, z = Math.sin(a) * r;
      if (Math.abs(x) < HW + 90 && Math.abs(z) < HD + 90) continue; const w = 16 + Rn() * 34, d = 16 + Rn() * 30, h = 9 + Rn() * 16; const b = new THREE.BoxGeometry(w, h, d); b.rotateY(Rn() * 1.2); b.translate(x, h / 2 - .2, z); g.push(prep(b, ["#e3d3b8", "#d9c4a5", "#ead9c0", "#cdb89b", "#e6c9a8"][(Rn() * 5) | 0])); n++; }
    add(mergeGeometries(g, false), vc(), { castShadow: false, receiveShadow: true }); }

  /* entrance gate across the 30 ft road */
  const [gx, gz] = P(902, 126), gate = new THREE.Group(); gate.position.set(gx, 0, gz);
  { const gold = lam("#e5b04a"), pale = lam("#f6e3a6");
    for (const sx of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(3.4, 22, 3.4), gold); m.position.set(sx * 19, 11, 0); m.castShadow = true; gate.add(m); const c = new THREE.Mesh(new THREE.BoxGeometry(4.6, 1.4, 4.6), pale); c.position.set(sx * 19, 22.7, 0); gate.add(c); }
    const bm = new THREE.Mesh(new THREE.BoxGeometry(42, 3.4, 3.4), pale); bm.position.y = 21; bm.castShadow = true; gate.add(bm);
    const cv = document.createElement("canvas"); cv.width = 1024; cv.height = 256; const cx = cv.getContext("2d"); cx.fillStyle = "#26102f"; cx.fillRect(0, 0, 1024, 256); cx.strokeStyle = "#ffc23c"; cx.lineWidth = 8; cx.strokeRect(10, 10, 1004, 236);
    cx.fillStyle = "#ffd36a"; cx.textAlign = "center"; cx.font = "600 92px Fraunces, Georgia, serif"; cx.fillText("SHRI RAM ENCLAVE", 512, 128); cx.fillStyle = "#fff1d6"; cx.font = "600 38px Manrope, Arial, sans-serif"; cx.fillText("RABUPURA · G.B. NAGAR", 512, 192);
    const tx = new THREE.CanvasTexture(cv); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 4;
    for (const sd of [1, -1]) { const pl = new THREE.Mesh(new THREE.PlaneGeometry(36, 9), new THREE.MeshBasicMaterial({ map: tx })); pl.position.set(0, 27, sd * 1.8); if (sd < 0) pl.rotation.y = Math.PI; gate.add(pl); } }
  scene.add(gate);

  /* ---------- highlighted plots, outline rings ---------- */
  const near = (arr, [tx, tz]) => arr.slice().sort((a, b) => Math.hypot(a.cx - tx, a.cz - tz) - Math.hypot(b.cx - tx, b.cz - tz));
  const pick = (area, ref) => { const L = world.filter(w => Math.abs(w.p.areaSqYd - area) < .5 && homes.has(w.p.plotNumber)); return near(L.length ? L : world.filter(w => Math.abs(w.p.areaSqYd - area) < .5), ref)[0]; };
  const h100 = pick(100, [gx, gz + 220]), h200 = pick(200, [0, 0]), h73 = pick(73.33, [0, 0]);
  const ring = w => { if (!w) return null; const R2 = Math.sqrt(w.p.areaSqYd * 9 * .0929 * 10.764 / Math.PI) || 14, t = 1.2, so = 1 + .5 * t / R2 * 2, si = 1 - .5 * t / R2 * 2;
    const sc2 = k => new THREE.Shape(w.inset.map(([x, z]) => new THREE.Vector2(w.cx + (x - w.cx) * k, -(w.cz + (z - w.cz) * k)))); const sh = sc2(so); sh.holes = [new THREE.Path(sc2(si).getPoints())];
    const g = new THREE.ShapeGeometry(sh); flat(g, H + .25); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: "#ff3d2e", transparent: true, opacity: .95 })); m.visible = false; scene.add(m); return m; };
  const rings = [null, null, ring(h100), ring(h200), ring(h73), null, null], pinPlots = [null, null, h100, h200, h73, null, null];

  /* ---------- camera chapters ---------- */
  const V = (x, y, z) => new THREE.Vector3(x, y, z), cen = w => V(w.cx, 2, w.cz);
  const anchors = [
    { T: V(0, 0, 0), D: Math.max(HW, HD) * 3.1, az: 28, el: 50 },
    { T: V(gx, 10, gz + 70), D: 200, az: 168, el: 14 },
    { T: h100 ? cen(h100) : V(0, 0, 0), D: 185, az: 24, el: 37 },
    { T: h200 ? cen(h200) : V(0, 0, 0), D: 265, az: -26, el: 38 },
    { T: h73 ? cen(h73) : V(0, 0, 0), D: 160, az: 32, el: 36 },
    { T: V(0, 0, 0), D: Math.max(HW, HD) * 3.0, az: 0, el: 82 },
    { T: V(0, 0, -HD * .2), D: Math.max(HW, HD) * 6.2, az: 70, el: 24 },
  ].slice(0, N);
  const cur = { T: anchors[0].T.clone(), D: anchors[0].D, az: anchors[0].az, el: anchors[0].el };
  const want = f => { const i = Math.min(N - 2, Math.floor(f)), t = f - i, e = smooth(clamp((t - .28) / .46, 0, 1)), a = anchors[i], b = anchors[i + 1]; return { T: a.T.clone().lerp(b.T, e), D: Math.exp(lerp(Math.log(a.D), Math.log(b.D), e)), az: lerpAngle(a.az, b.az, e), el: lerp(a.el, b.el, e) }; };

  /* ---------- stats panel / cards / timeline ---------- */
  const stats = cards.map(c => JSON.parse(c.dataset.stat || "{}")); let active = -1;
  const setChapter = i => {
    if (i === active) return; active = i;
    root.classList.toggle("story-moved", i > 0); cards.forEach((c, k) => c.classList.toggle("on", k === i)); dots.forEach((d, k) => { d.classList.toggle("on", k === i); d.classList.toggle("past", k < i); d.setAttribute("aria-current", k === i ? "step" : "false"); });
    const s = stats[i] || {}; sbn.textContent = s.n || ""; sbu.textContent = s.u || "";
    sbr.innerHTML = (s.rows || []).map(([a, b]) => `<li><span>${a}</span><b>${b}</b></li>`).join("");
    const big = root.querySelector(".sbig"); big.classList.remove("roll"); void big.offsetWidth; big.classList.add("roll");
    rings.forEach((r, k) => { if (r) r.visible = k === i; });
    if (pin) { const w = pinPlots[i]; pin.hidden = !w; if (w) pin.querySelector("b").textContent = "Plot " + w.p.plotNumber; if (w) pin.querySelector("span").textContent = (w.p.areaSqYd + "").replace(/\.0+$/, "") + " sq. yd."; }
  };
  dots.forEach((d, k) => d.addEventListener("click", () => { const total = root.offsetHeight - innerHeight, top = root.getBoundingClientRect().top + scrollY; scrollTo({ top: top + total * (k / (N - 1)) + 2, behavior: "smooth" }); }));

  /* ---------- loop ---------- */
  let prog = 0, vis = true, last = performance.now(), W = 0, Hn = 0;
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const readProgress = () => { const r = root.getBoundingClientRect(), total = Math.max(1, root.offsetHeight - innerHeight); prog = clamp(-r.top / total, 0, 1); };
  addEventListener("scroll", readProgress, { passive: true }); readProgress();
  const resize = () => { W = stick.clientWidth; Hn = stick.clientHeight; renderer.setSize(W, Hn, false); camera.aspect = W / Hn; camera.updateProjectionMatrix(); };
  new ResizeObserver(resize).observe(stick); resize();
  new IntersectionObserver(e => { vis = e[0].isIntersecting; if (vis) last = performance.now(); }, { rootMargin: "100px" }).observe(root);
  const pv = new THREE.Vector3();
  function frame(now) {
    requestAnimationFrame(frame); if (!vis || document.hidden) return;
    const dt = Math.min(.05, (now - last) / 1000); last = now; const f = prog * (N - 1), d = want(f), k = reduce ? 1 : 1 - Math.exp(-dt * 5.5);
    cur.T.lerp(d.T, k); cur.D = lerp(cur.D, d.D, k); cur.az = lerpAngle(cur.az, d.az, k); cur.el = lerp(cur.el, d.el, k);
    const az = (cur.az + (reduce ? 0 : Math.sin(now / 5200) * 1.6)) * Math.PI / 180, el = cur.el * Math.PI / 180;
    camera.position.set(cur.T.x + cur.D * Math.sin(az) * Math.cos(el), cur.T.y + cur.D * Math.sin(el), cur.T.z + cur.D * Math.cos(az) * Math.cos(el)); camera.lookAt(cur.T);
    setChapter(clamp(Math.round(f), 0, N - 1));
    if (bar) bar.style.width = (prog * 100).toFixed(1) + "%";
    const r = rings[active]; if (r) r.material.opacity = .7 + .3 * Math.sin(now / 320);
    if (pin && !pin.hidden && pinPlots[active]) { const w = pinPlots[active]; pv.set(w.cx, H + 26, w.cz).project(camera); pin.style.transform = `translate(${((pv.x * .5 + .5) * W).toFixed(1)}px,${((-pv.y * .5 + .5) * Hn).toFixed(1)}px) translate(-50%,-100%)`; pin.style.opacity = pv.z < 1 ? 1 : 0; }
    renderer.render(scene, camera);
  }
  setChapter(0); requestAnimationFrame(frame);
  root.classList.add("story-on");
}
