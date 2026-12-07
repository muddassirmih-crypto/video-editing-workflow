import React from "react";
import {
  AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig, Easing,
} from "remotion";
import caps from "../public/captions.json";
import pak from "../public/pak.json";

export const FPS = 30;
export const s2f = (s: number) => Math.round(s * FPS);
export const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };

export const fontCss = `
@font-face{font-family:Aslam;src:url(${staticFile("Aslam-400.ttf")});}
@font-face{font-family:Anton;src:url(${staticFile("Anton-400.ttf")});}
@font-face{font-family:MontBlack;src:url(${staticFile("Montserrat-900.ttf")});}`;

export const glass: React.CSSProperties = {
  background: "linear-gradient(160deg, rgba(255,255,255,0.20), rgba(18,18,26,0.38))",
  border: "2px solid rgba(255,255,255,0.45)",
  borderRadius: 44,
  backdropFilter: "blur(20px) saturate(1.3)",
  boxShadow: "0 30px 80px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.6)",
};

export const Pill: React.FC<{ text: string; color: string; size?: number }> = ({ text, color, size = 34 }) => (
  <div style={{ display: "inline-flex", alignItems: "center", gap: 12, padding: "10px 26px", borderRadius: 999,
    background: "rgba(15,15,20,0.6)", border: "1.5px solid rgba(255,255,255,0.35)", backdropFilter: "blur(10px)",
    color: "#fff", fontFamily: "Anton", fontSize: size, letterSpacing: 1.5, whiteSpace: "nowrap" }}>
    <span style={{ width: size * 0.45, height: size * 0.45, borderRadius: 99, background: color, boxShadow: `0 0 14px ${color}` }} />
    {text}
  </div>
);

export const PRODUCTS = {
  hepta: { img: "hepta.png", name: "HEPTA SEF", color: "#C04BC6" },
  gripe: { img: "gripe.png", name: "GRIPE WATER", color: "#4A63E0" },
  butter: { img: "butter.png", name: "BUTTERY MILK", color: "#E6D21E" },
};

/* ---------- background footage segments (footage.mp4 = person-free cut, 15.3 s) ---------- */
const BG: { from: number; to: number; src: number; rate: number; dim?: number; blur?: number; file?: string }[] = [
  { from: 0, to: 3.4, src: 9.0, rate: 1, file: "calf_clip3.mp4" },
  { from: 3.4, to: 8.2, src: 0.0, rate: 0.7 },
  { from: 8.2, to: 11.62, src: 4.6, rate: 1.05 },
  { from: 11.62, to: 15.1, src: 2.6, rate: 1, dim: 0.2, file: "calf_clip3.mp4" },
  { from: 15.1, to: 19.48, src: 0.2, rate: 0.5 },
  { from: 19.48, to: 24.1, src: 8.8, rate: 0.8 },
  { from: 24.1, to: 28.12, src: 0.5, rate: 1, file: "calf_clip2.mp4" },
  { from: 28.12, to: 31.8, src: 6.2, rate: 1, dim: 0.3, blur: 6, file: "calf_clip3.mp4" },
];

