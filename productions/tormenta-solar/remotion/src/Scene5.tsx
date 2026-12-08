import React from 'react';
import {AbsoluteFill, OffthreadVideo, staticFile, useCurrentFrame} from 'remotion';
import {C, FONT_H, FONT_B, FPS, prog, ease, easeOut, Tag, Chip, clamp01, lerp, rnd, Grain, Vignette} from './common';

// Beat 6 · julio de 2012 · STEREO-A (metraje real, 195 Å, 23-jul-2012) + simulación NASA/CCMC ENLIL (no es fotografía)
const SPLIT = 8.8;   // s locales: cambio de STEREO a simulación

const Ring: React.FC<{x: number; y: number; r: number; color: string; o: number; label?: string; sub?: string; lx?: number; ly?: number; anchor?: 'start' | 'end' | 'middle'}> = ({x, y, r, color, o, label, sub, lx, ly, anchor = 'start'}) => (
  <g opacity={o}>
    <circle cx={x} cy={y} r={r * (1.8 - 0.8 * o)} fill="none" stroke={color} strokeWidth={4}/>
    <circle cx={x} cy={y} r={r * 1.35} fill="none" stroke={color} strokeWidth={2} opacity={0.5}/>
    {label && lx !== undefined && ly !== undefined && <>
      <line x1={x} y1={y} x2={lx} y2={ly} stroke={color} strokeWidth={2} opacity={0.8}/>
      <text x={lx} y={ly - 10} fill={color} fontFamily={FONT_H} fontWeight={700} fontSize={36} textAnchor={anchor} style={{paintOrder: 'stroke', stroke: '#000', strokeWidth: 6}}>{label}</text>
      {sub && <text x={lx} y={ly + 30} fill={C.bone} fontFamily={FONT_B} fontSize={26} textAnchor={anchor} style={{paintOrder: 'stroke', stroke: '#000', strokeWidth: 5}}>{sub}</text>}
    </>}
  </g>
);

export const Scene5: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const s1 = t < SPLIT + 0.2;
  const clip = clamp01(t / SPLIT);
  const hh = Math.floor(clip * 24), mm = Math.floor((clip * 24 - hh) * 60);
  const clock = `${String(hh).padStart(2, '0')}:${String(mm).padStart(2, '0')}`;
  const enIn = ease(prog(f, SPLIT, SPLIT + 0.35));
  const flash = Math.max(0, 1 - Math.abs(t - SPLIT) / 0.12) * 0.9;
  const pulse = 0.5 + 0.5 * Math.sin(t * 7);
  return (
    <AbsoluteFill style={{background: '#020403'}}>
      {/* STEREO-A: cada fotograma = fracción del 23 de julio de 2012 */}
      {t < SPLIT + 0.35 && (
        <AbsoluteFill style={{opacity: 1 - enIn}}>
          <div style={{position: 'absolute', left: 0, top: 330, width: 1080, height: 980, opacity: ease(prog(f, 0, 0.5))}}>
            <OffthreadVideo src={staticFile('stereo195.mp4')} muted playbackRate={1.087} style={{width: 1080, height: 980}}/>
          </div>
          <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
            <Ring x={645} y={990} r={92} color={C.amber} o={ease(prog(f, 1.6, 2.2)) * (1 - ease(prog(f, 7.6, 8.2)))} label="Región activa" sub="origen de la eyección" lx={645} ly={1235} anchor="middle"/>
            <Ring x={190} y={500} r={70} color={C.blue} o={ease(prog(f, 5.6, 6.2)) * (1 - ease(prog(f, 8.3, 8.8)))} label="Rayas y puntos" sub="partículas de alta energía en el sensor" lx={90} ly={400} anchor="start"/>
            {/* reloj UTC */}
            <rect x={90} y={1370} width={900} height={8} rx={4} fill="#13261a"/>
            <rect x={90} y={1370} width={900 * clip} height={8} rx={4} fill={C.amber}/>
            <circle cx={90 + 900 * clip} cy={1374} r={14} fill={C.amber}/>
          </svg>
          <Tag text={clock + ' UTC'} x={540} y={1400} o={ease(prog(f, 0.4, 0.8))} size={70} color={C.bone}/>
          <Chip text="STEREO-A · metraje real · 195 Å" x={540} y={150} o={ease(prog(f, 0.2, 0.6))} color={C.amber} align="center"/>
          <Tag text="23 DE JULIO DE 2012" x={540} y={220} o={ease(prog(f, 0.3, 0.8))} size={62} color={C.bone} maxW={980}/>
          <Tag text="Un día completo del Sol en 9 segundos" x={540} y={1490} o={ease(prog(f, 0.8, 1.3)) * (1 - ease(prog(f, 7.8, 8.4)))} size={34} color={C.dim}/>
        </AbsoluteFill>
      )}
      {/* Simulación ENLIL */}
      {t >= SPLIT && (
        <AbsoluteFill style={{opacity: enIn, background: '#0a0b0e'}}>
          <div style={{position: 'absolute', left: 0, top: 390, width: 1080, height: 1080}}>
            <OffthreadVideo src={staticFile('enlil.mp4')} muted playbackRate={0.94} style={{width: 1080, height: 1080}}/>
          </div>
          <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
            <Ring x={800} y={930} r={34} color={C.blue} o={ease(prog(f, SPLIT + 0.6, SPLIT + 1.1))} label="TIERRA" sub="fuera de la trayectoria" lx={880} ly={1030} anchor="middle"/>
            <Ring x={410} y={716} r={38} color={C.red} o={ease(prog(f, SPLIT + 1.8, SPLIT + 2.3))} label="STEREO-A" sub="en la trayectoria" lx={300} ly={640} anchor="middle"/>
          </svg>
          <Chip text="Simulación NASA · ENLIL" x={540} y={150} o={ease(prog(f, SPLIT + 0.2, SPLIT + 0.6))} color={C.blue} align="center"/>
          <Tag text="La Tierra no estaba en su camino" x={540} y={232} o={ease(prog(f, SPLIT + 0.4, SPLIT + 0.9))} size={54} color={C.bone} maxW={980}/>
          <Tag text="Tan fuerte como la de 1859 · NASA" x={540} y={1480} o={ease(prog(f, SPLIT + 3.4, SPLIT + 3.9))} size={38} color={C.amber} maxW={980}/>
        </AbsoluteFill>
      )}
      <AbsoluteFill style={{background: '#fff', opacity: flash}}/>
      <Vignette a={0.35}/><Grain amt={0.03}/>
    </AbsoluteFill>
  );
};
