import React from "react";
import {
  AbsoluteFill, Composition, Easing, Img, OffthreadVideo, interpolate,
  registerRoot, staticFile, useCurrentFrame, getInputProps,
} from "remotion";
import { geoOrthographic, geoPath, geoGraticule10, geoCircle, geoInterpolate, geoEqualEarth } from "d3-geo";
import { feature } from "topojson-client";
// @ts-ignore
import landTopo from "../../public/mh370/land-50m.json";
// @ts-ignore
import countriesTopo from "../../public/mh370/countries-50m.json";

const FLAGS: any = getInputProps() || {};
const FPS = 30;
const DUR = 3578; // 119.267 s: cubre el MP3 (119.249 s); el mux recorta a la duración exacta
const W = 1080, H = 1920;
const ACC = "#F2A65A", INK = "#EAF1F6", DIM = "#8EA3B3", RED = "#E5645A", BG = "#04070d";

const FONT = `
@font-face{font-family:'Manrope';src:url(${staticFile("mh370/manrope-latin-700-normal.woff2")}) format('woff2');font-weight:700}
@font-face{font-family:'Inter';src:url(${staticFile("mh370/Inter-Regular.otf")});font-weight:400}
`;
const HEAD: React.CSSProperties = { fontFamily: "Manrope, sans-serif", fontWeight: 700, color: INK, textTransform: "uppercase" };
const BODY: React.CSSProperties = { fontFamily: "Inter, sans-serif", fontWeight: 400, color: INK };

const E = Easing.bezier(0.22, 0.61, 0.36, 1);
const ramp = (t: number, a: number, b: number) =>
  interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: E });
const lin = (t: number, a: number, b: number) =>
  interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
const win = (t: number, a: number, b: number, f = 0.5) => ramp(t, a, a + f) * (1 - ramp(t, b - f, b));

// ---------- geografía ----------
const land: any = feature(landTopo, landTopo.objects.land);
const cuba: any = (feature(countriesTopo, countriesTopo.objects.countries) as any).features.find((f: any) => f.properties.name === "Cuba");
const GRAT = geoGraticule10();
const KL: [number, number] = [101.69, 3.14], BJ: [number, number] = [116.41, 39.9], IGARI: [number, number] = [103.58, 6.93];
const SAT: [number, number] = [64.5, 0], REU: [number, number] = [55.53, -21.12], SIO: [number, number] = [96, -33];

// cámara: [t, lon, lat, k, cy]
const KF: number[][] = [
  [0, 70, -5, 380, 1040], [7.3, 70, -5, 400, 1040], [12, 82, -2, 450, 1040], [15.0, 88, 12, 520, 1130],
  [17.2, 108, 21.5, 950, 1130], [24.8, 108, 21.5, 960, 1130], [28.6, 86, -2, 580, 1060],
  [33, 80, -8, 620, 1060], [36.2, 90, -26, 900, 1000], [41.2, 96, -33, 1500, 1050],
  [44.4, 96, -33, 1550, 1050], [47.0, 46, -20, 1050, 1000], [51.4, 46, -20, 1080, 1000],
  [57.0, 70, -25, 600, 1060], [62.5, 84, -28, 520, 1060], [75, 84, -28, 520, 1060], [99.5, 90, -30, 560, 1050],
  [106.9, 96, -33, 1400, 1050], [113.6, 82, -22, 500, 1040], [119.3, 82, -22, 470, 1040],
];
function cam(t: number) {
  let i = 0;
  while (i < KF.length - 2 && t > KF[i + 1][0]) i++;
  const a = KF[i], b = KF[i + 1];
  const p = ramp(t, a[0], b[0]);
  const l = (x: number, y: number) => x + (y - x) * p;
  return { lon: l(a[1], b[1]), lat: l(a[2], b[2]), k: Math.exp(l(Math.log(a[3]), Math.log(b[3]))), cy: l(a[4], b[4]) };
}

