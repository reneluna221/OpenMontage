import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT_H, FONT_B, FPS, prog, ease, easeOut, easeInOut, Tag, Chip, clamp01, lerp, rnd, Grain, Vignette} from './common';

// Beat 3 · Carrington 1859 · recreación sobre imagen aportada (rotada), chispas y fuego animados
const IW = 1376, IH = 768;
const SPOTS = [[435, 372], [1055, 380], [300, 432]] as const;     // contactos con chispas (coordenadas de la imagen)
const LAMPS = [[137, 150], [1277, 150], [745, 100]] as const;

type Shot = {t: number; S: number; fx: number; fy: number; cy: number};
const SHOTS: Shot[] = [
  {t: 0.0, S: 0.9, fx: 688, fy: 384, cy: 960},
  {t: 1.8, S: 1.0, fx: 688, fy: 384, cy: 960},
  {t: 2.6, S: 1.55, fx: 420, fy: 420, cy: 960},
  {t: 5.0, S: 1.9, fx: 430, fy: 395, cy: 960},
  {t: 5.5, S: 1.9, fx: 760, fy: 420, cy: 960},
  {t: 6.1, S: 1.9, fx: 1085, fy: 440, cy: 960},
  {t: 8.8, S: 1.95, fx: 1090, fy: 450, cy: 960},
];
function cam(t: number) {
  let i = 0; while (i < SHOTS.length - 2 && t > SHOTS[i + 1].t) i++;
  const a = SHOTS[i], b = SHOTS[i + 1]; const x = easeInOut(clamp01((t - a.t) / (b.t - a.t)));
  return {S: lerp(a.S, b.S, x), fx: lerp(a.fx, b.fx, x), fy: lerp(a.fy, b.fy, x), cy: lerp(a.cy, b.cy, x)};
}

const Sparks: React.FC<{t: number; k: number}> = ({t, k}) => {
  const out: React.ReactNode[] = [];
  SPOTS.forEach(([sx, sy], si) => {
    const rate = 9 + 16 * k;
    for (let i = 0; i < 26; i++) {
      const per = 0.16 + 0.1 * rnd(`p${si}${i}`);
      const ph = ((t * rate / 9 + rnd(`o${si}${i}`) * 3) % per) / per; // 0..1
      const alive = rnd(`a${si}${i}${Math.floor((t * rate / 9 + rnd(`o${si}${i}`) * 3) / per)}`) < 0.45 + 0.5 * k;
      if (!alive) continue;
      const ang = -Math.PI / 2 + (rnd(`g${si}${i}`) - 0.5) * 2.6, v = (30 + 90 * rnd(`v${si}${i}`)) * (0.6 + k);
      const x = sx + Math.cos(ang) * v * ph * 0.6, y = sy + Math.sin(ang) * v * ph * 0.6 + 60 * ph * ph;
      const x2 = x - Math.cos(ang) * 7, y2 = y - Math.sin(ang) * 7 - 3 * ph;
      out.push(<line key={`${si}-${i}`} x1={x} y1={y} x2={x2} y2={y2} stroke={ph < 0.3 ? '#fff' : '#ffd37a'} strokeWidth={1.6} opacity={(1 - ph) * 0.95} strokeLinecap="round"/>);
    }
    const fl = 0.4 + 0.6 * rnd(`f${si}${Math.floor(t * 24)}`);
    out.push(<circle key={`g${si}`} cx={sx} cy={sy} r={(14 + 26 * k) * (0.6 + fl)} fill="url(#spark)" opacity={0.5 + 0.5 * k}/>);
  });
  return <>{out}</>;
};

const Fire: React.FC<{t: number; k: number}> = ({t, k}) => {
  if (k <= 0) return null;
  const out: React.ReactNode[] = []; const bx = 1180, by = 575;
  for (let i = 0; i < 46; i++) {
    const life = 0.9 + 0.8 * rnd(`fl${i}`); const ph = ((t + rnd(`fo${i}`) * 3) % life) / life;
    const x = bx + (rnd(`fx${i}`) - 0.5) * 70 * k + Math.sin((t + i) * 3) * 6 * ph, y = by - ph * (240 * k) * (0.5 + rnd(`fy${i}`));
    const r = (22 + 26 * rnd(`fr${i}`)) * (1 - ph) * k;
    out.push(<circle key={i} cx={x} cy={y} r={Math.max(r, 0)} fill={ph < 0.3 ? '#fff2b0' : ph < 0.6 ? '#ffb02e' : '#ff4a1a'} opacity={(1 - ph) * 0.8}/>);
  }
  out.push(<circle key="halo" cx={bx} cy={by - 40 * k} r={260 * k} fill="url(#fireglow)" opacity={0.95}/>);
  return <>{out}</>;
};

