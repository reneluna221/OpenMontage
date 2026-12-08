import React from 'react';
import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {C, FONT_H, FONT_B, FPS, prog, ease, easeOut, Tag, clamp01, lerp, rnd, Grain, Vignette} from './common';

// Beat 4 · vulnerabilidad moderna · iconografía propia (satélite, torre de alta tensión, transformador, ciudad)
const pop = (f: number, a: number) => { const x = clamp01((f / FPS - a) / 0.45); return x <= 0 ? 0 : 1 + 0.25 * Math.sin(Math.PI * Math.min(1, x * 1.4)) * (1 - x) * 1.2 + (x < 1 ? 0 : 0); };
const lit = (f: number, a: number) => ease(prog(f, a, a + 0.35));

const Satellite: React.FC<{t: number}> = ({t}) => (
  <g>
    <g transform="rotate(-18)">
      {[-1, 1].map(s => (
        <g key={s} transform={`translate(${s * 105},0)`}>
          <rect x={-70} y={-34} width={140} height={68} fill="#0d2a52" stroke={C.blue} strokeWidth={3}/>
          {[-35, 0, 35].map(x => <line key={x} x1={x} x2={x} y1={-34} y2={34} stroke={C.blue} strokeWidth={1.5} opacity={0.7}/>)}
          <line x1={-70} x2={70} y1={0} y2={0} stroke={C.blue} strokeWidth={1.5} opacity={0.7}/>
        </g>
      ))}
      <rect x={-34} y={-30} width={68} height={60} rx={6} fill="#c9d3e6" stroke="#fff" strokeWidth={3}/>
      <rect x={-34} y={-30} width={68} height={16} fill="#f0b64a"/>
      <circle cx={0} cy={44} r={14} fill="none" stroke={C.amber} strokeWidth={3}/>
      <line x1={0} y1={30} x2={0} y2={44} stroke={C.amber} strokeWidth={3}/>
    </g>
    {[0, 1, 2].map(i => { const p = ((t * 0.9 + i / 3) % 1); return <circle key={i} cx={0} cy={44} r={20 + p * 120} fill="none" stroke={C.blue} strokeWidth={3} opacity={(1 - p) * 0.8}/>; })}
  </g>
);

const Pylon: React.FC = () => (
  <g stroke={C.bone} strokeWidth={5} fill="none" strokeLinejoin="round">
    <path d="M-62 250 L-14 -80 L14 -80 L62 250"/>
    <path d="M-50 170 L50 170 M-38 90 L38 90 M-26 10 L26 10 M-14 -60 L14 -60"/>
    <path d="M-50 170 L38 90 M50 170 L-38 90 M-38 90 L26 10 M38 90 L-26 10 M-26 10 L14 -60 M26 10 L-14 -60"/>
    <path d="M-150 -60 L150 -60 M-110 10 L110 10" strokeWidth={6}/>
    {[-150, 150, -110, 110].map((x, i) => <g key={i}><line x1={x} y1={i < 2 ? -60 : 10} x2={x} y2={i < 2 ? -30 : 40} stroke={C.amber} strokeWidth={7}/></g>)}
  </g>
);

const Transformer: React.FC<{glow: number}> = ({glow}) => (
  <g>
    <rect x={-120} y={-70} width={240} height={150} rx={8} fill="#1b2438" stroke={C.bone} strokeWidth={4}/>
    {[-90, -60, -30, 0, 30, 60, 90].map(x => <line key={x} x1={x} x2={x} y1={-56} y2={66} stroke={C.dim} strokeWidth={4}/>)}
    <rect x={-90} y={-104} width={180} height={34} rx={17} fill="#26324d" stroke={C.bone} strokeWidth={3}/>
    {[-70, 0, 70].map(x => <g key={x}><rect x={x - 11} y={-170} width={22} height={66} fill={C.amber} stroke={C.bone} strokeWidth={2}/>{[0, 1, 2].map(i => <ellipse key={i} cx={x} cy={-150 + i * 18} rx={24} ry={7} fill={C.amber} stroke="#0a0e18" strokeWidth={2}/>)}</g>)}
    <rect x={-120} y={-70} width={240} height={150} rx={8} fill={C.red} opacity={0.35 * glow}/>
  </g>
);