const Globe: React.FC<{ t: number; op: number }> = ({ t, op }) => {
  const c = cam(t);
  const proj = geoOrthographic().rotate([-c.lon, -c.lat, 0]).scale(c.k).translate([540, c.cy]).clipAngle(90).precision(0.6);
  const path = geoPath(proj);
  const P = (p: [number, number]) => proj(p) as [number, number] | null;
  const seg = (a: [number, number], b: [number, number], f: number): any => {
    const it = geoInterpolate(a, b); const pts = []; const n = 40;
    for (let i = 0; i <= n; i++) pts.push(it((i / n) * f));
    return { type: "LineString", coordinates: pts };
  };
  // vuelo
  const flyP = 0.105 * lin(t, 17.6, 20.9); // KL -> IGARI (fracción de la ruta KL-PEK)
  const planned = ramp(t, 16.4, 19.0);
  const vanish = ramp(t, 20.9, 21.8);
  const pl = P(geoInterpolate(KL, BJ)(flyP));
  const klp = P(KL), bjp = P(BJ), igp = P(IGARI);
  // anillos satélite
  const rings = [];
  for (let i = 0; i < 5; i++) {
    const t0 = 29.1 + i * 1.35; const r = lin(t, t0, t0 + 3.4);
    if (r > 0 && r < 1) rings.push({ r: 8 + r * 38, o: (1 - r) * 0.9 });
  }
  const satOn = ramp(t, 28.8, 29.6) * (1 - ramp(t, 36.0, 37.0));
  const sp = P(SAT);
  const ring = (rad: number) => path(geoCircle().center(SAT).radius(rad).precision(2)() as any) || "";
  // zona de búsqueda aprox.
  const zone = path(geoCircle().center(SIO).radius(6.2).precision(2)() as any) || "";
  const zoneOn = ramp(t, 41.0, 42.0) * (1 - ramp(t, 44.0, 45.0)) + ramp(t, 106.9, 108) ;
  const rp = P(REU);
  const pins: { n: string; p: [number, number]; main?: boolean }[] = [
    { n: "RÉUNION", p: REU, main: true },
  ];
  const pulse = (t * 0.8) % 1;
  return (
    <AbsoluteFill style={{ opacity: op }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <radialGradient id="oc" cx="50%" cy="42%" r="60%">
            <stop offset="0" stopColor="#0f2a42" /><stop offset="1" stopColor="#050c16" />
          </radialGradient>
          <filter id="gl"><feGaussianBlur stdDeviation="14" /></filter>
        </defs>
        <circle cx={540} cy={c.cy} r={c.k + 14} fill="#1b4a6b" opacity={0.35} filter="url(#gl)" />
        <circle cx={540} cy={c.cy} r={c.k} fill="url(#oc)" />
        <path d={path(GRAT as any) || ""} fill="none" stroke="#6fa3c4" strokeOpacity={0.13} strokeWidth={1} />
        {!FLAGS.noLand && <path d={path(land as any) || ""} fill="#17232f" stroke="#5d7f96" strokeOpacity={0.75} strokeWidth={1.1} />}
        <circle cx={540} cy={c.cy} r={c.k} fill="none" stroke="#9cc9e3" strokeOpacity={0.3} strokeWidth={2} />
        {/* ruta planificada KL-Pekín */}
        <g opacity={1 - ramp(t, 24.6, 25.4)}>
        {planned > 0 && (
          <path d={path(seg(KL, BJ, planned)) || ""} fill="none" stroke={INK} strokeOpacity={0.55} strokeWidth={3} strokeDasharray="2 10" strokeLinecap="round" />
        )}
        {planned > 0 && klp && <g><circle cx={klp[0]} cy={klp[1]} r={9} fill={ACC} /><text x={klp[0] + 22} y={klp[1] + 8} {...lab()}>KUALA LUMPUR</text></g>}
        {planned > 0.6 && bjp && <g><circle cx={bjp[0]} cy={bjp[1]} r={9} fill={ACC} /><text x={bjp[0] - 22} y={bjp[1] + 8} textAnchor="end" {...lab()}>PEKÍN</text></g>}
        {t > 17.6 && flyP > 0 && (
          <path d={path(seg(KL, BJ, flyP)) || ""} fill="none" stroke={ACC} strokeWidth={5} strokeLinecap="round" opacity={1 - vanish * 0.0} />
        )}
        {pl && t > 17.6 && t < 22.2 && (
          <g opacity={1 - vanish}>
            <circle cx={pl[0]} cy={pl[1]} r={9} fill="#fff" />
            <circle cx={pl[0]} cy={pl[1]} r={9 + 26 * pulse} fill="none" stroke="#fff" strokeOpacity={1 - pulse} strokeWidth={3} />
          </g>
        )}
        {igp && t > 21 && t < 25.4 && (
          <g opacity={ramp(t, 21.0, 21.8) * (1 - ramp(t, 24.6, 25.4))}>
            <circle cx={igp[0]} cy={igp[1]} r={13} fill="none" stroke={RED} strokeWidth={4} />
            <line x1={igp[0] + 14} y1={igp[1]} x2={igp[0] + 80} y2={igp[1]} stroke={RED} strokeWidth={2} />
            <text x={igp[0] + 90} y={igp[1] - 6} {...lab(RED)}>ÚLTIMO CONTACTO</text>
            <text x={igp[0] + 90} y={igp[1] + 22} {...lab(RED)}>CON RADAR CIVIL</text>
          </g>
        )}
        </g>
        {/* satélite */}
        {satOn > 0 && (
          <g opacity={satOn}>
            {rings.map((q, i) => <path key={i} d={ring(q.r)} fill="none" stroke="#7fd0ff" strokeOpacity={q.o} strokeWidth={3} />)}
            {sp && <g><circle cx={sp[0]} cy={sp[1]} r={9} fill="#7fd0ff" /><text x={sp[0] + 20} y={sp[1] - 14} {...lab("#7fd0ff")}>SATÉLITE</text></g>}
          </g>
        )}
        {/* zona de búsqueda (aprox.) */}
        {zoneOn > 0 && (
          <g opacity={Math.min(1, zoneOn)}>
            <path d={zone} fill={ACC} fillOpacity={0.1 + 0.07 * Math.sin(t * 3)} stroke={ACC} strokeWidth={3} strokeDasharray="14 10" />
          </g>
        )}
        {/* hallazgos de restos (2015–2016): puntos aproximados por región */}
        {t > 44.6 && t < 57 && [
          { n: "RÉUNION", p: REU, a: 44.9, main: true, side: -1, dy: 48 },
          { n: "MAURICIO", p: [57.5, -20.3] as [number, number], a: 46.4, side: 1, dy: -6 },
          { n: "MADAGASCAR", p: [49.4, -16.6] as [number, number], a: 47.2 },
          { n: "MOZAMBIQUE", p: [35.4, -18.0] as [number, number], a: 47.9 },
          { n: "TANZANIA", p: [39.7, -7.9] as [number, number], a: 48.5 },
          { n: "SUDÁFRICA", p: [22.1, -34.2] as [number, number], a: 49.0, side: 1, dy: 8 },
        ].map((q: any, i) => {
          const pp = P(q.p); if (!pp) return null;
          const o = ramp(t, q.a, q.a + 0.5) * (1 - ramp(t, 55.5, 56.5));
          const hi = q.main ? 1 + 0.5 * ramp(t, 49.3, 50.2) : 1;
          const ph = ((t - q.a) * 0.9) % 1;
          return (
            <g key={i} opacity={o}>
              <circle cx={pp[0]} cy={pp[1]} r={(q.main ? 13 : 9) * hi} fill={q.main ? ACC : "#ffd9a8"} />
              <circle cx={pp[0]} cy={pp[1]} r={14 + 50 * ph} fill="none" stroke={ACC} strokeOpacity={(1 - ph) * 0.9} strokeWidth={3} />
              <text x={pp[0] + 22 * (q.side ?? (q.p[0] > 50 ? 1 : -1))} y={pp[1] + (q.dy ?? 8)} textAnchor={(q.side ?? (q.p[0] > 50 ? 1 : -1)) > 0 ? "start" : "end"} {...lab(q.main ? ACC : INK)} fontSize={q.main ? 34 : 24}>{q.n}</text>
            </g>
          );
        })}
        {/* atmósfera y viñeta */}
        <circle cx={540} cy={c.cy} r={c.k} fill="url(#oc)" opacity={0} />
      </svg>
    </AbsoluteFill>
  );
};
function lab(fill = INK): any {
  return { fill, fontFamily: "Manrope", fontWeight: 700, fontSize: 30, letterSpacing: 3 };
}

// ---------- textos ----------
const Kicker: React.FC<{ t: number; a: number; b: number; children: React.ReactNode; y?: number }> = ({ t, a, b, children, y = 170 }) => (
  <div style={{ position: "absolute", left: 60, width: 900, top: y, textAlign: "center", opacity: win(t, a, b, 0.5), transform: `translateY(${(1 - ramp(t, a, a + 0.6)) * 18}px)`, ...HEAD, fontSize: 30, letterSpacing: 8, color: ACC }}>{children}</div>
);
const Big: React.FC<{ t: number; a: number; b: number; size?: number; y?: number; children: React.ReactNode; color?: string }> = ({ t, a, b, size = 150, y = 225, children, color = INK }) => (
  <div style={{ position: "absolute", left: 40, width: 1000, top: y, textAlign: "center", opacity: win(t, a, b, 0.55), transform: `translateY(${(1 - ramp(t, a, a + 0.7)) * 30}px) scale(${0.96 + 0.04 * ramp(t, a, a + 0.9)})`, ...HEAD, fontSize: size, lineHeight: 1.0, letterSpacing: size > 100 ? 2 : 4, color, textShadow: "0 6px 30px rgba(0,0,0,.65)" }}>{children}</div>
);
const Note: React.FC<{ t: number; a: number; b: number; y: number; children: React.ReactNode; size?: number; color?: string }> = ({ t, a, b, y, children, size = 34, color = INK }) => (
  <div style={{ position: "absolute", left: 90, width: 800, top: y, textAlign: "center", opacity: win(t, a, b, 0.5), ...BODY, fontSize: size, lineHeight: 1.3, color, textShadow: "0 3px 18px rgba(0,0,0,.8)" }}>{children}</div>
);

// ---------- tarjetas de foto ----------
const Photo: React.FC<{ t: number; a: number; b: number; src: string; y: number; h: number; credit: string; cap?: string; pos?: string; zoom?: number }> = ({ t, a, b, src, y, h, credit, cap, pos = "50% 50%", zoom = 0.06 }) => {
  const o = win(t, a, b, 0.5); const p = lin(t, a, b);
  if (t < a - 0.05 || t > b + 0.05 || FLAGS.noPhoto) return null;
  return (
    <div style={{ position: "absolute", left: 80, top: y + (1 - ramp(t, a, a + 0.7)) * 40, width: 920, height: h, opacity: o, borderRadius: 26, overflow: "hidden", boxShadow: FLAGS.noShadow ? undefined : "0 24px 70px rgba(0,0,0,.7)", border: "2px solid rgba(255,255,255,.14)" }}>
      <Img src={staticFile("mh370/" + src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: pos, transform: `scale(${1 + zoom * p})` }} />
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 0, padding: "46px 26px 16px", background: "linear-gradient(transparent,rgba(0,0,0,.82))" }}>
        {cap && <div style={{ ...HEAD, fontSize: 30, letterSpacing: 3 }}>{cap}</div>}
        <div style={{ ...BODY, fontSize: 21, color: DIM, marginTop: 4 }}>{credit}</div>
      </div>
    </div>
  );
};