export const Scene2: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS; const c = cam(t);
  const k = ease(prog(f, 2.4, 6.0));               // intensidad de chispas
  const fire = ease(prog(f, 6.3, 8.2));
  const flick = 0.82 + 0.18 * rnd(`fk${Math.floor(t * 18)}`) * (0.4 + k);
  const flash = 1 - ease(prog(f, 0, 0.4));
  const imgStyle: React.CSSProperties = {position: 'absolute', width: IW, height: IH, left: 540 - c.fx * c.S, top: c.cy - c.fy * c.S, transform: `scale(${c.S})`, transformOrigin: '0 0', filter: `brightness(${flick * (1 + 0.35 * k)}) contrast(1.08) saturate(1.05)`};
  const clipTop = c.cy - c.fy * c.S, clipH = IH * c.S;
  return (
    <AbsoluteFill style={{background: '#060403'}}>
      <Img src={staticFile('telegrafo.jpg')} style={{position: 'absolute', left: -1000, top: -80, height: 2080, filter: 'blur(34px) brightness(.5) saturate(1.2)'}}/>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden',
        WebkitMaskImage: `linear-gradient(to bottom, transparent ${Math.max(0, clipTop) - 30}px, #000 ${Math.max(0, clipTop) + 70}px, #000 ${Math.min(1920, clipTop + clipH) - 70}px, transparent ${Math.min(1920, clipTop + clipH) + 30}px)`}}>
        <Img src={staticFile('telegrafo.jpg')} style={imgStyle}/>
        <svg width={IW} height={IH} viewBox={`0 0 ${IW} ${IH}`} style={{position: 'absolute', left: 540 - c.fx * c.S, top: c.cy - c.fy * c.S, transform: `scale(${c.S})`, transformOrigin: '0 0', mixBlendMode: 'screen'}}>
          <defs>
            <radialGradient id="spark"><stop offset="0" stopColor="#fff" stopOpacity="1"/><stop offset="0.25" stopColor="#bfe0ff" stopOpacity=".85"/><stop offset="1" stopColor="#5aa8ff" stopOpacity="0"/></radialGradient>
            <radialGradient id="fireglow"><stop offset="0" stopColor="#ff8a2b" stopOpacity=".7"/><stop offset="1" stopColor="#ff3d00" stopOpacity="0"/></radialGradient>
            <radialGradient id="lamp"><stop offset="0" stopColor="#ffd9a0" stopOpacity=".55"/><stop offset="1" stopColor="#ffb060" stopOpacity="0"/></radialGradient>
          </defs>
          {LAMPS.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={190 * (0.9 + 0.1 * rnd(`lm${i}${Math.floor(t * 14)}`) * k * 4)} fill="url(#lamp)" opacity={0.5 + 0.4 * flick}/>) }
          <Sparks t={t} k={k}/>
          <Fire t={t} k={fire}/>
        </svg>
      </div>
      <Vignette a={0.7}/>
      <Grain amt={0.05}/>
      {/* rótulos */}
      <Chip text="Recreación · estación telegráfica" x={540} y={170} o={ease(prog(f, 0.3, 0.7)) * (1 - ease(prog(f, 7.9, 8.4)))} color={C.amber} align="center"/>
      <Tag text="1859" x={540} y={250} o={ease(prog(f, 2.2, 2.7)) * (1 - ease(prog(f, 5.4, 5.8)))} size={190} color={C.bone}/>
      <Tag text="Evento Carrington" x={540} y={470} o={ease(prog(f, 2.5, 3.0)) * (1 - ease(prog(f, 5.4, 5.8)))} size={44} color={C.amber}/>
      <Tag text="CHISPAS" x={540} y={1330} o={ease(prog(f, 5.55, 5.9)) * (1 - ease(prog(f, 6.35, 6.6)))} size={96} color={C.bone}/>
      <Tag text="INCENDIOS" x={540} y={1330} o={ease(prog(f, 6.5, 6.9))} size={96} color={C.orange}/>
      <Tag text="Líneas telegráficas en llamas · fuente: NASA" x={540} y={1450} o={ease(prog(f, 6.9, 7.4)) * 0.9} size={30} color={C.dim}/>
      <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 30%, #fff 0%, #ffb23d 35%, #ff5a00 100%)', opacity: flash * 0.95}}/>
    </AbsoluteFill>
  );
};
