import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT_H, FONT_B, FPS, prog, ease, easeOut, Tag, Chip, clamp01, lerp, rnd, Grain, Vignette} from './common';

// Beat 5 · animación científica original: CME -> magnetosfera -> (A) satélites en órbita (B) corrientes inducidas en tierra
const EX = 540, EY = 1330, R = 150;            // Tierra en el encuadre inicial
const CYAN = '#7fe3ff';

const dipole = (L: number, side: 1 | -1, cDay: number, cNight: number, n = 60) => {
  const th0 = Math.asin(Math.sqrt(1 / L)); const pts: string[] = [];
  for (let i = 0; i <= n; i++) {
    const th = lerp(th0, Math.PI - th0, i / n); const r = L * R * Math.sin(th) ** 2;
    const x = r * Math.cos(th), rho = r * Math.sin(th);
    const k = side === 1 ? cDay : cNight;
    pts.push(`${i === 0 ? 'M' : 'L'}${(EX + x * (side === 1 ? 1 : 1)).toFixed(1)} ${(EY - side * rho * k).toFixed(1)}`);
  }
  return pts.join(' ');
};

const SatIcon: React.FC<{s?: number; hit?: number}> = ({s = 0.3, hit = 0}) => (
  <g transform={`scale(${s})`}>
    {[-1, 1].map(k => <rect key={k} x={k * 100 - 62} y={-30} width={124} height={60} fill="#0d2a52" stroke={C.blue} strokeWidth={5}/>)}
    <rect x={-34} y={-30} width={68} height={60} rx={6} fill="#dfe6f3" stroke="#fff" strokeWidth={4}/>
    <rect x={-34} y={-30} width={68} height={16} fill="#f0b64a"/>
    {hit > 0 && <circle r={90 * hit} fill="url(#hit)" opacity={0.9}/>}
  </g>
);