const Vignette: React.FC = () => (
  <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 45%, rgba(0,0,0,.72) 100%)", pointerEvents: "none" }} />
);

// ---------- escena principal ----------
const MH370: React.FC = () => {
  const f = useCurrentFrame(); const t = f / FPS;
  const globeOp = ramp(t, 7.0, 8.4) * (1 - ramp(t, 74.4, 75.2)) + ramp(t, 106.4, 107.0) * (1 - ramp(t, 83.0, 83.01));
  // clip B 74.9–82.83 ; globo reaparece a 83.0 (fondo de los 70 M) y se mantiene
  const g2 = t >= 83.0 ? 1 : 0;
  const gOp = t < 74.4 ? ramp(t, 7.0, 8.4) : t < 83.0 ? 0 : t < 100 ? 0.22 * ramp(t, 83.0, 84.0) : t < 106.4 ? 0.38 * ramp(t, 99.5, 101.0) : 0.38 + 0.62 * ramp(t, 106.4, 107.0);
  void globeOp; void g2;
  const dim = t < 15 ? 0.55 : t > 68 && t < 75.5 ? 0.35 : 1;

  // contador 239
  const n239 = Math.round(239 * ramp(t, 24.9, 26.2));
  // puntos memorial
  const dots = [];
  for (let i = 0; i < 239; i++) {
    const col = i % 20, row = Math.floor(i / 20);
    const tt = 101.9 + (i / 239) * 1.3;
    const o = ramp(t, tt, tt + 0.6);
    if (o > 0) dots.push(<circle key={i} cx={110 + col * 46.5} cy={560 + row * 52} r={12} fill="#ffe6bd" opacity={o * (0.65 + 0.35 * Math.sin(t * 2 + i))} />);
  }
  // pasos
  const steps = [
    { a: 88.4, n: "01", l: "ENCONTRAR" , s: "Los restos en el fondo" },
    { a: 91.5, n: "02", l: "IDENTIFICAR", s: "Qué se ha localizado" },
    { a: 94.4, n: "03", l: "RECUPERAR", s: "Evidencias del vuelo" },
    { a: 96.9, n: "04", l: "EXPLICAR", s: "Qué ocurrió realmente" },
  ];

  return (
    <AbsoluteFill style={{ background: BG }}>
      <style>{FONT}</style>

      {/* fondo: barrido sonar durante pasos y 70M */}
      {t > 81.8 && t < 99.7 && <Sonar t={t} op={ramp(t, 81.8, 83.4) * (1 - ramp(t, 98.8, 99.6))} />}
      <Globe t={t} op={gOp * dim} />

      {/* CLIP A: avión (recreación) */}
      {t < 8.6 && (
        <AbsoluteFill style={{ opacity: 1 - ramp(t, 7.1, 8.5) }}>
          <OffthreadVideo src={staticFile("mh370/clip_avion_noche.mp4")} muted style={{ width: W, height: H, objectFit: "cover" }} />
          <AbsoluteFill style={{ background: "linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,0) 28%,rgba(0,0,0,0) 62%,rgba(0,0,0,.7))" }} />
        </AbsoluteFill>
      )}
      <Kicker t={t} a={0.3} b={7.2}>ARCHIVO NEXO · ALERTA GLOBAL 002</Kicker>
      <Big t={t} a={1.0} b={7.2} size={210} y={1190}>MH370</Big>
      <Note t={t} a={3.2} b={7.0} y={1420} size={32} color={DIM}>12 AÑOS DESPUÉS</Note>
      <Tag t={t} a={0.4} b={3.4}>Recreación</Tag>

      {/* FECHA 4 DIC 2026 */}
      <Kicker t={t} a={7.3} b={15.2}>LA NOTICIA</Kicker>
      <Big t={t} a={7.5} b={15.2} size={190}>4 DIC<br />2026</Big>
      <Note t={t} a={10.3} b={15.2} y={760} size={36}>Las familias de los pasajeros recibieron una noticia</Note>
      <Ping t={t} a={12.2} b={15.0} />

      {/* 8 MAR 2014 */}
      <Kicker t={t} a={15.5} b={25.3}>VUELO MH370 · KUALA LUMPUR → PEKÍN</Kicker>
      <Big t={t} a={15.7} b={25.3} size={120} y={215}>8 MAR 2014</Big>
      <Photo t={t} a={15.7} b={18.6} src="u_takeoff_errera.jpg" y={380} h={420} credit="9M-MRO · Laurent Errera (edición: Soerfm) · CC BY-SA 2.0" cap="9M-MRO · BOEING 777-200ER" pos="50% 55%" />
      <Photo t={t} a={18.6} b={20.5} src="u_taxi_iemoto.jpg" y={380} h={420} credit="9M-MRO · Kentaro Iemoto · CC BY-SA 2.0" cap="MATRÍCULA 9M-MRO" pos="50% 50%" />
      <Photo t={t} a={20.5} b={22.3} src="u_takeoff_rowbotham.jpg" y={380} h={420} credit="9M-MRO · Paul Rowbotham · CC BY-SA 2.0" cap="MALAYSIA AIRLINES" pos="50% 40%" />
      <Note t={t} a={22.3} b={25.0} y={820} size={34}>Desapareció de las pantallas del control aéreo</Note>

      {/* 239 */}
      <Kicker t={t} a={25.3} b={29.0}>A BORDO</Kicker>
      <Big t={t} a={25.4} b={29.0} size={220} y={215}>{n239}</Big>
      <Note t={t} a={26.2} b={29.0} y={560} size={40} color={ACC}>PERSONAS</Note>

      {/* satélite */}
      <Kicker t={t} a={29.1} b={36.2}>COMUNICACIÓN POR SATÉLITE</Kicker>
      <Big t={t} a={29.5} b={36.2} size={96} y={225}>HABRÍA SEGUIDO<br />VOLANDO</Big>
      <Note t={t} a={33.0} b={36.2} y={1420} size={32}>Contactos automáticos con un satélite · rumbo exacto desconocido</Note>

      {/* región remota: mapa oficial ATSB */}
      <Kicker t={t} a={36.4} b={44.6}>LA BÚSQUEDA SUBMARINA</Kicker>
      <Photo t={t} a={36.5} b={41.0} src="m_atsb.jpg" y={440} h={760} credit="Mapa oficial de zonas de búsqueda · ATSB · CC BY 3.0" cap="OCÉANO ÍNDICO" pos="50% 62%" zoom={0.14} />
      <Big t={t} a={41.2} b={44.6} size={104} y={225}>OCÉANO<br />ÍNDICO</Big>
      <AreaCompare t={t} a={41.6} b={44.8} />

      {/* fragmentos / Reunión */}
      <Kicker t={t} a={44.9} b={51.6}>FRAGMENTOS EN LAS COSTAS</Kicker>
      <Big t={t} a={45.2} b={51.6} size={110} y={225}>ISLA DE<br />LA REUNIÓN</Big>
      <Note t={t} a={49.2} b={51.6} y={1420} size={34} color={ACC}>Un fragmento de ala · 2015</Note>
      <Photo t={t} a={51.6} b={56.0} src="p_p8.jpg" y={420} h={880} credit="Búsqueda aérea de restos, marzo 2014 · U.S. Navy · dominio público" cap="LA BÚSQUEDA AÉREA · 2014" pos="50% 40%" zoom={0.08} />

      {/* preguntas */}
      <Big t={t} a={57.0} b={59.9} size={110} y={260}>¿DÓNDE<br />ESTÁ EL<br />RESTO?</Big>
      <Big t={t} a={60.0} b={62.5} size={110} y={260} color={ACC}>¿QUÉ LO<br />PROVOCÓ?</Big>

      {/* Ocean Infinity */}
      <Kicker t={t} a={62.7} b={68.0}>EXPLORACIÓN MARÍTIMA</Kicker>
      <Big t={t} a={63.0} b={68.0} size={104} y={225}>OCEAN<br />INFINITY</Big>
      <Photo t={t} a={62.9} b={68.0} src="p_oi.jpg" y={640} h={640} credit="Flota de Ocean Infinity · Nolabob · CC BY-SA 4.0" cap="NUEVA OPORTUNIDAD" zoom={0.07} />

      {/* 6 de diciembre */}
      <Kicker t={t} a={68.1} b={75.4}>SEGÚN LAS FAMILIAS</Kicker>
      <Calendar t={t} a={73.9} b={75.4} pre={68.1} />

      {/* CLIP B AUV */}
      {t >= 74.9 && t < 83.4 && (
        <AbsoluteFill style={{ opacity: ramp(t, 74.9, 75.9) * (1 - ramp(t, 82.4, 83.4)) }}>
          <OffthreadVideo src={staticFile("mh370/clip_auv_fondo.mp4")} muted startFrom={0} style={{ width: W, height: H, objectFit: "cover" }} />
          <AbsoluteFill style={{ background: "linear-gradient(rgba(0,0,0,.6),rgba(0,0,0,0) 26%,rgba(0,0,0,0) 70%,rgba(0,0,0,.7))" }} />
        </AbsoluteFill>
      )}
      <Kicker t={t} a={75.6} b={82.6}>TECNOLOGÍA SUBMARINA</Kicker>
      <Big t={t} a={76.3} b={82.6} size={96} y={225}>MILES DE<br />METROS</Big>
      <Tag t={t} a={75.4} b={78.2}>Recreación</Tag>
      <DepthGauge t={t} a={79.2} b={82.8} />

      {/* 70 millones */}
      <Kicker t={t} a={83.3} b={88.4}>GOBIERNO DE MALASIA</Kicker>
      <Big t={t} a={83.5} b={88.4} size={150} y={420}>US$ 70<br />MILLONES</Big>
      <Note t={t} a={86.0} b={88.4} y={860} size={38} color={ACC}>Solo si se localizan los restos</Note>

      {/* pasos */}
      <Kicker t={t} a={88.6} b={99.4}>LOCALIZARLO NO BASTA</Kicker>
      {steps.map((s, i) => {
        const o = ramp(t, s.a, s.a + 0.7); const nxt = i < 3 ? steps[i + 1].a : 99.4;
        const active = t >= s.a && t < nxt; const fade = 1 - ramp(t, 99.0, 99.5);
        return (
          <div key={i} style={{ position: "absolute", left: 110, top: 400 + i * 200, width: 860, height: 150, opacity: o * fade, transform: `translateX(${(1 - o) * -60}px)`, display: "flex", alignItems: "center", gap: 36, borderLeft: `6px solid ${active ? ACC : "rgba(255,255,255,.22)"}`, paddingLeft: 36, background: active ? "rgba(242,166,90,.10)" : "rgba(255,255,255,.03)", borderRadius: 10 }}>
            <div style={{ ...HEAD, fontSize: 64, color: active ? ACC : DIM }}>{s.n}</div>
            <div><div style={{ ...HEAD, fontSize: 54, letterSpacing: 3 }}>{s.l}</div><div style={{ ...BODY, fontSize: 30, color: DIM, marginTop: 6 }}>{s.s}</div></div>
          </div>
        );
      })}
      <Note t={t} a={91.0} b={94.0} y={1250} size={36} color={ACC}>«Sería solamente el comienzo»</Note>

      {/* memorial */}
      <Big t={t} a={99.6} b={106.9} size={170} y={215}>12 AÑOS</Big>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: 1 - ramp(t, 106.3, 106.9) }}>{dots}</svg>
      <Note t={t} a={102.0} b={106.6} y={1240} size={46}>239 PERSONAS</Note>
      <Note t={t} a={104.4} b={106.7} y={1330} size={34} color={DIM}>Familias que todavía esperan respuestas</Note>

      {/* pregunta final */}
      <Kicker t={t} a={107.0} b={113.4}>LA PREGUNTA</Kicker>
      <Big t={t} a={106.95} b={113.4} size={76} y={220}>¿PODRÍA SER ESTA<br />LA EXPEDICIÓN<br />QUE RESUELVA<br />EL MISTERIO?</Big>

      {/* cierre */}
      <EndCard t={t} />

      <Vignette />
    </AbsoluteFill>
  );
};

