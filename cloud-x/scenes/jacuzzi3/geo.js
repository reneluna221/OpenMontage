import {THREE, V, cl, lerp, sm, sm5, track, shot, rng, canvasTex, softDot, vnoise, fbm} from "./common.js";
// Sección geológica animada: capas que crecen/decrecen, mar somero, evaporación, enterramiento, filtración y migración de salmuera
export function createGeo(renderer) {
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(35, 9 / 16, 0.1, 1500); const skyC = document.createElement("canvas"); skyC.width = 8; skyC.height = 256; const sx = skyC.getContext("2d"); const sg = sx.createLinearGradient(0, 0, 0, 256); sg.addColorStop(0, "#1c3552"); sg.addColorStop(0.45, "#5d7f96"); sg.addColorStop(0.72, "#d9b58c"); sg.addColorStop(1, "#f1d9b4"); sx.fillStyle = sg; sx.fillRect(0, 0, 8, 256); const skyT = new THREE.CanvasTexture(skyC); skyT.colorSpace = THREE.SRGBColorSpace;
  scene.background = skyT; scene.fog = new THREE.Fog(0xcfb99a, 120, 420);
  { const envS = new THREE.Scene(); const sph = new THREE.Mesh(new THREE.SphereGeometry(50, 24, 16), new THREE.MeshBasicMaterial({map: skyT, side: THREE.BackSide})); envS.add(sph); const sunB = new THREE.Mesh(new THREE.SphereGeometry(4, 12, 8), new THREE.MeshBasicMaterial({color: 0xfff1d0})); sunB.position.set(-30, 30, -20); envS.add(sunB); const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(envS, 0.02).texture; scene.environmentIntensity = 0.9; }
  const G = {scene, cam}; const BW = 30, BD = 22;
  const sun = new THREE.DirectionalLight(0xfff0d8, 2.6); sun.position.set(-50, 70, 60); scene.add(sun); scene.add(new THREE.HemisphereLight(0xaad0e0, 0x201810, 0.7));
  const rim = new THREE.DirectionalLight(0x4aa0c0, 0.9); rim.position.set(60, 20, -40); scene.add(rim);
  const strata = (base, seed, bands = 7) => canvasTex(512, 256, (c, w, h) => { const r = rng(seed); c.fillStyle = base; c.fillRect(0, 0, w, h); for (let i = 0; i < 1800; i++) { const v = 100 + r() * 130 | 0; c.fillStyle = `rgba(${v},${v},${v},${0.05 + r() * 0.12})`; c.fillRect(r() * w, r() * h, 1 + r() * 7, 1 + r() * 2); }
    for (let k = 0; k < bands; k++) { c.strokeStyle = `rgba(0,0,0,${0.10 + r() * 0.12})`; c.lineWidth = 1 + r() * 3; c.beginPath(); const y0 = (k + r()) * h / bands; c.moveTo(0, y0); for (let x = 0; x <= w; x += 16) c.lineTo(x, y0 + Math.sin(x * 0.03 + k) * 5 + (r() - 0.5) * 3); c.stroke(); } }, [1, 1]);
  const mk = (color, seed, rough = 0.9) => new THREE.MeshStandardMaterial({color: 0xffffff, map: strata("#" + color.toString(16).padStart(6, "0"), seed), roughness: rough, metalness: 0});
  const crackTex = (base, line, seed, cells) => canvasTex(512, 512, (c, w, h) => { const r = rng(seed); c.fillStyle = base; c.fillRect(0, 0, w, h); for (let i = 0; i < 5000; i++) { const v = 90 + r() * 150 | 0; c.fillStyle = `rgba(${v},${v},${v - 6},${0.04 + r() * 0.1})`; c.fillRect(r() * w, r() * h, 1 + r() * 5, 1 + r() * 4); }
    const pts = []; for (let i = 0; i < cells; i++) pts.push([r() * w, r() * h]); c.strokeStyle = line; c.lineWidth = 2.4; for (let y = 0; y < h; y += 4) for (let x = 0; x < w; x += 4) { let d1 = 1e9, d2 = 1e9; for (const [px, py] of pts) { const d = Math.hypot(x - px, y - py); if (d < d1) { d2 = d1; d1 = d; } else if (d < d2) d2 = d; } if (d2 - d1 < 3.2) { c.fillStyle = line; c.fillRect(x, y, 4, 4); } } }, [1, 1]);
  const topSalt = new THREE.MeshStandardMaterial({color: 0xffffff, map: crackTex("#efe8de", "rgba(120,110,100,.55)", 41, 70), roughness: 0.5}), topMud = new THREE.MeshStandardMaterial({color: 0xffffff, map: crackTex("#7a6247", "rgba(30,20,12,.6)", 43, 55), roughness: 0.95}), topRock = new THREE.MeshStandardMaterial({color: 0x555a62, roughness: 0.9});
  const multi = (side, top) => [side, side, top, side, side, side];
  const bedrock = new THREE.Mesh(new THREE.BoxGeometry(BW, 1, BD), multi(mk(0x4a4d55, 3), topRock)); bedrock.geometry.translate(0, 0.5, 0); bedrock.scale.y = 9; scene.add(bedrock);
  const saltMat = new THREE.MeshStandardMaterial({color: 0xfff6ee, map: canvasTex(256, 256, (c, w, h) => { const r = rng(9); c.fillStyle = "#f4eee6"; c.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { const s = 2 + r() * 9; c.fillStyle = `rgba(${200 + r() * 55 | 0},${190 + r() * 60 | 0},${185 + r() * 60 | 0},.${3 + (r() * 6 | 0)})`; c.fillRect(r() * w, r() * h, s, s); } }, [3, 1]), roughness: 0.55, metalness: 0});
  const salt = new THREE.Mesh(new THREE.BoxGeometry(BW, 1, BD), multi(saltMat, topSalt)); salt.geometry.translate(0, 0.5, 0); scene.add(salt);
  const ocols = [0x8a6f4a, 0x5e4f40, 0xa08c60, 0x4f453a, 0x7c6a4e]; const over = ocols.map((c, i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(BW, 1, BD), multi(mk(c, 20 + i, 0.95), topMud)); m.geometry.translate(0, 0.5, 0); scene.add(m); return m; });
  const waterMat = new THREE.MeshStandardMaterial({color: 0x2d93a6, transparent: true, opacity: 0.4, roughness: 0.03, metalness: 0.35, envMapIntensity: 1.6, depthWrite: false, side: THREE.DoubleSide}); const water = new THREE.Mesh(new THREE.BoxGeometry(BW, 1, BD), waterMat); water.geometry.translate(0, 0.5, 0); water.renderOrder = 4; scene.add(water);
  const wsurf = new THREE.Mesh(new THREE.PlaneGeometry(BW, BD, 40, 20), new THREE.MeshStandardMaterial({color: 0x7fd0e0, transparent: true, opacity: 0.35, roughness: 0.04, metalness: 0.4, depthWrite: false})); wsurf.rotation.x = -Math.PI / 2; wsurf.renderOrder = 4; scene.add(wsurf);
  const NC = 220, crys = new THREE.InstancedMesh(new THREE.OctahedronGeometry(0.5, 0), new THREE.MeshStandardMaterial({color: 0xfffaf2, roughness: 0.25, metalness: 0.1, emissive: 0x332e28, emissiveIntensity: 0.4}), NC); crys.frustumCulled = false; scene.add(crys); const cr = rng(51), cd = []; for (let i = 0; i < NC; i++) cd.push([(cr() - 0.5) * (BW - 1), (cr() - 0.5) * (BD - 1), 0.25 + cr() * 0.8, cr() * 6, cr()]);
  // sol
  const sunS = new THREE.Sprite(new THREE.SpriteMaterial({map: softDot, color: 0xffe2a8, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true})); sunS.scale.set(36, 36, 1); sunS.position.set(-34, 52, -20); scene.add(sunS);
  // vapor
  const NV = 360, vg = new THREE.BufferGeometry(), vp = new Float32Array(NV * 3), vr = rng(31), vs = []; for (let i = 0; i < NV; i++) vs.push([vr() * BW - BW / 2, vr() * BD - BD / 2, vr()]); vg.setAttribute("position", new THREE.BufferAttribute(vp, 3));
  const vapor = new THREE.Points(vg, new THREE.PointsMaterial({size: 1.3, map: softDot, transparent: true, opacity: 0, depthWrite: false, color: 0xf2e8d8, blending: THREE.NormalBlending})); vapor.frustumCulled = false; scene.add(vapor);
  // fracturas y flujo (cerca de la cara frontal z≈BD/2)
  const fz = BD / 2 + 0.25; const fr = [[-11, 3], [-4.5, -2], [2.5, 4], [8.5, -2], [12.5, 2]];
  const fracs = fr.map(([x, jit], i) => { const pts = []; for (let k = 0; k <= 10; k++) pts.push(V(x + Math.sin(k * 1.3 + i) * (1.4 + jit * 0.1), 9 + k * 3.4 + 1.5, fz)); return new THREE.CatmullRomCurve3(pts); });
  const fracMat = new THREE.MeshBasicMaterial({color: 0x39d6d0, transparent: true, opacity: 0}); const fracMeshes = fracs.map((c) => { const m = new THREE.Mesh(new THREE.TubeGeometry(c, 60, 0.22, 6), fracMat); scene.add(m); return m; });
  const NF = 520, fg = new THREE.BufferGeometry(), fpos = new Float32Array(NF * 3), fph = []; const frr = rng(77); for (let i = 0; i < NF; i++) fph.push([i % fracs.length, frr(), 0.6 + frr() * 0.8]); fg.setAttribute("position", new THREE.BufferAttribute(fpos, 3));
  const fm = new THREE.PointsMaterial({size: 1.0, map: softDot, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending, color: 0x6ff0e8}); const flow = new THREE.Points(fg, fm); flow.frustumCulled = false; scene.add(flow);
  // cabezal de salmuera (mancha ámbar-turquesa en la sal)
  const brineGlow = new THREE.Mesh(new THREE.BoxGeometry(BW * 0.98, 1, BD * 1.02), new THREE.MeshBasicMaterial({color: 0x2ce0d0, transparent: true, opacity: 0, blending: THREE.AdditiveBlending, depthWrite: false})); brineGlow.geometry.translate(0, 0.5, 0); scene.add(brineGlow);
  // cubeta en la superficie moderna (el lago)
  const bowlM = new THREE.Mesh(new THREE.CylinderGeometry(7, 7, 0.3, 40), new THREE.MeshStandardMaterial({color: 0x0b2b36, roughness: 0.1, metalness: 0.5, transparent: true, opacity: 0})); scene.add(bowlM);
  // estado en función del tiempo absoluto
  G.state = (t) => {
    // desenterramiento (rebobinado) y enterramiento
    const o = [0, 0, 0, 0, 0];
    for (let k = 0; k < 5; k++) { const rew = sm(42.9 + (4 - k) * 0.5, 42.9 + (4 - k) * 0.5 + 1.0, t); const fwd = sm(50.0 + k * 0.72, 50.0 + k * 0.72 + 1.0, t); o[k] = 3.6 * (t < 46.3 ? 1 - rew : fwd); }
    let S, wH; if (t < 46.3) { S = 7.0 - 6.5 * sm(45.0, 46.2, t); wH = 22 - 18 * sm(43.2, 45.6, t) + 0.0; } else { S = 0.5 + 6.5 * sm5(46.8, 50.2, t); wH = 4 - 3.7 * sm(46.6, 50.0, t); }
    if (t > 50.0) wH = 0.3 + 21.5 * sm(50.4, 54.0, t);
    return {o, S, wH};
  };
  G.update = (t, camS, opt = {}) => {
    const st = G.state(t); bedrock.position.y = 0; const sb = 9; salt.position.y = sb; salt.scale.y = Math.max(0.01, st.S); let y = sb + st.S; over.forEach((m, k) => { m.position.y = y; m.scale.y = Math.max(0.001, st.o[k]); m.visible = st.o[k] > 0.02; y += st.o[k]; });
    water.position.y = y; water.scale.y = Math.max(0.02, st.wH); wsurf.position.y = y + st.wH + 0.02; wsurf.material.opacity = 0.25 + 0.2 * sm(0, 10, st.wH);
    const ps = wsurf.geometry.attributes.position; for (let i = 0; i < ps.count; i++) ps.setZ(i, Math.sin(ps.getX(i) * 0.3 + t * 1.2) * 0.12 + Math.cos(ps.getY(i) * 0.4 - t * 0.9) * 0.1); ps.needsUpdate = true;
    const cs = sm(47.2, 50.0, t) * (t < 50.6 ? 1 : 1 - sm(50.6, 52.5, t)); const dc = new THREE.Object3D(); cd.forEach((q, i) => { dc.position.set(q[0], sb + st.S + 0.1, q[1]); dc.rotation.set(q[3], q[3] * 2, 0); dc.scale.set(q[2] * cs, q[2] * cs * (1.4 + q[4]), q[2] * cs); dc.updateMatrix(); crys.setMatrixAt(i, dc.matrix); }); crys.instanceMatrix.needsUpdate = true; crys.visible = cs > 0.02;
    const night = sm(52.5, 56.5, t); scene.fog.color.set(0xcfb99a).lerp(new THREE.Color(0x0b1e28), night); scene.backgroundIntensity = 1 - 0.85 * night; scene.environmentIntensity = 0.9 - 0.55 * night; sun.intensity = 2.6 - 1.3 * night;
    sunS.material.opacity = 0.55 + 0.45 * sm(46, 48, t) * (1 - sm(52.5, 54, t)); sunS.visible = t < 54.5;
    // vapor durante la evaporación
    const ev = sm(46.4, 47.2, t) * (1 - sm(50.0, 51.0, t)); vapor.material.opacity = ev * 0.55; if (ev > 0.01) { const vp2 = vapor.geometry.attributes.position; vs.forEach((q, i) => { const ph = (q[2] + t * 0.13 + i * 0.011) % 1; vp2.setXYZ(i, q[0] + Math.sin(t * 0.7 + i) * 1.4, y + st.wH + 0.5 + ph * 24, q[1] + Math.cos(t * 0.5 + i * 1.3) * 1.4); }); vp2.needsUpdate = true; }
    // filtración (53.9–58) y migración ascendente (61.5–66)
    const fl = opt.flow ?? (t >= 53.6 && t < 59 ? 1 : (t >= 61.0 ? 1 : 0)); const up = t >= 61.0; fracMat.opacity = fl * 0.9; fm.opacity = fl * 0.95; flow.visible = fl > 0.01; fracMeshes.forEach((m) => m.visible = fl > 0.01);
    brineGlow.position.y = sb; brineGlow.scale.y = st.S; brineGlow.material.opacity = (t >= 55.0 ? 0.25 * sm(55, 57.8, t) : 0) + (up ? 0.28 : 0); brineGlow.visible = brineGlow.material.opacity > 0.005;
    if (flow.visible) { const p3 = fg.attributes.position; for (let i = 0; i < NF; i++) { const [fi, ph0, sp] = fph[i]; let ph = (ph0 + t * 0.16 * sp) % 1; const u = up ? ph : 1 - ph; const c = fracs[fi].getPoint(cl(u, 0, 1)); const jx = Math.sin(i * 12.9 + t * 2) * 0.35, jy = Math.cos(i * 7.7 + t * 1.7) * 0.3; p3.setXYZ(i, c.x + jx, c.y + jy, c.z + 0.08); } p3.needsUpdate = true; fm.color.set(up ? 0x3fe7d6 : (t > 55.2 ? 0x7fe8e8 : 0x9ff0ff)); }
    bowlM.position.set(8, y + st.wH * 0 + 0.15, 0); bowlM.visible = false;
    const c = camS; cam.position.copy(c.p); cam.fov = c.fov; cam.updateProjectionMatrix(); cam.up.set(0, 1, 0); cam.lookAt(c.t); if (c.roll) cam.rotateZ(c.roll);
    renderer.render(scene, cam);
  };
  G.top = (t) => 9 + G.state(t).S + G.state(t).o.reduce((a, b) => a + b, 0);
  return G;
}
