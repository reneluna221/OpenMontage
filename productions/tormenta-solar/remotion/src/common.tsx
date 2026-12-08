import React from 'react';
import {interpolate, Easing, staticFile, random} from 'remotion';

export const FPS = 30;
export const T = (s: number) => Math.round(s * FPS);
export const C = {ink: '#05070d', bone: '#F4EFE6', orange: '#FF8A2B', amber: '#FFC15A', blue: '#59B3FF', red: '#FF4D3D', dim: '#8E98AE'};
export const FONT_H = "'Manrope', 'Inter', sans-serif";
export const FONT_B = "'Inter', 'Manrope', sans-serif";

export const FontFaces: React.FC = () => (
  <style>{`
    @font-face{font-family:'Manrope';src:url(${staticFile('manrope700.woff2')}) format('woff2');font-weight:700}
    @font-face{font-family:'Inter';src:url(${staticFile('inter.otf')}) format('opentype');font-weight:400}
  `}</style>
);

export const clamp01 = (x: number) => Math.min(1, Math.max(0, x));
export const ease = (x: number) => { x = clamp01(x); return x * x * (3 - 2 * x); };
export const easeOut = (x: number) => 1 - Math.pow(1 - clamp01(x), 3);
export const easeInOut = Easing.inOut(Easing.cubic);
/** progreso 0..1 entre dos instantes (s) de la escena */
export const prog = (f: number, a: number, b: number) => clamp01((f / FPS - a) / (b - a));
export const lerp = (a: number, b: number, x: number) => a + (b - a) * x;

/** Rótulo breve (Manrope/Inter), dentro de la zona segura. */
export const Tag: React.FC<{text: string; sub?: string; x?: number; y: number; align?: 'left' | 'center' | 'right'; o?: number; size?: number; color?: string; maxW?: number}> = ({text, sub, x = 540, y, align = 'center', o = 1, size = 44, color = C.bone, maxW = 900}) => (
  <div style={{position: 'absolute', left: align === 'center' ? x - maxW / 2 : align === 'left' ? x : x - maxW, top: y, width: maxW, textAlign: align, opacity: o, fontFamily: FONT_H, color, textShadow: '0 2px 24px rgba(0,0,0,.85), 0 0 2px rgba(0,0,0,.6)'}}>
    <div style={{fontSize: size, fontWeight: 700, letterSpacing: size > 60 ? -1 : 1.5, lineHeight: 1.08}}>{text}</div>
    {sub && <div style={{fontFamily: FONT_B, fontSize: Math.round(size * 0.5), marginTop: 10, color: C.dim, letterSpacing: 0.5, fontWeight: 400}}>{sub}</div>}
  </div>
);

export const Chip: React.FC<{text: string; x: number; y: number; o?: number; color?: string; align?: 'left' | 'center'}> = ({text, x, y, o = 1, color = C.orange, align = 'left'}) => (
  <div style={{position: 'absolute', left: align === 'center' ? x - 400 : x, top: y, width: align === 'center' ? 800 : undefined, textAlign: align, opacity: o}}>
    <span style={{display: 'inline-block', fontFamily: FONT_H, fontWeight: 700, fontSize: 28, letterSpacing: 3, color, padding: '8px 16px', border: `2px solid ${color}`, borderRadius: 4, background: 'rgba(5,7,13,.55)', textTransform: 'uppercase'}}>{text}</span>
  </div>
);

export const Grain: React.FC<{amt?: number}> = ({amt = 0.06}) => (
  <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, mixBlendMode: 'overlay', opacity: amt * 6, pointerEvents: 'none'}}>
    <filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/></filter>
    <rect width="1080" height="1920" filter="url(#gr)"/>
  </svg>
);
export const Vignette: React.FC<{a?: number}> = ({a = 0.55}) => (
  <div style={{position: 'absolute', inset: 0, background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, rgba(0,0,0,${a}) 100%)`, pointerEvents: 'none'}}/>
);
export const rnd = (seed: string | number) => random(String(seed));