const Tag: React.FC<{ t: number; a: number; b: number; children: React.ReactNode }> = ({ t, a, b, children }) => (
  <div style={{ position: "absolute", left: 70, bottom: 420, opacity: win(t, a, b, 0.4), ...BODY, fontSize: 26, letterSpacing: 4, textTransform: "uppercase", color: "rgba(255,255,255,.8)", border: "1.5px solid rgba(255,255,255,.45)", padding: "6px 16px", borderRadius: 6, background: "rgba(0,0,0,.35)" }}>{children}</div>
);

const Ping: React.FC<{ t: number; a: number; b: number }> = ({ t, a, b }) => {
  const o = win(t, a, b, 0.6);
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: o }}>
      {[0, 1, 2].map((i) => { const p = ((t * 0.6) + i / 3) % 1; return <circle key={i} cx={540} cy={1180} r={30 + p * 320} fill="none" stroke={ACC} strokeOpacity={(1 - p) * 0.8} strokeWidth={4} />; })}
      <circle cx={540} cy={1180} r={14} fill={ACC} />
    </svg>
  );
};

const AreaCompare: React.FC<{ t: number; a: number; b: number }> = ({ t, a, b }) => {
  const o = win(t, a, b, 0.5);
  const proj = geoEqualEarth().fitSize([620, 300], cuba);
  const path = geoPath(proj);
  const ar = path.area(cuba);
  const s = Math.sqrt(ar / 109884); // px por km
  const side = Math.sqrt(120000) * s;
  const sw = ramp(t, a + 0.3, a + 2.6);
  const bounds = path.bounds(cuba);
  const cw = bounds[1][0] - bounds[0][0], ch = bounds[1][1] - bounds[0][1];
  const cx = 540 - cw / 2 - bounds[0][0], cy = 1010 - ch / 2 - bounds[0][1];
  return (
    <div style={{ position: "absolute", inset: 0, opacity: o }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <g transform={`translate(${cx},${cy})`}>
          <path d={path(cuba) || ""} fill="rgba(142,163,179,.18)" stroke={DIM} strokeWidth={3} />
        </g>
        <g transform={`translate(${540 - side / 2},${1010 + 280})`}>
          <rect width={side} height={side * 0.0 + side} fill="none" stroke={ACC} strokeWidth={3} strokeDasharray="12 8" opacity={0} />
        </g>
        <g>
          {Array.from({ length: 14 }).map((_, i) => (
            <line key={i} x1={540 - cw / 2 + 10} x2={540 - cw / 2 + 10 + (cw - 20) * sw} y1={1010 - ch / 2 + 14 + i * ((ch - 28) / 13)} y2={1010 - ch / 2 + 14 + i * ((ch - 28) / 13)} stroke={ACC} strokeOpacity={0.55} strokeWidth={2} />
          ))}
        </g>
      </svg>
      <div style={{ position: "absolute", left: 60, width: 960, top: 1250, textAlign: "center", ...HEAD, fontSize: 64, color: ACC }}>≈ 120.000 KM²</div>
      <div style={{ position: "absolute", left: 90, width: 900, top: 1335, textAlign: "center", ...BODY, fontSize: 32, color: INK }}>de fondo marino rastreado en 2014–2017: una superficie comparable a Cuba</div>
      <div style={{ position: "absolute", left: 90, width: 900, top: 1425, textAlign: "center", ...BODY, fontSize: 22, color: DIM }}>Fuente: ATSB. Comparación de superficie, no de ubicación.</div>
    </div>
  );
};

const Calendar: React.FC<{ t: number; a: number; b: number; pre: number }> = ({ t }) => {
  const o = ramp(t, 68.3, 69.0) * (1 - ramp(t, 75.4, 76.2));
  if (o <= 0) return null;
  const heads = ["L", "M", "M", "J", "V", "S", "D"];
  const cells = [];
  for (let d = 1; d <= 31; d++) {
    const idx = d - 1 + 1; // 1 dic 2026 = martes
    const col = idx % 7, row = Math.floor(idx / 7);
    const on = ramp(t, 68.6 + d * 0.06, 68.9 + d * 0.06);
    const is4 = d === 4, is6 = d === 6;
    const h4 = is4 ? ramp(t, 69.8, 70.4) : 0; const h6 = is6 ? ramp(t, 73.96, 74.5) : 0;
    const sc = is6 ? 1 + 0.35 * h6 : 1;
    cells.push(
      <g key={d} opacity={on} transform={`translate(${col * 120 + 60},${row * 118 + 60}) scale(${sc})`}>
        <rect x={-48} y={-48} width={96} height={96} rx={16} fill={is6 ? `rgba(242,166,90,${0.18 + 0.8 * h6})` : is4 ? `rgba(127,208,255,${0.15 + 0.5 * h4})` : "rgba(255,255,255,.05)"} stroke={is6 ? ACC : is4 ? "#7fd0ff" : "rgba(255,255,255,.12)"} strokeWidth={is6 || is4 ? 3 : 1.5} />
        <text textAnchor="middle" y={14} fill={is6 && h6 > 0.5 ? BG : INK} fontFamily="Manrope" fontWeight={700} fontSize={is6 ? 46 : 38}>{d}</text>
      </g>
    );
  }
  return (
    <>
      <div style={{ position: "absolute", left: 100, width: 880, top: 360, textAlign: "center", opacity: o * win(t, 68.4, 75.2, 0.5), ...HEAD, fontSize: 44, letterSpacing: 8 }}>DICIEMBRE 2026</div>
      <svg width={W} height={H} style={{ position: "absolute", left: 0, top: 0, opacity: o }}>
        <g transform="translate(120,470)">
          {heads.map((hh, i) => <text key={i} x={i * 120 + 60} y={0} textAnchor="middle" fill={DIM} fontFamily="Manrope" fontWeight={700} fontSize={28}>{hh}</text>)}
          <g transform="translate(0,20)">{cells}</g>
        </g>
      </svg>
      <div style={{ position: "absolute", left: 100, width: 880, top: 1250, opacity: ramp(t, 69.9, 70.5) * (1 - ramp(t, 73.3, 73.8)), textAlign: "center", ...BODY, fontSize: 34, color: "#7fd0ff" }}>4 DIC · las familias reciben la información</div>
      <div style={{ position: "absolute", left: 100, width: 880, top: 1250, opacity: ramp(t, 74.0, 74.6) * (1 - ramp(t, 75.4, 76.2)), textAlign: "center", ...HEAD, fontSize: 46, color: ACC }}>DOMINGO 6 · REANUDACIÓN PREVISTA</div>
      <div style={{ position: "absolute", left: 100, width: 880, top: 1340, opacity: ramp(t, 74.3, 74.9) * (1 - ramp(t, 74.9, 76.2)), textAlign: "center", ...BODY, fontSize: 26, color: DIM, lineHeight: 1.35 }}>A 5 de diciembre de 2026, sin confirmación oficial de Ocean Infinity</div>
    </>
  );
};

const DepthGauge: React.FC<{ t: number; a: number; b: number }> = ({ t, a, b }) => {
  const o = win(t, a, b, 0.5); const p = ramp(t, a, b - 0.4);
  const marks = [0, 1000, 2000, 3000, 4000];
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0, opacity: o }}>
      <line x1={930} x2={930} y1={420} y2={1420} stroke="rgba(255,255,255,.35)" strokeWidth={3} />
      {marks.map((m) => <g key={m}><line x1={910} x2={950} y1={420 + (m / 4000) * 1000} y2={420 + (m / 4000) * 1000} stroke="rgba(255,255,255,.6)" strokeWidth={3} /><text x={896} y={430 + (m / 4000) * 1000} textAnchor="end" fill={INK} fontFamily="Inter" fontSize={26}>{m === 0 ? "0 m" : m.toLocaleString("es-MX").replace(",", " ") + " m"}</text></g>)}
      <circle cx={930} cy={420 + p * 1000} r={14} fill={ACC} />
    </svg>
  );
};