export const Scene4: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  // fases
  const trav = ease(t / 3.8);
  const front = lerp(490, 1070, trav), rad = lerp(60, 380, trav), cy = front - rad;
  const impact = ease(prog(f, 3.8, 5.4));
  const cDay = lerp(1, 0.58, impact), cNight = lerp(1, 1.65, impact);
  const compress = ease(prog(f, 6.1, 6.9));
  const sunFade = 1 - ease(prog(f, 5.9, 6.6));
  const gTrans = `translate(540 ${lerp(EY, 640, compress)}) scale(${lerp(1, 0.62, compress)}) translate(-540 ${-EY})`;
  const flash = 1 - ease(prog(f, 0, 0.7));
  const pulse = 0.5 + 0.5 * Math.sin(t * 6);
  const bubOp = 1 - ease(prog(f, 5.8, 6.8));
  const earthIn = ease(prog(f, 1.4, 2.3));
  // satélites
  const satsOn = ease(prog(f, 9.1, 9.6));
  const ground = ease(prog(f, 6.2, 6.9));
  const cur = ease(prog(f, 6.7, 7.2)); const heat = ease(prog(f, 7.6, 8.6));
  const dash = -f * 11;

  const stream = [-1, 1].flatMap(sd => [0, 1, 2, 3, 4].map(i => {
    const rr = R * (1.9 + i * 0.28);
    return <path key={`${sd}${i}`} d={`M${EX + sd * 40} ${EY - rr - 220} C${EX + sd * (rr + 120)} ${EY - rr - 100} ${EX + sd * (rr + 110)} ${EY + 60} ${EX + sd * (rr - 20)} ${EY + 300}`} fill="none" stroke={C.orange} strokeWidth={3 + (i % 2)} strokeDasharray="14 18" strokeDashoffset={dash * (1 + i * 0.08)} opacity={0.55 * impact * (1 - 0.15 * i)} strokeLinecap="round"/>;
  }));

  const lines = [1.7, 2.3, 3.2].flatMap((L, i) => [1, -1].map(sd => (
    <path key={`${L}${sd}`} d={dipole(L, sd as 1 | -1, cDay, cNight)} fill="none" stroke={CYAN} strokeWidth={4.5} opacity={0.6 + 0.35 * impact * (0.6 + 0.4 * pulse)} strokeLinecap="round"/>
  )));

  const particles = Array.from({length: 70}).map((_, i) => {
    const x0 = 120 + rnd(`px${i}`) * 840, sp = 380 + rnd(`ps${i}`) * 420; const y = ((rnd(`py${i}`) * 1500 + (t - 9.1) * sp) % 1500) - 150;
    return <circle key={i} cx={x0} cy={y} r={2.5 + 2.5 * rnd(`pr${i}`)} fill="#e8fbff" opacity={0.85 * satsOn}/>;
  });

  const sats = [0, 1, 2].map(i => {
    const a = t * 0.55 + i * 2.1; const ox = Math.cos(a) * 275, oy = Math.sin(a) * 275;
    const flashHit = rnd(`sh${i}${Math.floor(t * 5)}`) > 0.55 ? 1 : 0;
    return <g key={i} transform={`translate(${EX + ox} ${EY + oy})`} opacity={satsOn}><SatIcon s={0.34} hit={flashHit * satsOn}/></g>;
  });

  return (
    <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 90%, #0a1530 0%, #04060d 70%)'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
        <defs>
          <radialGradient id="earth" cx="50%" cy="22%" r="85%"><stop offset="0" stopColor="#7cc4ff"/><stop offset="0.45" stopColor="#1f5fa8"/><stop offset="1" stopColor="#050f24"/></radialGradient>
          <radialGradient id="atm" cx="50%" cy="50%" r="50%"><stop offset="0.82" stopColor="#59b3ff" stopOpacity="0"/><stop offset="0.95" stopColor="#59b3ff" stopOpacity=".55"/><stop offset="1" stopColor="#59b3ff" stopOpacity="0"/></radialGradient>
          <radialGradient id="cme" cx="50%" cy="50%" r="50%"><stop offset="0.55" stopColor="#ff7a1a" stopOpacity="0"/><stop offset="0.86" stopColor="#ff8a2b" stopOpacity=".55"/><stop offset="0.96" stopColor="#ffe3a0" stopOpacity=".95"/><stop offset="1" stopColor="#fff" stopOpacity="0"/></radialGradient>
          <radialGradient id="sunedge"><stop offset="0.9" stopColor="#fff"/><stop offset="1" stopColor="#000"/></radialGradient>
          <radialGradient id="hit"><stop offset="0" stopColor="#fff"/><stop offset="0.3" stopColor={CYAN} stopOpacity=".8"/><stop offset="1" stopColor={CYAN} stopOpacity="0"/></radialGradient>
          <radialGradient id="flare"><stop offset="0" stopColor="#fff"/><stop offset="0.3" stopColor="#ffd27a" stopOpacity=".8"/><stop offset="1" stopColor="#ff6a00" stopOpacity="0"/></radialGradient>
          <linearGradient id="gpanel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#0a1328"/><stop offset="1" stopColor="#050810"/></linearGradient>
        </defs>
        <g transform={gTrans}>
          {/* Sol real (SDO 304 Å) como borde superior */}
          <g opacity={sunFade}>
            <mask id="sunmask"><circle cx={540} cy={-250} r={720} fill="url(#sunedge)"/></mask>
            <image href={staticFile('sun304.jpg')} x={-313} y={-1134} width={1673} height={1673} mask="url(#sunmask)" style={{filter: 'saturate(1.15) brightness(1.1)'}}/>
            <circle cx={540} cy={470} r={Math.max(0.01, 600 * flash)} fill="url(#flare)" opacity={flash}/>
          </g>
          {/* CME */}
          <g opacity={bubOp}>
            <circle cx={540} cy={cy} r={rad} fill="url(#cme)" opacity={0.95}/>
            {Array.from({length: 40}).map((_, i) => { const a = Math.PI * (0.05 + 0.9 * rnd(`ca${i}`)); const rr = rad * (0.2 + 0.75 * rnd(`cr${i}`)); return <circle key={i} cx={540 + Math.cos(a) * rr * 1.0 * (rnd(`cs${i}`) > 0.5 ? 1 : -1)} cy={cy + Math.sin(a) * rr} r={3 + 4 * rnd(`cz${i}`)} fill="#ffc98a" opacity={0.5}/>; })}
          </g>
          {/* magnetosfera */}
          {lines}
          <circle cx={EX} cy={EY} r={R * 1.12} fill="url(#atm)" opacity={earthIn}/>
          <circle cx={EX} cy={EY} r={R} fill="url(#earth)" opacity={earthIn}/>
          {/* choque de proa */}
          <path d={`M${EX - 330 * cDay - 40} ${EY - 60} Q${EX} ${EY - R * 2.45 * cDay - 30} ${EX + 330 * cDay + 40} ${EY - 60}`} fill="none" stroke="#fff" strokeWidth={5} opacity={impact * (0.5 + 0.4 * pulse)} style={{filter: 'drop-shadow(0 0 14px #ffd27a)'}}/>
          {stream}
          {sats}
          {particles}
        </g>
        {/* panel terrestre */}
        <g opacity={ground} transform={`translate(0 ${(1 - ground) * 80})`}>
          <rect x={0} y={960} width={1080} height={960} fill="url(#gpanel)"/>
          <line x1={0} x2={1080} y1={960} y2={960} stroke={C.orange} strokeWidth={3} opacity={0.8}/>
          {/* suelo */}
          <rect x={0} y={1440} width={1080} height={140} fill="#0b0f1a"/>
          <line x1={0} x2={1080} y1={1440} y2={1440} stroke="#2a3552" strokeWidth={3}/>
          <path d="M0 1500 L1080 1500" stroke={C.blue} strokeWidth={4} strokeDasharray="18 16" strokeDashoffset={-dash} opacity={0.65 * cur}/>
          {[150, 430, 710].map((x, i) => (
            <g key={x} transform={`translate(${x} 1360) scale(0.6)`} stroke={C.bone} strokeWidth={6} fill="none" opacity={0.9}>
              <path d="M-62 90 L-14 -280 L14 -280 L62 90"/><path d="M-110 -260 L110 -260 M-80 -200 L80 -200" strokeWidth={7}/>
              <path d="M-50 20 L50 20 M-30 -90 L30 -90 M-50 20 L30 -90 M50 20 L-30 -90"/>
            </g>
          ))}
          {/* cables */}
          {[[150, 430], [430, 710], [710, 930]].map(([a, b], i) => <path key={i} d={`M${a} 1204 Q${(a + b) / 2} 1250 ${b} 1204`} fill="none" stroke={C.bone} strokeWidth={3} opacity={0.8}/>)}
          {[[150, 430], [430, 710], [710, 930]].map(([a, b], i) => <path key={'c' + i} d={`M${a} 1204 Q${(a + b) / 2} 1250 ${b} 1204`} fill="none" stroke={C.orange} strokeWidth={6} strokeDasharray="22 26" strokeDashoffset={dash} opacity={cur} style={{filter: 'drop-shadow(0 0 8px rgba(255,138,43,.9))'}}/>)}
          <path d="M60 1204 L150 1204" stroke={C.orange} strokeWidth={6} strokeDasharray="22 26" strokeDashoffset={dash} opacity={cur}/>
          {/* transformador */}
          <g transform="translate(940 1360)">
            <rect x={-70} y={-50} width={140} height={100} rx={6} fill="#1b2438" stroke={C.bone} strokeWidth={4}/>
            {[-50, -25, 0, 25, 50].map(x => <line key={x} x1={x} x2={x} y1={-38} y2={40} stroke={C.dim} strokeWidth={3}/>)}
            {[-40, 0, 40].map(x => <rect key={x} x={x - 7} y={-96} width={14} height={46} fill={C.amber}/>)}
            <rect x={-70} y={-50} width={140} height={100} rx={6} fill={C.red} opacity={0.65 * heat * (0.6 + 0.4 * pulse)}/>
            <circle r={150} cy={-10} fill="url(#flare)" opacity={0.55 * heat * (0.6 + 0.4 * pulse)}/>
            <path d={`M-20 -110 q10 -${20 + 10 * pulse} 0 -40 q-10 -20 0 -40`} stroke={C.red} strokeWidth={4} fill="none" opacity={heat * 0.7}/>
            <path d={`M20 -110 q-10 -${20 + 10 * pulse} 0 -40 q10 -20 0 -40`} stroke={C.red} strokeWidth={4} fill="none" opacity={heat * 0.7}/>
          </g>
          <path d="M930 1204 L940 1264" stroke={C.orange} strokeWidth={6} strokeDasharray="12 12" strokeDashoffset={dash} opacity={cur}/>
        </g>
      </svg>
      {/* rótulos */}
      <Chip text="Eyección de masa coronal" x={60} y={620} o={ease(prog(f, 0.5, 0.9)) * (1 - ease(prog(f, 3.6, 4.0)))} color={C.orange}/>
      <Chip text="Plasma + campo magnético" x={60} y={690} o={ease(prog(f, 1.2, 1.6)) * (1 - ease(prog(f, 3.6, 4.0))) * 0.9} color={C.amber}/>
      <Chip text="Esquema · no a escala" x={540} y={1560} o={ease(prog(f, 0.6, 1.0)) * (1 - ease(prog(f, 5.8, 6.2))) * 0.85} color={C.dim} align="center"/>
      <Chip text="Choca con el campo magnético terrestre" x={540} y={820} o={ease(prog(f, 3.9, 4.3)) * (1 - ease(prog(f, 5.8, 6.2)))} color={CYAN} align="center"/>
      <Tag text="EN ÓRBITA" x={540} y={170} o={satsOn} size={52} color={CYAN}/>
      <Tag text="Partículas y radiación dañan la electrónica" x={540} y={238} o={satsOn} size={34} color={C.bone} maxW={940}/>
      <Tag text="EN TIERRA" x={540} y={985} o={ground} size={52} color={C.orange}/>
      <Tag text="Corrientes inducidas en la red eléctrica" x={540} y={1053} o={ground} size={34} color={C.bone} maxW={940}/>
      <Vignette a={0.45}/><Grain amt={0.04}/>
    </AbsoluteFill>
  );
};
