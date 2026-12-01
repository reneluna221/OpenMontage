// Archivo Nexo · «El día que una estrella muerta golpeó la Tierra» · renderAt(t) determinista
import {THREE, cl, lerp, sm, rng} from "./lib.js";
import {RES, cityScene, earthScene, magScene, birthScene, scaleScene, galaxyScene, ionoScene, worldScene, pullbackScene} from "./scenes.js";
import {drawOverlay, W, H} from "./overlay.js";
const TL = await (await fetch("/scenes/magnetar_2004/timeline.json")).json();
await Promise.all([document.fonts.load("700 40px Manrope"), document.fonts.load("400 24px Inter")]);
const out = document.getElementById("out"), ctx = out.getContext("2d");
const gl = new THREE.WebGLRenderer({antialias: true, preserveDrawingBuffer: true, powerPreference: "high-performance"});
gl.setPixelRatio(1); gl.setSize(RES.w, RES.h); gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.15; gl.setClearColor(0x000000, 1);
const S = {city: cityScene(), earth: earthScene(), mag: magScene(), birth: birthScene(), scale: scaleScene(), galaxy: galaxyScene(), iono: ionoScene(), world: worldScene(), pull: pullbackScene()};
const segs = [["city", 0, 10.6, 0], ["earth", 9.7, 20.9, 0.9], ["mag", 20.3, 31.0, 0.6], ["birth", 30.98, 35.5, 0], ["scale", 35.0, 40.75, 0.6], ["mag", 40.7, 63.7, 0],
  ["galaxy", 68.2, 80.0, 0.6], ["iono", 79.4, 91.7, 0.9], ["world", 91.5, 105.4, 0.9], ["pull", 105.0, 113.6, 0.7], ["galaxy", 112.2, 118.9, 0.9], ["pull", 118.3, 128.4, 0.8]];
const sm2 = document.createElement("canvas"); sm2.width = 135; sm2.height = 240; const sc = sm2.getContext("2d");
const sm3 = document.createElement("canvas"); sm3.width = 34; sm3.height = 60; const sc3 = sm3.getContext("2d");
const grain = document.createElement("canvas"); grain.width = grain.height = 256; { const g = grain.getContext("2d"), id = g.createImageData(256, 256), r = rng(3); for (let i = 0; i < 65536; i++) { const v = 90 + r() * 80; id.data.set([v, v, v, 255], i * 4); } g.putImageData(id, 0, 0); }
const vign = (() => { const c = document.createElement("canvas"); c.width = 270; c.height = 480; const g = c.getContext("2d"); const r = g.createRadialGradient(135, 240, 90, 135, 240, 330); r.addColorStop(0, "rgba(0,0,0,0)"); r.addColorStop(1, "rgba(0,0,6,.62)"); g.fillStyle = r; g.fillRect(0, 0, 270, 480); return c; })();
const NASA = [[44.85, 48.4], [74.4, 79.5]]; // ventanas reservadas para clips de NASA (se componen con FFmpeg)
function nasaFrame(t) {
  for (const [a, b] of NASA) { const al = Math.min(sm(a, a + 0.35, t), 1 - sm(b - 0.35, b, t)); if (al <= 0) continue; ctx.save(); ctx.globalAlpha = al; ctx.fillStyle = "#02030a"; ctx.beginPath(); ctx.roundRect(84, 164, 912, 518, 14); ctx.fill(); ctx.strokeStyle = "rgba(150,170,255,.45)"; ctx.lineWidth = 2; ctx.stroke();
    ctx.font = "400 22px Inter"; ctx.fillStyle = "rgba(214,222,250,.82)"; ctx.textAlign = "left"; ctx.fillText("Animación NASA Goddard · otro magnetar (2020) · explica el mecanismo general, no es el evento de 2004", 90, 716); ctx.restore(); }
}
window.renderAt = (t) => {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = "source-over"; ctx.fillStyle = "#000"; ctx.fillRect(0, 0, W, H);
  for (const [id, a, b, fi] of segs) {
    if (t < a || t > b) continue; const al = fi > 0 ? sm(a, a + fi, t) : 1; if (al <= 0.001) continue; const sc0 = S[id];
    sc0.update(t); sc0.cam.clearViewOffset();
    if (id === "mag" && t >= 44.85 && t < 48.4) { const vs = 0.2 * Math.min(sm(44.85, 45.2, t), 1 - sm(48.1, 48.4, t)); sc0.cam.setViewOffset(RES.w, RES.h, 0, -Math.round(vs * RES.h), RES.w, RES.h); }
    gl.render(sc0.scene, sc0.cam); ctx.globalAlpha = al; ctx.drawImage(gl.domElement, 0, 0, W, H); ctx.globalAlpha = 1;
  }
  // resplandor (bloom barato en dos escalas)
  sc.clearRect(0, 0, 135, 240); sc.filter = "brightness(.78) contrast(2.1) blur(1.5px)"; sc.drawImage(out, 0, 0, 135, 240); sc.filter = "none";
  sc3.clearRect(0, 0, 34, 60); sc3.filter = "brightness(.8) contrast(2) blur(1px)"; sc3.drawImage(out, 0, 0, 34, 60); sc3.filter = "none";
  ctx.globalCompositeOperation = "lighter"; ctx.imageSmoothingQuality = "high"; ctx.globalAlpha = 0.4; ctx.drawImage(sm2, 0, 0, W, H); ctx.globalAlpha = 0.3; ctx.drawImage(sm3, 0, 0, W, H); ctx.globalAlpha = 1; ctx.globalCompositeOperation = "source-over";
  ctx.drawImage(vign, 0, 0, W, H);
  ctx.globalCompositeOperation = "overlay"; ctx.globalAlpha = 0.06; const gx = Math.floor((t * 977) % 256), gy = Math.floor((t * 541) % 256); ctx.drawImage(grain, gx - 256, gy - 256, 768, 768, 0, 0, W, H); ctx.drawImage(grain, 0, 0, 256, 256, 0, 0, W, H); ctx.globalAlpha = 1; ctx.globalCompositeOperation = "source-over";
  if (!window.__noOverlay) { nasaFrame(t); drawOverlay(ctx, t, S); }
  const fo = sm(127.95, 128.3, t); if (fo > 0) { ctx.fillStyle = `rgba(0,0,0,${fo})`; ctx.fillRect(0, 0, W, H); }
};
window.S = S; window.ready = true;