const Sonar: React.FC<{ t: number; op: number }> = ({ t, op }) => {
  const lanes = 12; const prog = (t * 0.28) % 1;
  return (
    <AbsoluteFill style={{ opacity: op, background: "radial-gradient(ellipse at 50% 60%, #0b2233 0%, #04070d 70%)" }}>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 36 }).map((_, i) => <line key={i} x1={0} x2={W} y1={i * 55} y2={i * 55} stroke="#6fa3c4" strokeOpacity={0.06} />)}
        {Array.from({ length: lanes }).map((_, i) => <line key={i} x1={80} x2={1000} y1={300 + i * 100} y2={300 + i * 100} stroke={ACC} strokeOpacity={0.3} strokeWidth={2} strokeDasharray="6 10" />)}
        {Array.from({ length: lanes }).map((_, i) => {
          const lp = Math.max(0, Math.min(1, prog * lanes - i));
          const x1 = i % 2 === 0 ? 80 : 1000, x2 = i % 2 === 0 ? 80 + 920 * lp : 1000 - 920 * lp;
          return <line key={i} x1={x1} x2={x2} y1={300 + i * 100} y2={300 + i * 100} stroke="#7fd0ff" strokeOpacity={0.8} strokeWidth={5} />;
        })}
      </svg>
    </AbsoluteFill>
  );
};

