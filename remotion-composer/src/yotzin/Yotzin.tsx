import React, { createContext, useContext } from "react";
import {
  AbsoluteFill, Sequence, useCurrentFrame, interpolate, Easing, Img, OffthreadVideo, staticFile,
} from "remotion";

/* ARCHIVO NEXO · YOTZIN — composición atelier 1080×1920 @30 (125,0 s = 3750 fotogramas).
   La voz NO se incluye aquí: el MP3 del usuario se mezcla aparte en FFmpeg sin procesar. */
const FPS = 30;
const W = 1080, H = 1920;
const C = { bg: "#06080c", ink: "#f2ead8", amber: "#e3a45b", ember: "#ff8a3d", dim: "#98a2ad", teal: "#74bdb5", soil: "#3b2a1d" };
const HEAD = "NexoManrope, sans-serif", BODY = "NexoInter, sans-serif";

const G0 = createContext(0);
const useG = () => { const f = useCurrentFrame(); return f / FPS + useContext(G0); };
const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const ramp = (t: number, a: number, b: number, e = Easing.inOut(Easing.cubic)) =>
  interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
const win = (t: number, a: number, b: number, fi = 0.5, fo = 0.5) => ramp(t, a, a + fi) * (1 - ramp(t, b - fo, b));
const rnd = (i: number) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

const Scene: React.FC<{ a: number; b: number; fi?: number; fo?: number; children: React.ReactNode }> = ({ a, b, fi = 0.5, fo = 0.5, children }) => (
  <Sequence from={Math.round(a * FPS)} durationInFrames={Math.round((b - a) * FPS)} layout="none">
    <G0.Provider value={a}><SceneInner a={a} b={b} fi={fi} fo={fo}>{children}</SceneInner></G0.Provider>
  </Sequence>
);
const SceneInner: React.FC<any> = ({ a, b, fi, fo, children }) => {
  const t = useG();
  return <AbsoluteFill style={{ opacity: ramp(t, a, a + fi) * (1 - ramp(t, b - fo, b)) }}>{children}</AbsoluteFill>;
};

const Fonts = () => (
  <style>{`
  @font-face{font-family:NexoManrope;src:url(${staticFile("yotzin/manrope.woff2")}) format("woff2");font-weight:700}
  @font-face{font-family:NexoInter;src:url(${staticFile("yotzin/inter.otf")})}`}</style>
);

/* ---------- texto ---------- */
const Txt: React.FC<{ x: number; y: number; size?: number; w?: number; color?: string; head?: boolean; a: number; b: number; align?: any; ls?: number; weight?: number; children: React.ReactNode; fi?: number; fo?: number; rise?: number }> =
  ({ x, y, size = 44, w = 860, color = C.ink, head, a, b, align = "left", ls = 0, children, fi = 0.6, fo = 0.5, rise = 18 }) => {
    const t = useG(); const o = win(t, a, b, fi, fo);
    return <div style={{ position: "absolute", left: x, top: y + (1 - ramp(t, a, a + fi)) * rise, width: w, opacity: o, color, textAlign: align, fontFamily: head ? HEAD : BODY,
      fontWeight: head ? 700 : 400, fontSize: size, lineHeight: 1.12, letterSpacing: ls, textShadow: "0 2px 18px rgba(0,0,0,.85)" }}>{children}</div>;
  };
const Credit: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) =>
  <Txt x={70} y={1468} size={25} w={700} color={C.dim} a={a} b={b} fi={0.8} rise={0}>{children}</Txt>;
