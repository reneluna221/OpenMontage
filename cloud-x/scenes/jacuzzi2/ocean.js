import {THREE, V, softDot, cl, rng} from "./common.js";
export function buildSky() {
  const c = document.createElement("canvas"); c.width = 4; c.height = 256; const x = c.getContext("2d"); const g = x.createLinearGradient(0, 0, 0, 256); g.addColorStop(0, "#2d5f95"); g.addColorStop(0.55, "#8fb3c9"); g.addColorStop(0.78, "#e8c6a4"); g.addColorStop(0.86, "#f7e2c4"); g.addColorStop(1, "#f7e2c4"); x.fillStyle = g; x.fillRect(0, 0, 4, 256);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
export function buildSurface() {
  const g = new THREE.PlaneGeometry(1600, 1600, 320, 320); g.rotateX(-Math.PI / 2);
  const u = {uT: {value: 0}, uSun: {value: V(-0.55, 0.42, -0.72).normalize()}, uFogC: {value: new THREE.Color(0x0b6b7c)}, uFogD: {value: 0.02}, uUnder: {value: new THREE.Color(0x1aa0b0)}, uBright: {value: 1}, uSplash: {value: new THREE.Vector4(0, 0, -99, 1)}};
  const wv = `float wv(vec2 p, float t){ float h = sin(p.x*0.11+t*0.8)*0.55 + sin(p.y*0.13-t*0.7+2.)*0.5 + sin((p.x*0.7+p.y)*0.21+t*1.1)*0.35 + sin((p.x-p.y*0.8)*0.43-t*1.4)*0.18 + sin((p.x+p.y)*0.9+t*1.9)*0.07; return h; }`;
  const m = new THREE.ShaderMaterial({uniforms: u, side: THREE.DoubleSide,
    vertexShader: `${wv} uniform float uT; varying vec3 vW; void main(){ vec4 w = modelMatrix*vec4(position,1.); w.y += wv(w.xz,uT)*0.55; vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
    fragmentShader: `${wv} uniform float uT; uniform vec3 uSun; uniform vec3 uFogC; uniform float uFogD; uniform vec3 uUnder; uniform float uBright; uniform vec4 uSplash; varying vec3 vW;
      void main(){ vec2 e=vec2(0.15,0.); float h0=wv(vW.xz,uT); float hx=wv(vW.xz+e.xy,uT); float hz=wv(vW.xz+e.yx,uT); vec3 n = normalize(vec3(-(hx-h0)/e.x*0.55, 1., -(hz-h0)/e.x*0.55));
        vec2 sd = vW.xz-uSplash.xy; float sr=length(sd); float sa=uT-uSplash.z; if(sa>0.&&sa<4.){ float ring=sin((sr-sa*2.2)*5.)*exp(-pow((sr-sa*2.2)*0.9,2.))*exp(-sa*0.9)*uSplash.w; n.xz += normalize(sd+1e-4)*ring*0.5; n=normalize(n);} 
        vec3 V = normalize(cameraPosition-vW); bool top = cameraPosition.y>vW.y; vec3 col;
        if(top){ float f = pow(1.-max(dot(n,V),0.),4.)*0.9+0.04; vec3 R=reflect(-V,n); vec3 sky = mix(vec3(0.95,0.82,0.66), vec3(0.30,0.52,0.72), clamp(R.y*2.2,0.,1.)); vec3 deep = vec3(0.02,0.20,0.30)+vec3(0.0,0.10,0.09)*(h0*.5+.5); col = mix(deep, sky, f);
          float sp = pow(max(dot(R,uSun),0.), 380.)*14. + pow(max(dot(R,uSun),0.), 26.)*0.55; col += vec3(1.,.88,.7)*sp; float foam = smoothstep(0.62,0.95,h0*.5+.5)*0.10; col += foam; }
        else { vec3 Vn=normalize(vW-cameraPosition); float up = clamp(Vn.y,0.,1.); float win = smoothstep(0.35,0.85,up); float caus = pow(0.5+0.5*sin(vW.x*0.9+h0*5.+uT*1.4)*sin(vW.z*0.8-h0*4.-uT*1.1),3.); col = mix(uFogC*1.2, uUnder*(0.9+1.2*caus), win)*uBright; col += vec3(0.5,0.9,0.9)*caus*win*0.35*uBright; }
        float dist = length(cameraPosition-vW); float fg = 1.-exp(-uFogD*dist*(top?0.12:1.)); vec3 fc = top? vec3(0.86,0.80,0.70): uFogC; col = mix(col, fc, clamp(fg,0.,1.)*(top?1.:0.9)); gl_FragColor = vec4(col,1.); }`});
  const mesh = new THREE.Mesh(g, m); mesh.frustumCulled = false; mesh.userData.u = u; return mesh;
}
// Haces de luz solar bajo la superficie
export function buildRays() {
  const grp = new THREE.Group(); const r = rng(8); const mat = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, uniforms: {uI: {value: 1}, uT: {value: 0}, uC: {value: new THREE.Color(0.35, 0.8, 0.9)}},
    vertexShader: `varying vec2 vUv; void main(){ vUv=uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: `uniform float uI; uniform float uT; uniform vec3 uC; varying vec2 vUv; void main(){ float x = abs(vUv.x-.5)*2.; float edge = smoothstep(1.,0.,x); edge*=edge; float fall = smoothstep(0.,0.1,vUv.y)*pow(vUv.y,1.4); float sh = .7+.3*sin(uT*0.6+vUv.y*6.+vUv.x*3.); gl_FragColor = vec4(uC*edge*fall*sh*uI*0.5,1.); }`});
  for (let i = 0; i < 26; i++) { const w = 3 + r() * 9; const m = new THREE.Mesh(new THREE.PlaneGeometry(w, 150), mat); m.position.set((r() - 0.5) * 200, -75, (r() - 0.5) * 200); m.rotation.set(0, r() * 3.14, 0); m.rotation.order = "YXZ"; m.rotation.z = 0.0; m.rotateOnWorldAxis(V(0, 0, 1), 0.28); m.renderOrder = 3; grp.add(m); }
  grp.userData.mat = mat; return grp;
}
// Nieve marina: puntos envueltos alrededor de la cámara (determinista)
export function buildSnow(N = 1400) {
  const g = new THREE.BufferGeometry(); const r = rng(5); const a = new Float32Array(N * 3), s = new Float32Array(N); for (let i = 0; i < N; i++) { a[i * 3] = r(); a[i * 3 + 1] = r(); a[i * 3 + 2] = r(); s[i] = 0.4 + r() * 1.2; }
  g.setAttribute("position", new THREE.BufferAttribute(a, 3)); g.setAttribute("aSize", new THREE.BufferAttribute(s, 1));
  const m = new THREE.ShaderMaterial({transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: {uCam: {value: V()}, uT: {value: 0}, uBox: {value: V(50, 34, 50)}, uDrift: {value: V(0.05, -0.28, 0.03)}, uI: {value: 1}, uC: {value: new THREE.Color(0.75, 0.9, 0.95)}, uSz: {value: 1}, uTex: {value: softDot}},
    vertexShader: `attribute float aSize; uniform vec3 uCam; uniform float uT; uniform vec3 uBox; uniform vec3 uDrift; uniform float uSz; varying float vA; void main(){ vec3 p = position*uBox; p += uDrift*uT + vec3(sin(uT*.3+position.y*20.),cos(uT*.27+position.x*17.),sin(uT*.21+position.z*13.))*0.5; vec3 rel = mod(p-uCam, uBox)-uBox*0.5; vec3 wp = uCam+rel; vec4 mv = viewMatrix*vec4(wp,1.); float d=-mv.z; vA = smoothstep(uBox.x*0.5,uBox.x*0.2,length(rel)) * smoothstep(0.3,1.5,d); gl_PointSize = clamp(aSize*uSz*620./max(d,.3),1.,18.); gl_Position = projectionMatrix*mv; }`,
    fragmentShader: `uniform sampler2D uTex; uniform float uI; uniform vec3 uC; varying float vA; void main(){ float a = texture2D(uTex, gl_PointCoord).a; gl_FragColor = vec4(uC*a*vA*uI,1.); }`});
  const pts = new THREE.Points(g, m); pts.frustumCulled = false; pts.renderOrder = 6; return pts;
}