const EndCard: React.FC<{ t: number }> = ({ t }) => {
  const o = ramp(t, 113.3, 113.9);
  if (o <= 0) return null;
  const a = (s: number) => ramp(t, s, s + 0.7);
  return (
    <AbsoluteFill style={{ opacity: o, background: "radial-gradient(ellipse at 50% 45%, rgba(10,28,44,.0) 0%, rgba(4,7,13,.0) 70%)" }}>
      <div style={{ position: "absolute", inset: 0, background: `rgba(4,7,13,${0.78 * o})` }} />
      <div style={{ position: "absolute", left: 40, width: 1000, top: 560, textAlign: "center", ...HEAD, fontSize: 250, letterSpacing: 6, opacity: a(113.7), transform: `scale(${0.94 + 0.06 * a(113.7)})`, textShadow: "0 10px 50px rgba(0,0,0,.7)" }}>MH370</div>
      <div style={{ position: "absolute", left: 60, width: 960, top: 880, textAlign: "center", ...HEAD, fontSize: 60, letterSpacing: 8, color: ACC, opacity: a(114.9) }}>DOCE AÑOS<br />SIN RESPUESTAS</div>
      <div style={{ position: "absolute", left: 80, width: 920, top: 1120, textAlign: "center", ...BODY, fontSize: 38, letterSpacing: 4, textTransform: "uppercase", opacity: a(116.3), lineHeight: 1.4 }}>Próximamente,<br />el documental completo.</div>
      <div style={{ position: "absolute", left: 60, width: 960, top: 1360, textAlign: "center", ...HEAD, fontSize: 34, letterSpacing: 14, opacity: a(118.2) }}>ARCHIVO NEXO</div>
      <div style={{ position: "absolute", left: 60, width: 960, top: 1415, textAlign: "center", ...BODY, fontSize: 26, color: DIM, letterSpacing: 3, opacity: a(118.5) }}>Toda historia tiene algo oculto.</div>
    </AbsoluteFill>
  );
};


