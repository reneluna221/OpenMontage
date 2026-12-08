import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT_H, FONT_B, FPS, prog, ease, easeOut, Tag, Chip, clamp01, lerp, rnd, Grain, Vignette} from './common';

// Beat 7 · vigilancia solar · Sol real (STEREO-A 304 Å) y Tierra (textura NASA SVS 3615), mirada final
const Reticle: React.FC<{t: number; o: number}> = ({t, o}) => {
  const cx = 540, cy = 600, r = 560;
  return (
    <g opacity={o}>
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={C.amber} strokeWidth={2} opacity={0.55}/>
      <circle cx={cx} cy={cy} r={r + 40} fill="none" stroke={C.amber} strokeWidth={1.5} strokeDasharray="4 14" opacity={0.5} transform={`rotate(${t * 6} ${cx} ${cy})`}/>
      {Array.from({length: 72}).map((_, i) => { const a = (i / 72) * Math.PI * 2 + (t * 6 * Math.PI) / 180 * 0.0; const l = i % 6 === 0 ? 26 : 12; return <line key={i} x1={cx + Math.cos(a) * (r + 6)} y1={cy + Math.sin(a) * (r + 6)} x2={cx + Math.cos(a) * (r + 6 + l)} y2={cy + Math.sin(a) * (r + 6 + l)} stroke={C.amber} strokeWidth={i % 6 === 0 ? 3 : 1.5} opacity={0.7}/>; })}
      <g transform={`rotate(${t * 22} ${cx} ${cy})`}><path d={`M${cx} ${cy} L${cx + r + 30} ${cy}`} stroke={C.orange} strokeWidth={2} opacity={0.5}/><circle cx={cx + r + 30} cy={cy} r={8} fill={C.orange}/></g>
      {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sy], i) => <path key={i} d={`M${cx + sx * (r - 40)} ${cy + sy * (r - 140)} l${-sx * 0} ${-sy * 0}`} stroke={C.amber}/>)}
    </g>
  );
};

export const Scene6: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const k1 = ease(prog(f, 0.2, 0.8)) * (1 - ease(prog(f, 3.2, 3.6)));
  const k2 = ease(prog(f, 3.5, 4.2)); const k3 = ease(prog(f, 5.8, 6.4));
  const retO = ease(prog(f, 0.1, 0.9)) * (1 - ease(prog(f, 3.4, 4.2)) * 0.8);
  const fadeEnd = 1 - ease(prog(f, 9.35, 9.7));
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <OffthreadVideo src={staticFile('plate_earth.mp4')} muted style={{width: 1080, height: 1920}}/>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}><Reticle t={t} o={retO}/></svg>
      <Chip text="SDO · STEREO · vigilancia continua" x={540} y={1160} o={k1} color={C.amber} align="center"/>
      <Tag text="Los científicos" x={540} y={1250} o={ease(prog(f, 0.5, 1.0)) * (1 - ease(prog(f, 3.2, 3.6)))} size={78} color={C.bone}/>
      <Tag text="vigilan el Sol" x={540} y={1340} o={ease(prog(f, 1.1, 1.6)) * (1 - ease(prog(f, 3.2, 3.6)))} size={78} color={C.orange}/>
      <Tag text="Lo que hace posible" x={540} y={1170} o={ease(prog(f, 3.55, 4.1)) * (1 - ease(prog(f, 6.5, 6.9)))} size={70} color={C.bone}/>
      <Tag text="nuestra existencia" x={540} y={1255} o={ease(prog(f, 4.9, 5.4)) * (1 - ease(prog(f, 6.5, 6.9)))} size={70} color={C.bone}/>
      <Tag text="podría poner en jaque" x={540} y={1160} o={ease(prog(f, 6.95, 7.5))} size={72} color={C.bone}/>
      <Tag text="a nuestra civilización" x={540} y={1250} o={ease(prog(f, 8.0, 8.5))} size={72} color={C.orange}/>
      <Tag text="ARCHIVO NEXO" x={540} y={1460} o={ease(prog(f, 8.4, 9.0))} size={30} color={C.dim}/>
      <Vignette a={0.4}/><Grain amt={0.035}/>
      <AbsoluteFill style={{background: '#000', opacity: 1 - fadeEnd}}/>
    </AbsoluteFill>
  );
};

export const Cover: React.FC = () => (
  <AbsoluteFill style={{background: C.ink}}>
    <img src={staticFile('cover_plate.png')} style={{width: 1080, height: 1920}}/>
    <AbsoluteFill style={{background: 'linear-gradient(to bottom, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 22%, rgba(0,0,0,0) 62%, rgba(0,0,0,.7) 100%)'}}/>
    <div style={{position: 'absolute', left: 0, width: 1080, top: 1290, textAlign: 'center', fontFamily: FONT_H, fontWeight: 700}}>
      <div style={{fontSize: 168, lineHeight: 0.95, color: C.bone, letterSpacing: -3, textShadow: '0 0 60px rgba(255,120,30,.55), 0 6px 40px rgba(0,0,0,.9)'}}>EL GRAN</div>
      <div style={{fontSize: 196, lineHeight: 0.95, color: C.orange, letterSpacing: -4, textShadow: '0 0 70px rgba(255,120,30,.8), 0 6px 40px rgba(0,0,0,.9)'}}>APAGÓN.</div>
    </div>
    <div style={{position: 'absolute', left: 60, top: 190, fontFamily: FONT_H, fontWeight: 700, fontSize: 34, letterSpacing: 8, color: C.bone, opacity: 0.95, textShadow: '0 2px 20px #000'}}>ARCHIVO <span style={{color: C.orange}}>NEXO</span></div>
    <div style={{position: 'absolute', left: 60, top: 240, width: 120, height: 4, background: C.orange}}/>
  </AbsoluteFill>
);