const City: React.FC<{t: number; f: number}> = ({t, f}) => {
  const bl = [[-250, 90, 60], [-190, 150, 70], [-120, 110, 60], [-60, 190, 80], [20, 130, 70], [90, 170, 80], [170, 100, 60], [230, 140, 70]];
  return (
    <g>
      {bl.map(([x, h, w], i) => (
        <g key={i}>
          <rect x={x} y={-h} width={w} height={h} fill="#10192b" stroke="#2a3a5c" strokeWidth={2}/>
          {Array.from({length: Math.floor(h / 24)}).flatMap((_, r) => [0, 1, 2].map(cc => {
            const on = rnd(`w${i}${r}${cc}`) > 0.25; const flick = t > 3.5 ? rnd(`wf${i}${r}${cc}${Math.floor(f / 3)}`) > 0.35 + 0.4 * ease(prog(f, 3.5, 4.2)) : true;
            return <rect key={`${r}${cc}`} x={x + 9 + cc * (w - 18) / 3} y={-h + 10 + r * 24} width={10} height={12} fill={on && flick ? '#ffd27a' : '#1a2540'}/>;
          }))}
        </g>
      ))}
    </g>
  );
};

export const Scene3: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const dash = -f * 9; const X = 280;
  const rows = [
    {a: 0.2, y: 520, h: 'Satélites', s: 'GPS · comunicaciones'},
    {a: 0.9, y: 850, h: 'Red de alta tensión', s: 'líneas de transmisión'},
    {a: 1.6, y: 1190, h: 'Transformadores', s: 'toneladas de acero · años en reponerse'},
    {a: 2.25, y: 1500, h: 'La ciudad', s: 'hospitales · agua · internet'},
  ];
  return (
    <AbsoluteFill style={{background: 'linear-gradient(#0a1124, #101a34 60%, #121c38)'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, opacity: 0.5}}>
        {Array.from({length: 28}).map((_, i) => <line key={'h' + i} x1={0} x2={1080} y1={i * 70} y2={i * 70} stroke="#14203a" strokeWidth={1}/>)}
        {Array.from({length: 16}).map((_, i) => <line key={'v' + i} y1={0} y2={1920} x1={i * 70} x2={i * 70} stroke="#14203a" strokeWidth={1}/>)}
      </svg>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
        <line x1={X} x2={X} y1={560} y2={1480} stroke="#1c2a48" strokeWidth={8}/>
        <line x1={X} x2={X} y1={560} y2={560 + 920 * easeOut(prog(f, 0.3, 2.7))} stroke={C.orange} strokeWidth={6} strokeDasharray="26 22" strokeDashoffset={dash} style={{filter: 'drop-shadow(0 0 10px rgba(255,138,43,.9))'}}/>
        <g transform={`translate(${X},${rows[0].y}) scale(${0.95 * pop(f, rows[0].a)})`} opacity={lit(f, rows[0].a)}><Satellite t={t}/></g>
        <g opacity={lit(f, rows[1].a)}>
          <path d={`M${X - 120} ${rows[1].y - 40} Q${X - 200} ${rows[1].y - 10} 0 ${rows[1].y - 60}`} fill="none" stroke={C.bone} strokeWidth={3} opacity={0.8}/>
        </g>
        <g transform={`translate(${X},${rows[1].y}) scale(${0.85 * pop(f, rows[1].a)})`} opacity={lit(f, rows[1].a)}><Pylon/></g>
        <g transform={`translate(${X},${rows[2].y}) scale(${0.95 * pop(f, rows[2].a)})`} opacity={lit(f, rows[2].a)}><Transformer glow={ease(prog(f, 3.2, 3.9))}/></g>
        <g transform={`translate(${X},${rows[3].y + 70}) scale(${0.85 * pop(f, rows[3].a)})`} opacity={lit(f, rows[3].a)}><City t={t} f={f}/></g>
      </svg>
      {rows.map((r, i) => (
        <div key={i} style={{position: 'absolute', left: 520, top: r.y - 60, width: 520, opacity: lit(f, r.a + 0.1), transform: `translateX(${(1 - easeOut(prog(f, r.a, r.a + 0.5))) * 40}px)`, textShadow: '0 2px 18px #000'}}>
          <div style={{fontFamily: FONT_H, fontWeight: 700, fontSize: 48, color: C.bone, lineHeight: 1.1}}>{r.h}</div>
          <div style={{fontFamily: FONT_B, fontSize: 30, color: C.amber, marginTop: 10, lineHeight: 1.25}}>{r.s}</div>
        </div>
      ))}
      <Tag text="HOY" x={540} y={170} o={ (1 - ease(prog(f, 1.9, 2.3)))} size={120} color={C.bone}/>
      <Tag text="Todo depende de la electricidad" x={540} y={190} o={ease(prog(f, 2.6, 3.0))} size={50} color={C.bone} maxW={940}/>
      <Vignette a={0.5}/><Grain amt={0.04}/>
    </AbsoluteFill>
  );
};