const Cover: React.FC = () => (
  <AbsoluteFill style={{ background: BG }}>
    <style>{FONT}</style>
    <OffthreadVideo src={staticFile("mh370/clip_avion_noche.mp4")} muted startFrom={150} style={{ width: W, height: H, objectFit: "cover" }} />
    <AbsoluteFill style={{ background: "linear-gradient(rgba(0,0,0,.65),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 45%,rgba(0,0,0,.82) 85%)" }} />
    <div style={{ position: "absolute", left: 60, width: 960, top: 200, textAlign: "center", ...HEAD, fontSize: 32, letterSpacing: 9, color: ACC }}>ARCHIVO NEXO · ALERTA GLOBAL 002</div>
    <div style={{ position: "absolute", left: 40, width: 1000, top: 1010, textAlign: "center", ...HEAD, fontSize: 260, letterSpacing: 4, textShadow: "0 10px 50px rgba(0,0,0,.8)" }}>MH370</div>
    <div style={{ position: "absolute", left: 60, width: 960, top: 1310, textAlign: "center", ...HEAD, fontSize: 56, letterSpacing: 6, lineHeight: 1.15 }}>NUEVA BÚSQUEDA<br /><span style={{ color: ACC }}>6 DIC · SEGÚN LAS FAMILIAS</span></div>
    <Tag t={0.5} a={0} b={99}>Recreación</Tag>
  </AbsoluteFill>
);
const Root: React.FC = () => (
  <>
    <Composition id="MH370" component={MH370} durationInFrames={DUR} fps={FPS} width={W} height={H} />
    <Composition id="Cover" component={Cover} durationInFrames={1} fps={FPS} width={W} height={H} />
  </>
);
registerRoot(Root);
