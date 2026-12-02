import {THREE, V, cl, lerp, sm, lightCone, softDot, rng} from "./common.js";
import {EffectComposer} from "three/addons/postprocessing/EffectComposer.js"; import {RenderPass} from "three/addons/postprocessing/RenderPass.js"; import {BokehPass} from "three/addons/postprocessing/BokehPass.js"; import {OutputPass} from "three/addons/postprocessing/OutputPass.js";
import {FLOOR, R, BRINE_Y, BOWL_FLOOR, height, buildTerrain, buildRocks, buildBrine, bowl, rEff, buildCut, updateCut} from "./terrain.js";
import {buildROV} from "./rov.js"; import {buildShip} from "./ship.js"; import {buildCrab, buildMussels, buildMats} from "./fauna.js"; import {buildSky, buildSurface, buildRays, buildSnow} from "./ocean.js";
export function createWorld(renderer) {
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(35, 9 / 16, 0.1, 4000);
  const W = {scene, cam, FLOOR, R};
  // luz
  const sun = new THREE.DirectionalLight(0xfff0d8, 3); sun.position.set(-60, 90, -80); scene.add(sun);
  const hemi = new THREE.HemisphereLight(0x6fb8d0, 0x0a2028, 0.5); scene.add(hemi);
  const camL = new THREE.PointLight(0x7fc4d8, 0, 60, 1.6); scene.add(camL);
  const fill = new THREE.DirectionalLight(0x4a90b0, 0); fill.position.set(90, 28, 35); scene.add(fill); // relleno artístico de baja intensidad en el fondo (visibilidad)
  // cielo
  const dome = new THREE.Mesh(new THREE.SphereGeometry(1200, 24, 16), new THREE.ShaderMaterial({side: THREE.BackSide, depthWrite: false, fog: false, uniforms: {uSun: {value: V(-0.55, 0.42, -0.72).normalize()}},
    vertexShader: `varying vec3 vD; void main(){ vD = normalize(position); gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform vec3 uSun; varying vec3 vD; void main(){ float y=vD.y; vec3 c = mix(vec3(0.97,0.89,0.76), vec3(0.88,0.74,0.60), smoothstep(0.,0.08,y)); c = mix(c, vec3(0.55,0.72,0.84), smoothstep(0.05,0.35,y)); c = mix(c, vec3(0.17,0.36,0.58), smoothstep(0.3,0.95,y)); float s = max(dot(vD,uSun),0.); c += vec3(1.,.82,.55)*(pow(s,500.)*8.+pow(s,18.)*0.45); if(y<0.) c = vec3(0.86,0.80,0.70); gl_FragColor = vec4(c,1.); }`})); dome.renderOrder = -10; scene.add(dome);
  const surface = buildSurface(); scene.add(surface); const rays = buildRays(); scene.add(rays);
  // fondo
  const terrain = buildTerrain(); scene.add(terrain); const rocks = buildRocks(); scene.add(rocks); const mats = buildMats(); scene.add(mats); const brine = buildBrine(); scene.add(brine);
  const mussels = buildMussels(); scene.add(mussels);
  const rov = buildROV(); scene.add(rov); const ship = buildShip(); ship.position.set(-8, 0, 6); scene.add(ship);
  // cable
  const tetherMat = new THREE.MeshStandardMaterial({color: 0xd9a028, roughness: 0.6}); let tether = new THREE.Mesh(new THREE.BufferGeometry(), tetherMat); scene.add(tether); W.tether = tether;
  const snow = buildSnow(1500); scene.add(snow);
  // cangrejos
  const crab = buildCrab(1.15, 3); scene.add(crab); W.crab = crab;
  const dead = []; const dr = rng(404); const shore = [[2.55, 0.5], [2.78, 1.4], [2.98, 0.2], [3.25, 1.0], [3.5, 0.6], [3.78, 1.6]];
  const shoreR = (a) => { for (let r = 2; r < R * 1.8 + 8; r += 0.1) if (height(Math.cos(a) * r, Math.sin(a) * r) > BRINE_Y + 0.35) return r; return R + 2; }; // ángulos alrededor del borde
  shore.forEach(([a, k], i) => { const c = buildCrab(1.25 + dr() * 0.5, 10 + i, true); scene.add(c); dead.push({c, a, k, sr: shoreR(a)}); });
  // cascada/fill de salmuera: partículas que bajan por la pendiente hacia la cubeta
  const NS = 520, sg = new THREE.BufferGeometry(), sp = new Float32Array(NS * 3), sa = new Float32Array(NS * 2); const sr = rng(61); for (let i = 0; i < NS; i++) { sa[i * 2] = sr() * 6.283; sa[i * 2 + 1] = sr(); }
  sg.setAttribute("position", new THREE.BufferAttribute(sp, 3)); const streams = new THREE.Points(sg, new THREE.PointsMaterial({size: 0.35, map: softDot, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: 0x8fe6e0, opacity: 0})); streams.frustumCulled = false; scene.add(streams);
  const cutFace = buildCut(); cutFace.visible = false; scene.add(cutFace); const cutPlane = new THREE.Plane(V(1, 0, 0), 1e5); renderer.localClippingEnabled = true;
  const clipAll = () => { [terrain, rocks, mats, mussels, crab, ...dead.map((d) => d.c)].forEach((o) => o.traverse((m) => { if (m.material) { (Array.isArray(m.material) ? m.material : [m.material]).forEach((q) => { q.clippingPlanes = [cutPlane]; }); } })); }; clipAll();
  // helpers
  W.groundAt = (x, z, yaw) => { const y = height(x, z); const e = 0.6; const sx = (height(x + e, z) - height(x - e, z)) / (2 * e), sz = (height(x, z + e) - height(x, z - e)) / (2 * e); return {y, tiltX: Math.atan(sz) , tiltZ: -Math.atan(sx)}; };
  W.deadXZ = (i) => { const D = dead[i]; const rr = D.sr + 0.35 + D.k * 0.9; const x = Math.cos(D.a) * rr, z = Math.sin(D.a) * rr; return {x, z, y: height(x, z), a: D.a, ox: Math.cos(D.a), oz: Math.sin(D.a)}; };
  W.update = (t, s) => {
    const c = s.cam; cam.position.copy(c.p); cam.fov = c.fov; cam.updateProjectionMatrix(); cam.up.set(0, 1, 0); cam.lookAt(c.t); if (c.roll) cam.rotateZ(c.roll);
    const camY = c.p.y, d = Math.max(0, -camY), under = camY < 0.0; const dRov = Math.max(0, -s.rov.pos.y);
    const dl = under ? d : 0;
    sun.intensity = under ? 2.6 * Math.exp(-dl / 16) : 3.2; sun.color.set(under ? 0x9fd8e8 : 0xfff0d8);
    hemi.intensity = under ? (s.amb ?? 0.5) + 0.8 * Math.exp(-dl / 22) : 1.1; camL.intensity = (s.camLight ?? 0) * 60; camL.position.copy(c.p).add(V(0.5, 0.8, 0)); hemi.color.setHex(under ? 0x4aa6bd : 0xbfd9e8); hemi.groundColor.setHex(0x0b2630);
    fill.intensity = (s.fill ?? 0.25) * sm(40, 120, dl) * 3.0;
    // niebla/ambiente según profundidad
    const f1 = new THREE.Color(0x13a0b0), f2 = new THREE.Color(0x07313f), f3 = new THREE.Color(0x0a3948); const fc = under ? (dl < 30 ? f1.clone().lerp(f2, sm(0, 30, dl)) : f2.clone().lerp(f3, sm(30, 110, dl))) : new THREE.Color(0xdbcdb2);
    if (s.fogColor) fc.set(s.fogColor);
    const fd = under ? lerp(0.014, 0.012, sm(0, 120, dl)) * (s.fogMul ?? 1) : 0.0016; scene.fog = scene.fog || new THREE.FogExp2(fc, fd); scene.fog.color.copy(fc); scene.fog.density = fd;
    scene.background = under ? fc : null; dome.visible = !under; dome.position.copy(c.p);
    surface.userData.u.uT.value = t; surface.userData.u.uFogC.value.copy(fc); surface.userData.u.uFogD.value = fd; surface.userData.u.uBright.value = 1.0 * Math.exp(-Math.max(0, d - 0) / 30) * 1.0 + 0.0;
    surface.userData.u.uUnder.value.set(0x35c2cf).multiplyScalar(Math.exp(-d / 70));
    if (s.splash) surface.userData.u.uSplash.value.set(s.splash[0], s.splash[1], s.splash[2], 1);
    rays.visible = under || camY < 8; rays.userData.mat.uniforms.uI.value = sm(-70, -4, camY) * (s.rays ?? 1) * 1.1; rays.userData.mat.uniforms.uT.value = t; rays.position.set(Math.round(c.p.x / 60) * 0, 0, 0);
    // ROV
    const r = s.rov; rov.visible = r.visible !== false; rov.position.copy(r.pos); rov.rotation.set(r.pitch ?? 0, r.yaw ?? 0, r.roll ?? 0, "YXZ"); rov.update(t, {lights: r.lights ?? 0, thr: r.thr ?? 0.4, arm: r.arm ?? 0.5, camPan: r.camPan ?? 0});
    // cable: del ROV al pórtico del barco
    tether.visible = s.tether !== false && rov.visible; if (tether.visible) { rov.updateMatrixWorld(true); const a = V(0, 1.15, -0.1).applyMatrix4(rov.matrixWorld); ship.updateMatrixWorld(true); const b = ship.userData.tetherAnchor.clone().applyMatrix4(ship.matrixWorld); b.y = Math.min(b.y, 11);
      const mid = a.clone().lerp(b, 0.5); const drift = V(Math.sin(t * 0.25) * 2.2 + 3, 0, Math.cos(t * 0.19) * 2.0); const pts = [a, a.clone().lerp(b, 0.15).add(drift.clone().multiplyScalar(0.35)), mid.add(drift), a.clone().lerp(b, 0.85).add(drift.clone().multiplyScalar(0.4)), b];
      tether.geometry.dispose(); tether.geometry = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), s.tetherSegs ?? 120, 0.07, 6, false); }
    ship.visible = s.ship !== false;
    // luces del ROV → brine shader y sombras
    const bu = brine.userData.u; bu.uT.value = t; const lampsW = rov.userData.lamps; rov.updateMatrixWorld(true);
    lampsW.forEach((l, i) => { l.sp.castShadow = (i === 0 && (r.lights ?? 0) > 0.05 && (s.shadows ?? true)); if (l.sp.castShadow) { l.sp.shadow.mapSize.set(1024, 1024); l.sp.shadow.camera.near = 0.6; l.sp.shadow.camera.far = 90; l.sp.shadow.bias = -0.0008; l.sp.shadow.radius = 4; }
      const p = V(), tg = V(); l.sp.getWorldPosition(p); l.sp.target.getWorldPosition(tg); bu.uLamp.value[i].set(p.x, p.y, p.z, (r.lights ?? 0) * 2.2 * (i < 2 ? 1 : 0.55)); bu.uDir.value[i].copy(tg.sub(p).normalize()); bu.uCol.value[i].set(0.78, 0.92, 1.0); });
    bu.uFogC.value.copy(fc); bu.uFogD.value = fd; bu.uAmb.value = 0.12 + 0.2 * sm(60, 0, dl); bu.uAmp.value = s.brineAmp ?? 1;
    (s.ripples || []).forEach((q, i) => { if (i < 4) bu.uRip.value[i].set(q[0], q[1], q[2], q[3] ?? 1); });
    // nivel de la superficie de salmuera (llenado)
    const lvl = s.fill1 ?? 1; bu.uLevel.value = lerp(BOWL_FLOOR + 0.12, BRINE_Y, lvl);
    // partículas de salmuera descendiendo por la orilla
    const sp2 = sg.attributes.position; const sOn = s.streams ?? 0; streams.material.opacity = sOn * 0.8; streams.visible = sOn > 0.01;
    if (streams.visible) for (let i = 0; i < NS; i++) { const ang = sa[i * 2], ph = (sa[i * 2 + 1] + t * (0.12 + 0.05 * (i % 5))) % 1; const rr = lerp(R + 4.8, R - 2.2, ph); const x = Math.cos(ang) * rr, z = Math.sin(ang) * rr; sp2.setXYZ(i, x, Math.max(height(x, z), bu.uLevel.value) + 0.12, z); } sp2.needsUpdate = true;
    // nieve marina
    snow.visible = under; snow.material.uniforms.uCam.value.copy(c.p); snow.material.uniforms.uT.value = t; snow.material.uniforms.uI.value = (s.snow ?? 1) * (0.35 + 0.65 * sm(0, 30, dl)) * (dl < 8 ? 0.4 : 1); snow.material.uniforms.uSz.value = s.snowSize ?? 1;
    // cangrejo vivo
    crab.visible = !!s.crab; if (s.crab) { const q = s.crab, g = W.groundAt(q.x, q.z); crab.pose({x: q.x, z: q.z, y: g.y, yaw: q.yaw, phase: q.phase, moving: q.moving, t, clawOpen: q.claw ?? 0.2, tilt: [g.tiltX * 0.6, g.tiltZ * 0.6], drop: q.drop ?? 0}); }
    dead.forEach((D, i) => { D.c.visible = !!s.dead && D.k >= 0; if (!D.c.visible) return; const a = D.a, rr = D.sr + 0.35 + D.k * 0.9, x = Math.cos(a) * rr, z = Math.sin(a) * rr; const g = W.groundAt(x, z); D.c.pose({x, z, y: g.y + 0.0, yaw: a * 2.3 + i, phase: 0, moving: false, t: 0, curl: true, clawOpen: 0.05, tilt: [g.tiltX * 0.5 + (i % 3 === 0 ? 0.35 : 0), g.tiltZ * 0.5 + (i % 2 ? 0.25 : -0.2)], drop: -0.10}); D.c.userData.pos = V(x, g.y, z); });
    W.dead = dead;
    if (s.cut != null) { cutPlane.constant = -s.cut; cutFace.visible = true; updateCut(cutFace, s.cut); const cu = cutFace.userData.u; cu.uT.value = t; cu.uFogC.value.copy(fc); cu.uFogD.value = fd; cu.uFlow.value = s.cutFlow ?? 0; cu.uLevel.value = 1; bu.uCut.value = s.cut; } else { cutPlane.constant = 1e5; cutFace.visible = false; bu.uCut.value = -1e5; }
    if (s.dof) { if (!W.comp) { const sz = renderer.getSize(new THREE.Vector2()); W.comp = new EffectComposer(renderer); W.comp.setPixelRatio(1); W.comp.setSize(sz.x, sz.y); W.rp = new RenderPass(scene, cam); W.bk = new BokehPass(scene, cam, {focus: 6, aperture: 0.0004, maxblur: 0.012}); W.comp.addPass(W.rp); W.comp.addPass(W.bk); W.comp.addPass(new OutputPass()); }
      W.rp.camera = cam; W.bk.camera = cam; W.bk.uniforms.focus.value = cam.position.distanceTo(s.dof.focus); W.bk.uniforms.aperture.value = s.dof.aperture ?? 0.0004; W.bk.uniforms.maxblur.value = s.dof.maxblur ?? 0.012; W.comp.render(); }
    else renderer.render(scene, cam);
  };
  W.rov = rov; W.brine = brine; W.deadPos = () => dead.map((D) => D.c.userData.pos);
  return W;
}