const BgSeg: React.FC<{ seg: typeof BG[0] }> = ({ seg }) => {
  const f = useCurrentFrame();
  const len = s2f(seg.to - seg.from);
  // blur-whip in/out at each cut
  const whipIn = seg.from === 0 ? 0 : interpolate(f, [0, 7], [1, 0], clamp);
  const whipOut = interpolate(f, [len - 5, len], [0, 1], clamp);
  const w = Math.max(whipIn, whipOut);
  const zoom = 1.06 + 0.06 * (f / len) + w * 0.08;
  const cardDim = interpolate(f, [12, 30], [0, 0.22], clamp);
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <OffthreadVideo src={staticFile(seg.file ?? "footage.mp4")} muted startFrom={s2f(seg.src)} playbackRate={seg.rate}
        style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${zoom})`,
          filter: `contrast(1.1) saturate(1.0) brightness(${1 - (seg.dim ?? cardDim)}) blur(${(seg.blur ?? 0) + w * 16}px)` }} />
    </AbsoluteFill>
  );
};

/* ---------- hook (visible at frame 0) ---------- */
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const settle = spring({ frame: f, fps, config: { damping: 16 } });
  const out = interpolate(f, [92, 104], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  return (
    <Img src={staticFile("hook.png")} style={{ position: "absolute", left: 90, width: 900, top: 260 - out * 500,
      transform: `perspective(1200px) rotateX(${(1 - settle) * 14}deg) scale(${0.94 + 0.06 * settle})`,
      opacity: 1 - out, filter: `blur(${out * 10}px)` }} />
  );
};

/* ---------- map card Karachi -> Lahore + customer pill ---------- */
const MapCard: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const len = s2f(8.2 - 3.4);
  const inn = spring({ frame: f, fps, config: { damping: 15 } });
  const out = interpolate(f, [len - 10, len], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const [kx, ky] = pak.karachi as number[];
  const [lx, ly] = pak.lahore as number[];
  const cx = (kx + lx) / 2 - 120, cy = (ky + ly) / 2 + 20;
  const route = `M${kx} ${ky} Q${cx} ${cy} ${lx} ${ly}`;
  const draw = interpolate(f, [s2f(5.66 - 3.4), s2f(7.2 - 3.4)], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  const t = draw; // dot along quadratic bezier
  const dx = (1 - t) ** 2 * kx + 2 * (1 - t) * t * cx + t * t * lx;
  const dy = (1 - t) ** 2 * ky + 2 * (1 - t) * t * cy + t * t * ly;
  const pillIn = spring({ frame: f - s2f(3.9 - 3.4), fps, config: { damping: 12 } });
  const sc = 0.95;
  return (
    <AbsoluteFill style={{ perspective: 1400 }}>
      <div style={{ position: "absolute", top: 300 - out * 400, left: 0, right: 0, textAlign: "center", opacity: pillIn * (1 - out),
        transform: `scale(${0.6 + 0.4 * pillIn})` }}>
        <Pill text="MUHAMMAD MUBEEN BHAI" color="#FFD400" size={46} />
      </div>
      <div style={{ ...glass, position: "absolute", left: 150, width: 780, top: 410, height: 760,
        transform: `rotateY(${(1 - inn) * 30}deg) scale(${0.7 + 0.3 * inn}) translateY(${-out * 400}px)`,
        opacity: inn * (1 - out), filter: `blur(${(1 - inn) * 10 + out * 8}px)` }}>
        <svg width={780} height={760} viewBox={`-90 -60 ${pak.w + 180} ${pak.h + 160}`} style={{ position: "absolute", left: 0, top: 0 }}>
          <path d={pak.path} fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.75)" strokeWidth={2.5} />
          <path d={route} fill="none" stroke="#FFD400" strokeWidth={7} strokeLinecap="round" pathLength={1}
            strokeDasharray="1" strokeDashoffset={1 - draw} style={{ filter: "drop-shadow(0 0 8px #FFD400)" }} />
          {[[kx, ky, "KARACHI", 1], [lx, ly, "LAHORE", draw > 0.98 ? 1 : 0.35]].map(([x, y, n, o]) => (
            <g key={n as string} opacity={o as number}>
              <circle cx={x as number} cy={y as number} r={14} fill="#FFD400" stroke="#000" strokeWidth={3} />
              <text x={(x as number) + 24} y={(y as number) + 14} fill="#fff" fontFamily="Anton" fontSize={44}
                style={{ paintOrder: "stroke", stroke: "rgba(0,0,0,0.7)", strokeWidth: 6 }}>{n}</text>
            </g>
          ))}
          {draw > 0 && draw < 1 && <circle cx={dx} cy={dy} r={18} fill="#fff" style={{ filter: "drop-shadow(0 0 12px #FFD400)" }} />}
        </svg>
        <div style={{ position: "absolute", top: 24, left: 30 }}><Pill text="DISPATCH" color="#2ECC71" size={30} /></div>
      </div>
    </AbsoluteFill>
  );
};

/* ---------- repeat-order widget ---------- */
const RepeatWidget: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const len = s2f(11.62 - 8.2);
  const inn = spring({ frame: f, fps, config: { damping: 13 } });
  const out = interpolate(f, [len - 8, len], [0, 1], clamp);
  const spin = interpolate(f, [0, len], [0, 540]);
  const stamp = spring({ frame: f - s2f(9.5 - 8.2), fps, config: { damping: 9 } });
  return (
    <div style={{ ...glass, position: "absolute", left: 130, width: 820, top: 560, padding: "40px 48px", borderRadius: 48,
      transform: `perspective(1400px) rotateX(${(1 - inn) * 40}deg) scale(${0.7 + 0.3 * inn}) translateY(${-out * 300}px)`,
      opacity: inn * (1 - out), filter: `blur(${out * 8}px)` }}>
      <div style={{ display: "flex", alignItems: "center", gap: 14, color: "rgba(255,255,255,0.85)", fontFamily: "MontBlack", fontSize: 30, letterSpacing: 2 }}>
        <span style={{ width: 18, height: 18, borderRadius: 9, background: "#2ECC71", boxShadow: "0 0 14px #2ECC71" }} />
        KARACHI → LAHORE
      </div>
      <div style={{ display: "flex", alignItems: "center", gap: 28, marginTop: 18 }}>
        <div style={{ fontSize: 110, transform: `rotate(${spin}deg)`, lineHeight: 1 }}>🔁</div>
        <div style={{ color: "#fff", fontFamily: "Anton", fontSize: 120, lineHeight: 1, letterSpacing: 2 }}>REPEAT ORDER</div>
      </div>
      <div style={{ marginTop: 18, direction: "rtl", textAlign: "right", fontFamily: "Aslam", fontSize: 72, color: "#FFD400",
        transform: `scale(${0.5 + 0.5 * stamp})`, opacity: stamp, transformOrigin: "right center" }}>
        نہ جانے کتنی مرتبہ
      </div>
    </div>
  );
};

/* ---------- curved 3D carousel ---------- */
const Carousel: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = spring({ frame: f, fps, config: { damping: 15 } });
  const out = interpolate(f, [len - 8, len], [0, 1], clamp);
  const spin = interpolate(f, [0, len], [-30, 26]);
  const list = [PRODUCTS.hepta, PRODUCTS.butter, PRODUCTS.gripe];
  return (
    <AbsoluteFill style={{ perspective: 1600 }}>
      <div style={{ position: "absolute", left: 540, top: 800, transformStyle: "preserve-3d",
        transform: `rotateY(${spin}deg) scale(${(0.7 + 0.3 * inn) * (1 + out * 0.3)})`, opacity: inn * (1 - out) }}>
        {list.map((p, i) => (
          <div key={p.name} style={{ ...glass, position: "absolute", width: 320, height: 520, left: -160, top: -260,
            transform: `rotateY(${(i - 1) * 30}deg) translateZ(600px)`, borderRadius: 36, overflow: "hidden" }}>
            <Img src={staticFile(p.img)} style={{ position: "absolute", left: 30, top: 60, width: 260, height: 380, objectFit: "contain",
              filter: "drop-shadow(0 14px 20px rgba(0,0,0,0.5))" }} />
            <div style={{ position: "absolute", bottom: 22, left: 0, right: 0, textAlign: "center" }}>
              <Pill text={p.name} color={p.color} size={30} />
            </div>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

/* ---------- product: rises from the shelf, tap ripple, flies into a glass card ---------- */
const ProductCard: React.FC<{ p: typeof PRODUCTS.hepta; small: string; big: string; len: number; bigAt: number }> =
  ({ p, small, big, len, bigAt }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const chip = spring({ frame: f, fps, config: { damping: 12 } });
  const TAP = 14;
  const fly = spring({ frame: f - TAP, fps, config: { damping: 16, mass: 0.9 } });
  const ripple = interpolate(f, [TAP, TAP + 16], [0, 1], clamp);
  const out = interpolate(f, [len - 9, len], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const bigIn = spring({ frame: f - bigAt, fps, config: { damping: 11 } });
  const w = interpolate(fly, [0, 1], [150, p.img === "butter.png" ? 330 : 270]);
  const cy = interpolate(fly, [0, 1], [1300, 700]);
  return (
    <AbsoluteFill>
      <div style={{ ...glass, position: "absolute", left: 140, width: 800, top: 400, height: 800,
        transform: `perspective(1400px) rotateY(${(1 - fly) * -35}deg) scale(${0.6 + 0.4 * fly}) translateY(${-out * 420}px)`,
        opacity: fly * (1 - out), filter: `blur(${(1 - fly) * 12 + out * 8}px)` }}>
        <div style={{ position: "absolute", top: 28, left: 0, right: 0, textAlign: "center" }}><Pill text={p.name} color={p.color} /></div>
        <div style={{ position: "absolute", bottom: 150, left: 0, right: 0, textAlign: "center", direction: "rtl",
          fontFamily: "Aslam", fontSize: 58, color: "#fff", textShadow: "0 3px 12px rgba(0,0,0,0.6)" }}>{small}</div>
        <div style={{ position: "absolute", bottom: 30, left: 0, right: 0, textAlign: "center", direction: "rtl",
          fontFamily: "Aslam", fontSize: 100, color: "#FFD400", textShadow: "0 4px 18px rgba(0,0,0,0.6)",
          transform: `scale(${0.4 + 0.6 * bigIn})`, opacity: bigIn }}>{big}</div>
      </div>
      <Img src={staticFile(p.img)} style={{ position: "absolute", width: w, left: 540 - w / 2, top: cy - w * 0.8,
        transform: `scale(${chip}) translateY(${-out * 420}px) rotate(${(1 - fly) * -10}deg)`, opacity: 1 - out,
        filter: `drop-shadow(0 20px 30px rgba(0,0,0,0.6)) blur(${out * 8}px)` }} />
      {f >= TAP && f < TAP + 16 && (
        <div style={{ position: "absolute", left: 540 - 170 * ripple, top: 1240 - 170 * ripple, width: 340 * ripple, height: 340 * ripple,
          borderRadius: "50%", border: `5px solid ${p.color}`, boxShadow: `0 0 30px ${p.color}`, opacity: 1 - ripple }} />
      )}
    </AbsoluteFill>
  );
};

/* ---------- ending line-up ---------- */
const LineUp: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const list = [PRODUCTS.hepta, PRODUCTS.butter, PRODUCTS.gripe];
  const head = spring({ frame: f - 4, fps, config: { damping: 14 } });
  return (
    <AbsoluteFill>
      <Img src={staticFile("hook.png")} style={{ position: "absolute", left: 190, width: 700, top: 250, opacity: head,
        transform: `perspective(1200px) rotateX(${(1 - head) * 40}deg) scale(${0.8 + 0.2 * head})` }} />
      {list.map((p, i) => {
        const s = spring({ frame: f - 8 - i * 5, fps, config: { damping: 12 } });
        const x = [60, 370, 700][i];
        const wide = p.img === "butter.png";
        return (
          <div key={p.name} style={{ position: "absolute", left: x, top: 720, width: 320, height: 560,
            transform: `translateY(${(1 - s) * 260}px) scale(${0.6 + 0.4 * s})`, opacity: s }}>
            <div style={{ ...glass, position: "absolute", left: 10, right: 10, top: 340, height: 120, borderRadius: "50%" }} />
            <Img src={staticFile(p.img)} style={{ position: "absolute", left: wide ? 0 : 35, width: wide ? 320 : 250, bottom: 150, objectFit: "contain",
              filter: "drop-shadow(0 18px 24px rgba(0,0,0,0.6))" }} />
            <div style={{ position: "absolute", top: 480, left: 0, right: 0, textAlign: "center" }}><Pill text={p.name} color={p.color} size={26} /></div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

/* ---------- captions: Montserrat Black caps, spoken word in a yellow box ---------- */
export const Captions: React.FC<{ data?: any[] }> = ({ data = caps as any[] }) => {
  const f = useCurrentFrame();
  const t = f / FPS;
  const line = data.find((l) => t >= l.start && t < l.end);
  if (!line) return null;
  const k = interpolate(t - line.start, [0, 0.12], [0.85, 1], clamp);
  const chars = line.words.reduce((a: number, w: any) => a + w.t.length, 0);
  const fs = Math.min(56, 860 / (chars * 0.78 + line.words.length * 1.1));
  return (
    <div style={{ position: "absolute", top: 1290, left: 40, right: 120, textAlign: "center", whiteSpace: "nowrap", transform: `scale(${k})` }}>
      {line.words.map((w: any, i: number) => {
        const on = t >= w.s && t < Math.max(w.e, w.s + 0.15);
        return (
          <span key={i} style={{ display: "inline-block", margin: "0 8px", padding: "4px 16px", borderRadius: 16,
            background: on ? "#FFD400" : "transparent", color: on ? "#111" : "#fff", fontFamily: "MontBlack",
            fontSize: fs, whiteSpace: "nowrap", textTransform: "uppercase", textShadow: on ? "none" : "0 4px 14px rgba(0,0,0,0.85)" }}>{w.t}</span>
        );
      })}
    </div>
  );
};

/* ---------- SFX (under the voice) ---------- */
const SFX: [string, number, number][] = [
  ["impact", 0.0, 0.35], ["whoosh", 3.3, 0.35], ["pop", 3.9, 0.3], ["swoosh_up", 5.7, 0.3], ["ding", 7.2, 0.25],
  ["whoosh_fast", 8.15, 0.35], ["pop", 9.5, 0.3],
  ["whoosh", 11.55, 0.4],
  ["whoosh_fast", 15.05, 0.35], ["pop", 15.2, 0.3], ["swoosh_up", 15.55, 0.35], ["swish", 17.0, 0.3],
  ["whoosh_fast", 19.43, 0.35], ["pop", 19.58, 0.3], ["swoosh_up", 19.93, 0.35], ["swish", 23.1, 0.3],
  ["whoosh_fast", 24.05, 0.35], ["pop", 24.2, 0.3], ["swoosh_up", 24.55, 0.35], ["swish", 25.72, 0.3],
  ["whoosh", 28.07, 0.4], ["pop", 28.5, 0.25], ["pop", 28.67, 0.25], ["pop", 28.84, 0.25], ["ding", 30.9, 0.25],
];

export const MUBEEN_LEN = s2f(31.8);

export const MubeenReel: React.FC = () => (
  <AbsoluteFill style={{ background: "#000" }}>
    <style>{fontCss}</style>
    {BG.map((b) => (
      <Sequence key={b.from} from={s2f(b.from)} durationInFrames={s2f(b.to - b.from)}><BgSeg seg={b} /></Sequence>
    ))}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.5) 100%)" }} />

    <Sequence from={0} durationInFrames={s2f(3.5)}><Hook /></Sequence>
    <Sequence from={s2f(3.4)} durationInFrames={s2f(8.2 - 3.4)}><MapCard /></Sequence>
    <Sequence from={s2f(8.2)} durationInFrames={s2f(11.62 - 8.2)}><RepeatWidget /></Sequence>
    <Sequence from={s2f(11.62)} durationInFrames={s2f(15.1 - 11.62)}><Carousel len={s2f(15.1 - 11.62)} /></Sequence>
    <Sequence from={s2f(15.1)} durationInFrames={s2f(19.48 - 15.1)}>
      <ProductCard p={PRODUCTS.hepta} small="شام میں پلائیں" big="ہاضمہ درست" len={s2f(19.48 - 15.1)} bigAt={s2f(16.46 - 15.1)} />
    </Sequence>
    <Sequence from={s2f(19.48)} durationInFrames={s2f(24.1 - 19.48)}>
      <ProductCard p={PRODUCTS.gripe} small="صبح نہار منہ" big="پیٹ صحیح" len={s2f(24.1 - 19.48)} bigAt={s2f(23.1 - 19.48)} />
    </Sequence>
    <Sequence from={s2f(24.1)} durationInFrames={s2f(28.12 - 24.1)}>
      <ProductCard p={PRODUCTS.butter} small="وزن بڑھانے کے لیے" big="مشہور" len={s2f(28.12 - 24.1)} bigAt={s2f(25.72 - 24.1)} />
    </Sequence>
    <Sequence from={s2f(28.12)}><LineUp /></Sequence>

    <Captions />

    <Audio src={staticFile("voice.wav")} />
    {SFX.map(([n, at, v], i) => (
      <Sequence key={i} from={s2f(at)}><Audio src={staticFile(`sfx_${n}.wav`)} volume={v} /></Sequence>
    ))}
  </AbsoluteFill>
);
