import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT_H, FONT_B, FPS, prog, ease, easeOut, Tag, Chip, clamp01, lerp, rnd} from './common';

// Beats 1+2 · 0–11.5 s · ciudad -> apagón -> Sol (plate: city, numpy; metraje SDO)
const fmt = (n: number) => Math.round(n).toLocaleString('en-US');

export const Scene1: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  // cifra de impacto desde el primer fotograma: golpe de escala, apagado dígito a dígito con el corte (3.45–4.9 s)
  const punch = 1 + 0.12 * (1 - easeOut(f / 10));
  const digits = '6,000,000'.split('');
  const idx = digits.map((d, i) => i).filter(i => digits[i] !== ',');
  const numOp = 1 - ease(prog(f, 5.1, 5.7));
  const distIn = ease(prog(f, 6.15, 6.7)); const distOut = 1 - ease(prog(f, 10.15, 10.6));
  const dist = 150_000_000 * easeOut(prog(f, 6.3, 9.3));
  const sunLab = ease(prog(f, 10.9, 11.3));
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <OffthreadVideo src={staticFile('plate_city.mp4')} muted style={{width: 1080, height: 1920}}/>
      {/* 6,000,000 */}
      <div style={{position: 'absolute', left: 0, width: 1080, top: 250, textAlign: 'center', opacity: numOp, transform: `scale(${punch})`, transformOrigin: '50% 50%'}}>
        <div style={{fontFamily: FONT_H, fontWeight: 700, fontSize: 160, letterSpacing: -4, lineHeight: 1, whiteSpace: 'nowrap'}}>
          {digits.map((d, i) => {
            const k = idx.indexOf(i);
            const off = k < 0 ? 0 : clamp01((t - (3.45 + (k / idx.length) * 1.1)) / 0.12);   // cada dígito "se apaga"
            const fl = k < 0 ? 0 : (t > 3.2 + (k / idx.length) * 1.1 && t < 3.45 + (k / idx.length) * 1.1 ? (rnd(f * 7 + i) > 0.5 ? 0.4 : 0) : 0);
            const lit = 1 - Math.max(off, fl);
            return <span key={i} style={{color: lit > 0.5 ? '#FFE6B8' : '#3a4560', opacity: 0.25 + 0.75 * lit, textShadow: lit > 0.5 ? '0 0 40px rgba(255,170,70,.9), 0 4px 30px rgba(0,0,0,.8)' : 'none'}}>{d}</span>;
          })}
        </div>
        <div style={{fontFamily: FONT_B, fontSize: 40, color: C.bone, marginTop: 14, letterSpacing: 2, textShadow: '0 2px 20px rgba(0,0,0,.9)'}}>PERSONAS SIN ELECTRICIDAD</div>
      </div>
      <Chip text="Quebec · marzo de 1989" x={540} y={150} o={ease(prog(f, 0.5, 0.9)) * numOp} color={C.amber} align="center"/>
      <Chip text="Imagen ilustrativa" x={60} y={1470} o={ease(prog(f, 0.2, 0.6)) * (1 - ease(prog(f, 5.4, 5.9))) * 0.8} color={C.dim}/>
      {/* 150,000,000 km */}
      <div style={{position: 'absolute', left: 0, width: 1080, top: 760, textAlign: 'center', opacity: distIn * distOut}}>
        <div style={{fontFamily: FONT_H, fontWeight: 700, fontSize: 112, letterSpacing: -2, color: C.bone, textShadow: '0 0 40px rgba(255,138,43,.55), 0 4px 30px rgba(0,0,0,.8)', fontVariantNumeric: 'tabular-nums'}}>{fmt(dist)}<span style={{fontSize: 54, marginLeft: 14, color: C.amber}}>km</span></div>
        <div style={{fontFamily: FONT_B, fontSize: 34, color: C.dim, marginTop: 8, letterSpacing: 2}}>DISTANCIA MEDIA TIERRA–SOL</div>
        <svg width={1080} height={300} style={{marginTop: 30}}>
          <line x1={90} x2={990} y1={50} y2={50} stroke="rgba(255,255,255,.14)" strokeWidth={2}/>
          <line x1={90} x2={90 + 900 * easeOut(prog(f, 6.3, 9.3))} y1={50} y2={50} stroke={C.orange} strokeWidth={4}/>
          <circle cx={90} cy={50} r={11} fill={C.blue}/>
          <circle cx={990} cy={50} r={22 + 3 * Math.sin(f / 5)} fill={C.amber} opacity={0.35 + 0.65 * ease(prog(f, 8.2, 9.3))}/>
          <circle cx={990} cy={50} r={14} fill={C.amber}/>
          <text x={90} y={98} fill={C.dim} fontFamily={FONT_B} fontSize={26} textAnchor="middle">Tierra</text>
          <text x={990} y={98} fill={C.dim} fontFamily={FONT_B} fontSize={26} textAnchor="middle">Sol</text>
        </svg>
      </div>
      <Tag text="EL SOL" x={540} y={1260} o={ease(prog(f, 10.86, 11.1))} size={96} color={C.bone}/>
      <Chip text="Erupción solar real · SDO/NASA · 2011" x={540} y={1400} o={sunLab} color={C.amber} align="center"/>
    </AbsoluteFill>
  );
};