const Tag: React.FC<{ a: number; b: number; children: React.ReactNode; y?: number }> = ({ a, b, children, y = 168 }) => {
  const t = useG(); const o = win(t, a, b, 0.6, 0.6);
  return <div style={{ position: "absolute", left: 70, top: y, opacity: o, padding: "9px 20px", border: `1.5px solid ${C.amber}`, borderRadius: 40, color: C.amber,
    fontFamily: BODY, fontSize: 25, letterSpacing: 3, textTransform: "uppercase", background: "rgba(6,8,12,.55)" }}>{children}</div>;
};
const Vignette = ({ k = 0.75 }: { k?: number }) => (
  <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 38%, rgba(0,0,0,${k}) 100%)` }} />
);
const Grain: React.FC = () => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{ opacity: 0.06, mixBlendMode: "overlay", backgroundImage: `radial-gradient(rgba(255,255,255,.9) 1px, transparent 1.2px)`,
    backgroundSize: "7px 7px", backgroundPosition: `${(f * 37) % 7}px ${(f * 53) % 7}px` }} />;
};

/* ---------- paisaje procedural (Cuenca de México · conceptual) ---------- */
const ridgePath = (seed: number, base: number, amp: number, peaks: { c: number; h: number; w: number; p?: number }[] = []) => {
  let d = `M0,${H}`;
  for (let x = 0; x <= W + 20; x += 20) {
    let y = base - amp * (0.5 * Math.sin(x * 0.006 + seed) + 0.3 * Math.sin(x * 0.017 + seed * 2.3) + 0.2 * Math.sin(x * 0.041 + seed * 5.1));
    for (const pk of peaks) y -= pk.h * Math.pow(Math.max(0, 1 - Math.abs(x - pk.c) / pk.w), pk.p ?? 1.25);
    d += ` L${x},${y.toFixed(1)}`;
  }
  return d + ` L${W + 20},${H} Z`;
};
const PEAKS = [{ c: 330, h: 330, w: 260, p: 1.05 }, { c: 700, h: 250, w: 300, p: 1.3 }, { c: 890, h: 110, w: 160, p: 1.2 }];
const FAR = ridgePath(1.3, 900, 40, PEAKS), MID = ridgePath(4.2, 990, 55), NEAR = ridgePath(7.7, 1080, 40);
const mix = (a: number[], b: number[], k: number) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
const rgb = (c: number[]) => `rgb(${c[0]},${c[1]},${c[2]})`;

const Landscape: React.FC<{ dawn: number; push: number; lights?: number }> = ({ dawn, push, lights = 0 }) => {
  const t = useG(); const f = useCurrentFrame();
  const top = rgb(mix([5, 8, 20], [38, 62, 105], dawn)), mid = rgb(mix([12, 16, 34], [226, 150, 98], dawn)), low = rgb(mix([22, 24, 40], [250, 200, 130], dawn));
  const farC = rgb(mix([10, 12, 24], [74, 82, 112], dawn)), midC = rgb(mix([8, 10, 18], [48, 56, 74], dawn)), nearC = rgb(mix([4, 6, 10], [18, 24, 28], dawn));
  const sc = 1 + push * 0.12, ty = -push * 70;
  return (
    <AbsoluteFill style={{ background: C.bg }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute" }}>
        <defs>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={top} /><stop offset=".55" stopColor={mid} /><stop offset="1" stopColor={low} /></linearGradient>
          <radialGradient id="sun" cx="50%" cy="50%" r="50%"><stop offset="0" stopColor="#fff2cf" stopOpacity={0.95 * dawn} /><stop offset=".25" stopColor="#ffb468" stopOpacity={0.55 * dawn} /><stop offset="1" stopColor="#ffb468" stopOpacity="0" /></radialGradient>
          <linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={low} stopOpacity=".95" /><stop offset="1" stopColor={top} /></linearGradient>
          <linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset=".5" stopColor="#ffe3c0" stopOpacity={0.22 * dawn + 0.05} /><stop offset="1" stopColor="#fff" stopOpacity="0" /></linearGradient>
          <clipPath id="snow"><rect x="0" y="0" width={W} height="700" /></clipPath>
        </defs>
        <g transform={`translate(${W / 2} ${H * 0.55}) scale(${sc}) translate(${-W / 2} ${-H * 0.55 + ty})`}>
          <rect x={-100} y={-200} width={W + 200} height={1400} fill="url(#sky)" />
          {Array.from({ length: 90 }).map((_, i) => (
            <circle key={i} cx={rnd(i) * W} cy={rnd(i + 99) * 700} r={0.8 + rnd(i + 5) * 1.6} fill="#fff" opacity={(1 - dawn) * (0.35 + 0.65 * Math.abs(Math.sin(f * 0.04 + i)))} />
          ))}
          <circle cx={560} cy={830 - dawn * 70} r={420} fill="url(#sun)" />
          <path d={FAR} fill={farC} />
          <g clipPath="url(#snow)"><path d={FAR} fill="#eef2f8" opacity={0.2 + 0.7 * dawn} transform="translate(0,0)" style={{ clipPath: "inset(0 0 0 0)" }} /></g>
          <path d={FAR} fill={farC} opacity={0.55} />
          <rect x={-100} y={820} width={W + 200} height={110} fill="url(#mist)" style={{ transform: `translateX(${Math.sin(t * 0.3) * 40}px)` }} />
          <path d={MID} fill={midC} />
          <rect x={0} y={1010} width={W} height={480} fill="url(#lake)" />
          <g opacity={0.26} transform={`translate(0 ${2 * 1010}) scale(1 -1)`}><path d={MID} fill={midC} /></g>
          {Array.from({ length: 26 }).map((_, i) => {
            const y = 1030 + i * 17 + (i * i * 0.35); const x = ((rnd(i) * W + t * (12 + i)) % (W + 200)) - 100;
            return <rect key={i} x={x} y={y} width={90 + rnd(i + 3) * 160} height={2 + i * 0.08} fill="#ffe0b0" opacity={0.10 * dawn + 0.03} rx={1} />;
          })}
          <rect x={-100} y={1000} width={W + 200} height={90} fill="url(#mist)" style={{ transform: `translateX(${Math.cos(t * 0.25) * 55}px)` }} />
          <path d={NEAR} fill={nearC} transform="translate(0,430)" />
          <rect x={-100} y={1480} width={W + 200} height={500} fill={nearC} />
        </g>
        {lights > 0 && (
          <g opacity={lights}>
            {Array.from({ length: 11 }).map((_, r) => Array.from({ length: 16 }).map((__, c) => {
              const i = r * 16 + c; const y = 1330 + r * 52 + rnd(i) * 10; const spread = 0.55 + r * 0.075; const x = W / 2 + (c - 7.5) * 66 * spread + (rnd(i + 7) - 0.5) * 14;
              return <circle key={i} cx={x} cy={y} r={2 + r * 0.22} fill={rnd(i + 3) > 0.7 ? "#ffd89a" : "#ff9a4d"} opacity={0.35 + 0.65 * rnd(i + 11) * (0.5 + 0.5 * Math.sin(f * 0.07 + i))} />;
            }))}
            {[-1, 1].map((s) => <line key={s} x1={W / 2 + s * 30} y1={1300} x2={W / 2 + s * 520} y2={1900} stroke="#ffb86a" strokeWidth={2.5} opacity={0.5} />)}
          </g>
        )}
      </svg>
      <Vignette k={0.55} />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 1: gancho · profundidad del tiempo ---------- */
const AX = 150, AY0 = 560, AY1 = 1260, DEEP = 13087;
const yOf = (yrs: number) => AY0 + (yrs / DEEP) * (AY1 - AY0);
const markerYears = (t: number) => {
  const k = [[0.3, 0], [2.3, 4500], [3.9, 1750], [5.2, 700], [6.0, 700], [9.6, 13087]];
  for (let i = 0; i < k.length - 1; i++) if (t <= k[i + 1][0]) {
    const p = ramp(t, k[i][0], k[i + 1][0], i === k.length - 2 ? Easing.inOut(Easing.cubic) : Easing.inOut(Easing.quad));
    return k[i][1] + (k[i + 1][1] - k[i][1]) * p;
  }
  return DEEP;
};
const S1: React.FC = () => {
  const t = useG();
  const dawn = ramp(t, 4.5, 10.4), yrs = markerYears(t);
  const nodes = [{ n: "mexicas · Tenochtitlan", yr: 700, at: 4.9, show: "~1325" }, { n: "mayas clásicos", yr: 1750, at: 3.5, show: "~250 d. C." }, { n: "pirámides de Giza", yr: 4500, at: 1.6, show: "~2500 a. C." }];
  return (
    <AbsoluteFill>
      <Landscape dawn={dawn} push={ramp(t, 0, 10.4, Easing.linear)} lights={1 - ramp(t, 0.6, 7.5)} />
      <Txt x={0} y={170} w={W} size={26} color={C.amber} a={0.1} b={10} align="center" ls={9}>ARCHIVO NEXO</Txt>
      {/* contador */}
      <Txt x={0} y={238} w={W} head size={170} a={0.1} b={10.4} align="center" fi={0.3} rise={0}>
        {Math.round(yrs).toLocaleString("es-MX")}
      </Txt>
      <Txt x={0} y={452} w={W} size={32} color={C.ink} a={0.2} b={10.4} align="center" ls={10} fi={0.3} rise={0}>AÑOS ATRÁS</Txt>
      {/* eje */}
      <svg width={W} height={H} style={{ position: "absolute" }}>
        <line x1={AX} y1={AY0} x2={AX} y2={AY1} stroke={C.ink} strokeOpacity={0.35 * win(t, 0.3, 10.4)} strokeWidth={2} />
        {nodes.map((nd) => {
          const lit = ramp(t, nd.at, nd.at + 0.3) ; const pulse = Math.exp(-Math.max(0, t - nd.at) * 1.6);
          return <g key={nd.n} opacity={win(t, 0.5, 10.2)}>
            <circle cx={AX} cy={yOf(nd.yr)} r={8 + 10 * pulse * lit} fill={C.amber} opacity={0.25 + 0.75 * lit} />
            <text x={AX + 34} y={yOf(nd.yr) + 9} fill={C.ink} opacity={0.35 + 0.65 * lit} fontFamily={BODY} fontSize={30}>{nd.n} · <tspan fill={C.amber}>{nd.show}</tspan></text>
          </g>;
        })}
        <circle cx={AX} cy={yOf(yrs)} r={13} fill="#fff4dc" opacity={win(t, 0.2, 10.4)} />
        <circle cx={AX} cy={yOf(yrs)} r={34} fill={C.ember} opacity={0.22 * win(t, 0.2, 10.4)} />
        <line x1={AX} y1={AY0} x2={AX} y2={yOf(yrs)} stroke={C.ember} strokeWidth={4} opacity={0.9 * win(t, 0.2, 10.4)} />
      </svg>
      <Txt x={AX + 34} y={yOf(DEEP) - 20} w={780} head size={48} color="#fff3dc" a={8.6} b={10.4} fi={0.7}>Yotzin · hace ~13 000 años</Txt>
      <Txt x={0} y={1330} w={W} size={34} color={C.ink} a={6.1} b={10.3} align="center" fi={0.8}>Cuenca de México</Txt>
      <Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 2: bajo lo cotidiano · AIFA (esquema conceptual) ---------- */
const S2: React.FC = () => {
  const t = useG();
  const draw = ramp(t, 10.5, 14.2, Easing.out(Easing.cubic));
  const L = (len: number) => ({ strokeDasharray: len, strokeDashoffset: len * (1 - draw) });
  const dive = ramp(t, 14.8, 16.4);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 40%, #121a26 0%, #06080c 80%)" }}>
      <svg width={W} height={H} style={{ position: "absolute", transform: `translateY(${-dive * 260}px) scale(${1 + dive * 0.1})` }}>
        {Array.from({ length: 16 }).map((_, i) => <ellipse key={i} cx={560} cy={880} rx={90 + i * 60} ry={60 + i * 46} fill="none" stroke={C.teal} strokeOpacity={0.12 + 0.06 * (i % 3 === 0 ? 1 : 0)} strokeWidth={1.4} transform={`rotate(-14 560 880)`} />)}
        {[0, 1].map((k) => <rect key={k} x={150 + k * 330} y={420} width={110} height={760} rx={4} fill="none" stroke={C.amber} strokeWidth={4} {...L(1800)} transform={`rotate(${-12 + k * 0} ${200 + k * 330} 900)`} />)}
        <rect x={150} y={900} width={640} height={110} fill="none" stroke={C.ink} strokeOpacity={0.8} strokeWidth={3} {...L(1500)} transform="rotate(-12 470 950)" />
        {Array.from({ length: 20 }).map((_, i) => <circle key={i} cx={205 + (i % 2) * 330 + (rnd(i) - 0.5) * 6} cy={440 + Math.floor(i / 2) * 72} r={4} fill="#ffd89a" opacity={win(t, 12 + i * 0.08, 16.3) * 0.9} transform="rotate(-12 205 900)" />)}
      </svg>
      <Tag a={10.6} b={16.2}>Esquema conceptual</Tag>
      <Txt x={70} y={1260} w={900} head size={62} a={14.6} b={16.4} fi={0.7}>Aeropuerto Internacional Felipe Ángeles</Txt>
      <Txt x={70} y={1400} w={900} size={36} color={C.dim} a={15.0} b={16.4} fi={0.8}>AIFA · Zumpango, Estado de México</Txt>
      <Txt x={70} y={300} w={900} size={44} color={C.amber} a={10.9} b={14.4} fi={0.8}>Debajo de lo cotidiano…</Txt>
      <Vignette /><Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 3: excavación (Flow A) + revelación del esqueleto ---------- */
const STRATA = [
  { n: "Posclásico", c: "#6b4c33", h: 120 }, { n: "Clásico · Epiclásico", c: "#563a27", h: 150 },
  { n: "Capas sin ocupación visible", c: "#41301f", h: 190 }, { n: "Precerámico · Sitio M-3", c: "#2a2018", h: 220 },
];
const S3: React.FC = () => {
  const t = useG();
  const clip = win(t, 17.2, 24.4, 0.9, 0.9);
  const reveal = ramp(t, 24.6, 29.0, Easing.inOut(Easing.cubic));
  const strata = win(t, 16.2, 17.8, 0.2, 0.9);
  const scroll = ramp(t, 16.2, 18.2) * 280;
  return (
    <AbsoluteFill style={{ background: "#07090c" }}>
      <AbsoluteFill style={{ opacity: strata }}>
        <div style={{ position: "absolute", left: 0, top: -scroll + 80, width: W }}>
          <div style={{ height: 260, background: "linear-gradient(#27364a,#6b4c33)" }} />
          {STRATA.map((s, i) => <div key={i} style={{ height: s.h + 100, background: s.c, borderTop: "2px solid rgba(255,255,255,.07)", position: "relative" }}>
            {Array.from({ length: 40 }).map((_, k) => <div key={k} style={{ position: "absolute", left: rnd(k + i * 50) * W, top: rnd(k + i * 77 + 3) * (s.h + 100), width: 3 + rnd(k) * 8, height: 3 + rnd(k + 1) * 5, background: "rgba(0,0,0,.35)", borderRadius: 3 }} />)}
          </div>)}
        </div>
        {STRATA.map((s, i) => <Txt key={i} x={70} y={(i === 0 ? 420 : i === 1 ? 560 : i === 2 ? 760 : 980) - scroll * 0.0} size={28} color={C.ink} w={700} a={16.4 + i * 0.25} b={17.9} fi={0.3} rise={0}>{s.n}</Txt>)}
      </AbsoluteFill>
      {/* Flow A: recreación conceptual */}
      <AbsoluteFill style={{ opacity: clip }}>
        <OffthreadVideo src={staticFile("yotzin/flow_A.mp4")} muted style={{ width: W, height: H, objectFit: "cover", transform: `scale(${1.04 + ramp(t, 17, 24.4, Easing.linear) * 0.04})` }} />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 28%, rgba(0,0,0,0) 62%, rgba(0,0,0,.8) 100%)" }} />
      </AbsoluteFill>
      <Tag a={17.4} b={24.2}>Recreación</Tag>
      <Txt x={70} y={1040} w={900} head size={150} a={17.7} b={19.4} fi={0.4}>2021</Txt>
      <Txt x={70} y={1210} w={900} size={40} a={20.7} b={24.2} fi={0.7}>Santa Lucía · Zumpango, Estado de México</Txt>
      {/* esqueleto auténtico: revelación progresiva sobre lámina de museo */}
      <AbsoluteFill style={{ opacity: ramp(t, 24.2, 25.2) }}>
        <div style={{ position: "absolute", left: 40, top: 720, width: 1000, height: 411 + 120, borderRadius: 14, background: "#ddd6c6", boxShadow: "0 30px 120px rgba(0,0,0,.7)", clipPath: `inset(0 ${(1 - reveal) * 100}% 0 0)`, overflow: "hidden" }}>
          <Img src={staticFile("yotzin/esqueleto.jpg")} style={{ position: "absolute", left: 0, top: 60, width: 1000 }} />
        </div>
        <div style={{ position: "absolute", left: 40 + reveal * 1000 - 6, top: 710, width: 12, height: 551, background: "linear-gradient(transparent,#ffbf7a,transparent)", opacity: reveal < 0.99 ? 0.9 : 0 }} />
      </AbsoluteFill>
      <Txt x={70} y={1260} w={900} size={34} color={C.ink} a={25.8} b={29.0} fi={0.8}>Sitio M-3 · el único esqueleto del sitio</Txt>
      <Txt x={70} y={580} w={900} head size={62} a={24.4} b={29.2} fi={0.8}>Un esqueleto humano</Txt>
      <Credit a={25} b={29.2}>Fotografía: INAH · Proyecto de Salvamento Arqueológico Tren Querétaro-Irapuato</Credit>
      <Vignette k={0.5} /><Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 4: características documentadas + nombre ---------- */
const S4: React.FC = () => {
  const t = useG();
  const zoom = 1 + ramp(t, 29.2, 38.5, Easing.linear) * 0.28;
  const fadeName = ramp(t, 38.9, 39.5);
  return (
    <AbsoluteFill style={{ background: "#07090c" }}>
      <AbsoluteFill style={{ opacity: 1 - fadeName }}>
        <div style={{ position: "absolute", left: 40, top: 720, width: 1000, height: 531, borderRadius: 14, background: "#ddd6c6", overflow: "hidden", boxShadow: "0 30px 120px rgba(0,0,0,.7)",
          transform: `translateX(${-ramp(t, 29.2, 38.5, Easing.linear) * 90}px) scale(${zoom})`, transformOrigin: "30% 50%" }}>
          <Img src={staticFile("yotzin/esqueleto.jpg")} style={{ position: "absolute", left: 0, top: 60, width: 1000 }} />
        </div>
        {/* edad */}
        <Txt x={70} y={330} w={940} head size={96} a={32.2} b={38.9} fi={0.6}>25–30 años</Txt>
        <Txt x={70} y={450} w={940} size={34} color={C.dim} a={32.6} b={38.9} fi={0.6}>edad estimada a partir de los terceros molares</Txt>
        {/* estatura */}
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {(() => { const p = ramp(t, 35.0, 37.4); const x1 = 70, x2 = 70 + 880 * p; return <g opacity={win(t, 35, 38.9, 0.4, 0.5)}>
            <line x1={x1} y1={1310} x2={x2} y2={1310} stroke={C.amber} strokeWidth={4} /><line x1={x1} y1={1290} x2={x1} y2={1330} stroke={C.amber} strokeWidth={4} /><line x1={x2} y1={1290} x2={x2} y2={1330} stroke={C.amber} strokeWidth={4} /></g>; })()}
        </svg>
        <Txt x={70} y={1345} w={940} head size={74} a={35.4} b={38.9} fi={0.5}>1,75 m <span style={{ fontFamily: BODY, fontWeight: 400, fontSize: 34, color: C.dim }}>· estatura aproximada</span></Txt>
        <Credit a={29.4} b={38.9}>Fotografía: INAH · Proyecto de Salvamento Arqueológico Tren Querétaro-Irapuato</Credit>
      </AbsoluteFill>
      {/* nombre */}
      <AbsoluteFill style={{ opacity: fadeName, background: "radial-gradient(ellipse at 50% 46%, #1b1410 0%, #06080c 75%)" }}>
        <Txt x={0} y={700} w={W} head size={158} align="center" ls={ramp(t, 39.0, 41.8) * 14 + 4} a={39.0} b={41.8} fi={0.5} fo={0.1} rise={0}>YOTZIN</Txt>
        <Txt x={0} y={930} w={W} size={42} color={C.amber} align="center" a={40.0} b={41.8} fi={0.7} fo={0.1}>«único», en náhuatl</Txt>
      </AbsoluteFill>
      <Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 5: huesos robustos (cráneo, foto INAH) ---------- */
const S5: React.FC = () => {
  const t = useG();
  const k = ramp(t, 41.8, 47.7, Easing.linear);
  return (
    <AbsoluteFill style={{ background: "#05070a" }}>
      <Img src={staticFile("yotzin/craneo_color.jpg")} style={{ position: "absolute", left: -110, top: -60, width: 1300, height: 1690, objectFit: "cover", transform: `scale(${1.02 + k * 0.1}) translateY(${-k * 20}px)`, transformOrigin: "50% 40%", opacity: 0.95 }} />
      <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(5,7,10,.0) 52%, #05070a 80%)" }} />
      <Txt x={70} y={1260} w={900} size={36} color={C.amber} a={42.4} b={47.7} ls={5}>CARACTERÍSTICAS QUE INTRIGARON</Txt>
      <Txt x={70} y={1310} w={900} head size={80} a={45.8} b={47.7} fi={0.5}>Huesos robustos</Txt>
      <Credit a={42} b={47.7}>Fotografía: INAH / Secretaría de Cultura</Credit>
      <Vignette k={0.6} /><Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 6: cráneo alargado + desgaste dental ---------- */
const Ellipse: React.FC<{ cx: number; cy: number; rx: number; ry: number; color: string; label: string; sub: string; a: number }> = ({ cx, cy, rx, ry, color, label, sub, a }) => {
  const t = useG(); const p = ramp(t, a, a + 1.2);
  return <g opacity={p}>
    <ellipse cx={cx} cy={cy} rx={rx * p} ry={ry * p} fill="none" stroke={color} strokeWidth={5} />
    <ellipse cx={cx} cy={cy} rx={rx * p} ry={ry * p} fill={color} opacity={0.1} />
    <text x={cx} y={cy + ry + 60} fill={C.ink} fontFamily={HEAD} fontSize={38} textAnchor="middle">{label}</text>
    <text x={cx} y={cy + ry + 100} fill={C.dim} fontFamily={BODY} fontSize={28} textAnchor="middle">{sub}</text>
  </g>;
};
const S6: React.FC = () => {
  const t = useG();
  const a = win(t, 47.6, 50.7, 0.5, 0.6), b = win(t, 50.2, 58.3, 0.7, 0.7);
  return (
    <AbsoluteFill style={{ background: "#05070a" }}>
      <AbsoluteFill style={{ opacity: a }}>
        <Img src={staticFile("yotzin/craneo_negro.jpg")} style={{ position: "absolute", left: 190, top: 130, width: 700, transform: `scale(${1 + ramp(t, 47.6, 50.7, Easing.linear) * 0.06})`, transformOrigin: "50% 40%" }} />
        <svg width={W} height={H} style={{ position: "absolute" }}>
          <Ellipse cx={330} cy={1180} rx={95} ry={95} color={C.teal} label="Redondeado" sub="mesocráneo · cuenca de México" a={48.4} />
          <Ellipse cx={760} cy={1180} rx={70} ry={125} color={C.amber} label="Alargado" sub="dolicocráneo · Yotzin" a={49.2} />
        </svg>
        <Txt x={70} y={1010} w={900} head size={64} a={48.2} b={50.7} fi={0.4}>Cráneo alargado</Txt>
        <Credit a={47.8} b={50.7}>Fotografía: INAH</Credit>
      </AbsoluteFill>
      <AbsoluteFill style={{ opacity: b }}>
        <div style={{ position: "absolute", left: 0, top: 330, width: W, height: 560, overflow: "hidden" }}>
          <Img src={staticFile("yotzin/dientes.jpg")} style={{ height: 600, width: "auto", maxWidth: "none", marginLeft: -ramp(t, 50.2, 58.2, Easing.linear) * 70, marginTop: -20 }} />
        </div>
        <Txt x={70} y={1000} w={900} head size={68} a={51.9} b={58.0} fi={0.5}>Desgaste dental pronunciado</Txt>
        <Txt x={70} y={1110} w={900} size={36} color={C.dim} a={53.0} b={58.0} fi={0.7}>Un indicio sobre cómo vivió</Txt>
        <Credit a={50.6} b={58.0}>Fotografía: INAH / Secretaría de Cultura</Credit>
      </AbsoluteFill>
      <Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 7–8: fechamiento y resultados de laboratorio ---------- */
const AY = (yrs: number) => 440 + ((13300 - yrs) / (13300 - 11500)) * 760;
const Bar: React.FC<{ x: number; lo: number; hi: number; color: string; a: number; label: string; sub: string; big: string }> = ({ x, lo, hi, color, a, label, sub, big }) => {
  const t = useG(); const p = ramp(t, a, a + 1.4, Easing.out(Easing.cubic));
  const y1 = AY(hi), y2 = AY(lo);
  return <g opacity={ramp(t, a, a + 0.4)}>
    <rect x={x} y={y1} width={110} height={Math.max(8, (y2 - y1) * p)} rx={8} fill={color} />
    <rect x={x - 14} y={y1 - 6} width={138} height={(y2 - y1) * p + 12} rx={14} fill={color} opacity={0.18} />
    <text x={x + 55} y={1290} fill={C.ink} fontFamily={HEAD} fontSize={36} textAnchor="middle">{label}</text>
    <text x={x + 55} y={1332} fill={C.dim} fontFamily={BODY} fontSize={26} textAnchor="middle">{sub}</text>
    <text x={x + 55} y={y1 - 28} fill={color} fontFamily={HEAD} fontSize={44} textAnchor="middle">{big}</text>
  </g>;
};
const S7: React.FC = () => {
  const t = useG();
  const pulse = 0.5 + 0.5 * Math.sin(t * 5);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 35%, #101823 0%, #05070a 80%)" }}>
      <Img src={staticFile("yotzin/craneo_negro.jpg")} style={{ position: "absolute", left: 120, top: 380 - ramp(t, 58, 82, Easing.linear) * 60, width: 840, opacity: 0.2 * win(t, 58.2, 69, 1, 1.5) }} />
      <AbsoluteFill style={{ opacity: win(t, 58.4, 62, 0.4, 0.8) }}>
        <svg width={W} height={H} style={{ position: "absolute" }}>
          {[0, 1, 2, 3].map((i) => <circle key={i} cx={540} cy={820} r={((t * 140 + i * 110) % 440)} fill="none" stroke={C.amber} strokeOpacity={0.5 * (1 - ((t * 140 + i * 110) % 440) / 440)} strokeWidth={3} />)}
        </svg>
      </AbsoluteFill>
      {/* 58–66: ¿cuándo vivió? */}
      <Txt x={0} y={740} w={W} head size={260} align="center" a={58.6} b={61.4} fi={0.5} rise={0} color={C.amber}>¿?</Txt>
      <Txt x={0} y={1010} w={W} head size={62} align="center" a={59.2} b={61.6} fi={0.5}>¿Cuándo vivió?</Txt>
      <Txt x={0} y={560} w={W} size={42} color={C.amber} align="center" a={62.2} b={67.9} ls={6} fi={0.5}>NOVIEMBRE · 2026</Txt>
      <Txt x={0} y={640} w={W} head size={92} align="center" a={62.4} b={64.1} fi={0.5}>2026</Txt>
      <Txt x={60} y={760} w={960} head size={84} align="center" a={64.2} b={67.9} fi={0.6}>INAH presenta nuevos resultados</Txt>
      <Txt x={0} y={960} w={W} size={38} color={C.dim} align="center" a={66.0} b={67.9} fi={0.6}>fechamiento con colágeno endógeno</Txt>
      {/* 66–70: muestra → dos laboratorios */}
      <AbsoluteFill style={{ opacity: win(t, 67.2, 70.0, 0.5, 0.6) }}>
        <svg width={W} height={H} style={{ position: "absolute" }}>
          <path d="M440,440 q40,-50 110,-20 q70,-30 100,30 q-10,60 -80,70 q-60,40 -120,0 q-40,-30 -10,-80z" fill="#d7c9a8" opacity={0.9} />
          {(() => { const p = ramp(t, 67.8, 69.0); return <g>
            <path d="M540,560 L330,900" stroke={C.amber} strokeWidth={3} strokeDasharray="6 12" opacity={p} /><path d="M540,560 L750,900" stroke={C.teal} strokeWidth={3} strokeDasharray="6 12" opacity={p} />
            <circle cx={330} cy={930} r={52 * p} fill="none" stroke={C.amber} strokeWidth={5} /><circle cx={750} cy={930} r={52 * p} fill="none" stroke={C.teal} strokeWidth={5} />
            <text x={330} y={1040} fill={C.ink} fontFamily={HEAD} fontSize={36} textAnchor="middle" opacity={p}>Bélgica</text><text x={750} y={1040} fill={C.ink} fontFamily={HEAD} fontSize={36} textAnchor="middle" opacity={p}>EE. UU.</text></g>; })()}
        </svg>
        <Txt x={60} y={640} w={960} size={38} color={C.ink} align="center" a={67.6} b={70.0} fi={0.5}>una muestra de hueso, dos laboratorios</Txt>
      </AbsoluteFill>
      {/* 68–82: laboratorios */}
      <AbsoluteFill style={{ opacity: win(t, 68.6, 82.3, 0.7, 0.7) }}>
        <svg width={W} height={H} style={{ position: "absolute" }}>
          <line x1={210} y1={AY(13300)} x2={210} y2={AY(11500)} stroke={C.ink} strokeOpacity={0.4} strokeWidth={2} />
          {[13000, 12500, 12000, 11500].map((v) => <g key={v}><line x1={198} x2={222} y1={AY(v)} y2={AY(v)} stroke={C.ink} strokeOpacity={0.6} strokeWidth={2} />
            <text x={186} y={AY(v) + 9} fill={C.dim} fontFamily={BODY} fontSize={27} textAnchor="end">{v.toLocaleString("es-MX")}</text></g>)}
          <Bar x={330} lo={12987} hi={13087} color={C.amber} a={69.2} label="Bélgica" sub="Univ. de Lieja" big="≈13 000" />
          <Bar x={560} lo={11700} hi={12050} color={C.teal} a={74.0} label="EE. UU." sub="Univ. de Georgia" big="≈12 000" />
          {(() => { const p = ramp(t, 79.9, 81.6); const y1 = AY(13156), y2 = AY(11700); return <g opacity={p}>
            <path d={`M800,${y1} L830,${y1} L830,${y2} L800,${y2}`} fill="none" stroke="#fff4dc" strokeWidth={4} strokeDasharray={1200} strokeDashoffset={1200 * (1 - p)} />
            <circle cx={830} cy={(y1 + y2) / 2} r={7 + 4 * pulse} fill="#fff4dc" /></g>; })()}
        </svg>
        <Txt x={70} y={360} w={900} size={30} color={C.dim} a={69} b={82} fi={0.6}>años antes del presente (calibrados)</Txt>
        <Txt x={680} y={AY(12430) - 60} w={300} head size={40} a={80.4} b={82.2} fi={0.6} color="#fff4dc">13 156 – 11 700</Txt>
        <Txt x={680} y={AY(12430) - 10} w={300} size={28} a={80.9} b={82.2} fi={0.6} color={C.dim}>rango combinado</Txt>
        <Txt x={70} y={1400} w={940} size={38} color={C.ink} a={81.0} b={82.2} fi={0.6}>Entre los más antiguos de la cuenca de México</Txt>
      </AbsoluteFill>
      <Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 9: mamuts · paisaje conceptual (Flow B) ---------- */
const S9: React.FC = () => {
  const t = useG();
  return (
    <AbsoluteFill style={{ background: "#05070a" }}>
      <AbsoluteFill style={{ opacity: win(t, 82.2, 91.2, 0.9, 0.9) }}>
        <OffthreadVideo src={staticFile("yotzin/flow_B.mp4")} muted playbackRate={0.88} style={{ width: W, height: H, objectFit: "cover", transform: `scale(${1.03 + ramp(t, 82.2, 91.2, Easing.linear) * 0.05})` }} />
        <AbsoluteFill style={{ background: "linear-gradient(180deg, rgba(0,0,0,.5) 0%, rgba(0,0,0,0) 25%, rgba(0,0,0,0) 55%, rgba(0,0,0,.85) 100%)" }} />
      </AbsoluteFill>
      <Tag a={82.6} b={91}>Recreación · paisaje conceptual</Tag>
      <Txt x={70} y={1090} w={900} head size={64} a={86.0} b={91} fi={0.6}>Una época con mamuts</Txt>
      <Txt x={70} y={1200} w={900} size={34} color={C.ink} a={88.0} b={91} fi={0.7}>En Santa Lucía se han registrado restos de más de 700 mamuts</Txt>
      <Txt x={70} y={1340} w={900} size={26} color={C.dim} a={88.6} b={91} fi={0.7}>Fuente: arqueólogo Rubén Manzanilla, INAH</Txt>
      <Vignette k={0.55} /><Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 10: linaje y migraciones (mapa conceptual) ---------- */
const NODES = [[180, 520], [330, 640], [250, 820], [470, 760], [640, 700], [820, 640], [720, 880], [560, 960], [380, 1000], [860, 820], [150, 1010], [940, 980]];
const S10: React.FC = () => {
  const t = useG(); const f = useCurrentFrame();
  const net = ramp(t, 104.2, 107.8);
  const heli = ramp(t, 102.4, 104.6);
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 46%, #0f1a22 0%, #05070a 80%)" }}>
      <Img src={staticFile("yotzin/craneo_negro.jpg")} style={{ position: "absolute", left: 90, top: 330 - ramp(t, 91.5, 108, Easing.linear) * 40, width: 900, opacity: 0.42 * win(t, 91.6, 102.4, 1, 1.5) }} />
      <svg width={W} height={H} style={{ position: "absolute" }}>
        {Array.from({ length: 14 }).map((_, i) => <path key={i} d={`M-40,${360 + i * 90} C 220,${300 + i * 86 + Math.sin(i) * 60} 560,${430 + i * 88 - Math.cos(i * 1.7) * 70} 1120,${340 + i * 90}`} fill="none" stroke={C.teal} strokeOpacity={0.09} strokeWidth={1.4} />)}
        <g opacity={win(t, 102.2, 108.2, 0.7, 0.7)}>
          {NODES.map(([x, y], i) => NODES.slice(i + 1).filter((_, j) => (i + j) % 3 === 0).map(([x2, y2], j) => {
            const target = [560, 1180]; return null;
          }))}
          {NODES.map(([x, y], i) => {
            const tx = 560, ty = 1250; const p = clamp(net * 1.6 - i * 0.07);
            const cx = x + (tx - x) * 0.35 + (i % 2 ? 60 : -60), cy = y + (ty - y) * 0.45;
            return <g key={i}>
              <path d={`M${x},${y} Q${cx},${cy} ${tx},${ty}`} fill="none" stroke={C.amber} strokeWidth={2.4} strokeDasharray="3 14" strokeLinecap="round" strokeDashoffset={-f * 0.8} opacity={0.75 * p} pathLength={1} />
              <circle cx={x} cy={y} r={7} fill="#fff4dc" opacity={0.4 + 0.5 * p} />
            </g>;
          })}
          <circle cx={560} cy={1250} r={20 + 6 * Math.sin(t * 4)} fill={C.ember} opacity={0.9 * net} />
          <circle cx={560} cy={1250} r={70} fill={C.ember} opacity={0.18 * net} />
        </g>
        {/* hélice */}
        <g opacity={win(t, 102.4, 105.4, 0.6, 0.8)}>
          {Array.from({ length: 24 }).map((_, i) => { const y = 430 + i * 24; const ph = i * 0.5 + t * 2.4; const x1 = 540 + Math.sin(ph) * 120 * heli, x2 = 540 - Math.sin(ph) * 120 * heli;
            return <g key={i}><line x1={x1} y1={y} x2={x2} y2={y} stroke="#fff" strokeOpacity={0.18} strokeWidth={2} /><circle cx={x1} cy={y} r={6} fill={C.amber} opacity={0.55 + 0.4 * Math.cos(ph)} /><circle cx={x2} cy={y} r={6} fill={C.teal} opacity={0.55 - 0.4 * Math.cos(ph)} /></g>; })}
        </g>
      </svg>
      {/* texto */}
      <Txt x={0} y={1180} w={W} head size={120} align="center" a={92.3} b={94.4} fi={0.5}>13 000 años</Txt>
      <Txt x={0} y={1330} w={W} size={42} color={C.dim} align="center" a={93.0} b={94.4} fi={0.5}>…no es lo más importante</Txt>
      <Txt x={0} y={1130} w={W} head size={190} align="center" a={94.4} b={96.6} fi={0.5} color={C.amber}>¿Linaje?</Txt>
      {/* comparación de cráneos */}
      <AbsoluteFill style={{ opacity: win(t, 96.5, 102.0, 0.6, 0.6) }}>
        <svg width={W} height={H} style={{ position: "absolute" }}>
          <Ellipse cx={310} cy={1080} rx={120} ry={120} color={C.teal} label="Otros restos" sub="de la región" a={97.5} />
          <Ellipse cx={770} cy={1080} rx={88} ry={160} color={C.amber} label="Yotzin" sub="cráneo alargado" a={98.4} />
        </svg>
        <Txt x={70} y={640} w={940} head size={72} a={96.6} b={102.0} fi={0.5}>Un cráneo distinto al de otros restos antiguos de la región</Txt>
      </AbsoluteFill>
      <Txt x={70} y={1480 - 140} w={940} head size={50} a={102.6} b={108.0} fi={0.6}>Material genético: por estudiar</Txt>
      <Txt x={70} y={1480 - 60} w={940} size={28} color={C.dim} a={105.7} b={108.0} fi={0.6}>Mapa conceptual · no muestra rutas confirmadas</Txt>
      <Vignette /><Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 11: de vuelta al México actual ---------- */
const S11: React.FC = () => {
  const t = useG();
  const up = ramp(t, 112.8, 116.4, Easing.inOut(Easing.cubic));
  const dawn = ramp(t, 113.0, 117.0);
  const sink = 1 - ramp(t, 109.0, 109.9);
  return (
    <AbsoluteFill style={{ background: "#06080c" }}>
      <AbsoluteFill style={{ opacity: ramp(t, 112.6, 114.4) }}>
        <Landscape dawn={0.15 + 0.75 * dawn} push={1 - up * 0.5} lights={ramp(t, 114.5, 118.0)} />
      </AbsoluteFill>
      <AbsoluteFill style={{ opacity: 1 - ramp(t, 112.4, 113.8) }}>
        <div style={{ position: "absolute", left: 0, top: 0, width: W, height: H, background: "linear-gradient(#1c130c,#2a2018 50%,#120d09)", transform: `translateY(${up * 1200}px)` }}>
          {Array.from({ length: 50 }).map((_, k) => <div key={k} style={{ position: "absolute", left: rnd(k) * W, top: rnd(k + 9) * H, width: 3 + rnd(k) * 9, height: 3 + rnd(k + 1) * 5, background: "rgba(0,0,0,.4)", borderRadius: 3 }} />)}
          <div style={{ position: "absolute", left: 90, top: 760 + sink * 0, width: 900, height: 369, borderRadius: 14, background: "#ddd6c6", overflow: "hidden", opacity: 0.92, boxShadow: "0 0 120px rgba(255,170,90,.25)" }}>
            <Img src={staticFile("yotzin/esqueleto.jpg")} style={{ position: "absolute", left: 0, top: 55, width: 900 }} />
          </div>
        </div>
      </AbsoluteFill>
      <Txt x={70} y={400} w={940} head size={62} a={109.3} b={112.6} fi={0.7}>Miles de años bajo la Tierra</Txt>
      <Txt x={70} y={1060} w={940} head size={96} a={115.6} b={119.2} fi={0.7} color="#fff4dc">De dónde venimos</Txt>
      <Txt x={70} y={1200} w={940} size={38} color={C.ink} a={116.9} b={119.2} fi={0.7}>Los secretos que esconde la historia de México</Txt>
      <Credit a={109.4} b={112.4}>Fotografía: INAH · Proyecto de Salvamento Arqueológico Tren Querétaro-Irapuato</Credit>
      <Vignette k={0.55} /><Grain />
    </AbsoluteFill>
  );
};

/* ---------- ESCENA 12: cierre ---------- */
const S12: React.FC = () => {
  const t = useG(); const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 46%, #14100c 0%, #05070a 75%)" }}>
      {Array.from({ length: 70 }).map((_, i) => <div key={i} style={{ position: "absolute", left: rnd(i) * W, top: rnd(i + 20) * H, width: 3, height: 3, borderRadius: 3, background: C.amber, opacity: 0.2 + 0.5 * Math.abs(Math.sin(f * 0.03 + i)) }} />)}
      <Txt x={0} y={770} w={W} head size={60} align="center" a={119.8} b={125.2} fi={0.8} color={C.ink}>Toda historia tiene</Txt>
      <Txt x={0} y={850} w={W} head size={84} align="center" a={120.6} b={125.2} fi={0.8} color={C.amber}>algo oculto.</Txt>
      <Txt x={0} y={1080} w={W} head size={92} align="center" ls={12} a={123.3} b={125.2} fi={0.4} color="#fff4dc">ARCHIVO NEXO</Txt>
      <Grain />
    </AbsoluteFill>
  );
};

export const YotzinFilm: React.FC = () => (
  <AbsoluteFill style={{ background: C.bg }}>
    <Fonts />
    <Scene a={0} b={10.6} fi={0.01} fo={0.5}><S1 /></Scene>
    <Scene a={10.2} b={16.7} fi={0.5} fo={0.5}><S2 /></Scene>
    <Scene a={16.2} b={29.6} fi={0.5} fo={0.4}><S3 /></Scene>
    <Scene a={29.2} b={42.0} fi={0.4} fo={0.2}><S4 /></Scene>
    <Scene a={41.8} b={48.0} fi={0.2} fo={0.3}><S5 /></Scene>
    <Scene a={47.6} b={58.6} fi={0.3} fo={0.5}><S6 /></Scene>
    <Scene a={58.2} b={82.7} fi={0.5} fo={0.5}><S7 /></Scene>
    <Scene a={82.2} b={91.9} fi={0.5} fo={0.5}><S9 /></Scene>
    <Scene a={91.5} b={108.6} fi={0.5} fo={0.5}><S10 /></Scene>
    <Scene a={108.1} b={119.8} fi={0.5} fo={0.5}><S11 /></Scene>
    <Scene a={119.2} b={125.0} fi={0.5} fo={0.01}><S12 /></Scene>
  </AbsoluteFill>
);

export const YotzinCover: React.FC = () => (
  <AbsoluteFill style={{ background: "#05070a" }}>
    <Fonts />
    <Img src={staticFile("yotzin/craneo_color.jpg")} style={{ position: "absolute", left: 0, top: 380, width: 1080 }} />
    <AbsoluteFill style={{ background: "linear-gradient(180deg,#05070a 0%, #05070a 21%, rgba(5,7,10,.55) 34%, rgba(5,7,10,0) 48%, rgba(5,7,10,0) 74%, #05070a 93%)" }} />
    <Vignette k={0.55} />
    <div style={{ position: "absolute", top: 190, width: W, textAlign: "center", color: C.amber, fontFamily: BODY, fontSize: 30, letterSpacing: 11 }}>ARCHIVO NEXO</div>
    <div style={{ position: "absolute", top: 270, width: W, textAlign: "center", color: "#fff4dc", fontFamily: HEAD, fontSize: 196, letterSpacing: 8, textShadow: "0 4px 40px rgba(0,0,0,.8)" }}>YOTZIN</div>
    <div style={{ position: "absolute", top: 520, width: W, textAlign: "center", color: C.ink, fontFamily: HEAD, fontSize: 58 }}>El hombre de hace 13 000 años</div>
    <div style={{ position: "absolute", top: 1560, width: W, textAlign: "center", color: C.ink, fontFamily: BODY, fontSize: 40 }}>Toda historia tiene algo oculto.</div>
    <div style={{ position: "absolute", top: 1640, left: 70, color: C.dim, fontFamily: BODY, fontSize: 24 }}>Fotografía: INAH / Secretaría de Cultura</div>
  </AbsoluteFill>
);
