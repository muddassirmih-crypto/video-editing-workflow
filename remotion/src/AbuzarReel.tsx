import React from "react";
import {
  AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile,
  useCurrentFrame, useVideoConfig, Easing,
} from "remotion";
import caps from "../public/captions_abuzar.json";
import pak from "../public/pak.json";
import { s2f, clamp, fontCss, glass, Pill, Captions } from "./MubeenReel";

const BUTTER = "#E6D21E";

/* footage: calf_clip3 (calves in field, 15 s), calf_clip2 (calf drinking milk, 6.6 s), abuzar.mp4 (bag on the bike, 4.7 s) */
const BG: { from: number; to: number; file: string; src: number; rate: number; dim?: number; blur?: number }[] = [
  { from: 0, to: 5.82, file: "calf_clip3.mp4", src: 9.0, rate: 0.6 },
  { from: 5.82, to: 9.48, file: "calf_clip3.mp4", src: 2.4, rate: 1, dim: 0.25 },
  { from: 9.48, to: 14.22, file: "calf_clip2.mp4", src: 0.0, rate: 1.0 },
  { from: 14.22, to: 18.92, file: "abuzar.mp4", src: 0.0, rate: 1.0 },
  { from: 18.92, to: 21.2, file: "calf_clip3.mp4", src: 6.3, rate: 0.8, dim: 0.3, blur: 4 },
];

const BgSeg: React.FC<{ seg: typeof BG[0] }> = ({ seg }) => {
  const f = useCurrentFrame();
  const len = s2f(seg.to - seg.from);
  const whipIn = seg.from === 0 ? 0 : interpolate(f, [0, 7], [1, 0], clamp);
  const whipOut = interpolate(f, [len - 5, len], [0, 1], clamp);
  const w = Math.max(whipIn, whipOut);
  const zoom = 1.04 + 0.06 * (f / len) + w * 0.08;
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <OffthreadVideo src={staticFile(seg.file)} muted startFrom={s2f(seg.src)} playbackRate={seg.rate}
        style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${zoom})`,
          filter: `contrast(1.08) saturate(1.08) brightness(${1 - (seg.dim ?? 0)}) blur(${(seg.blur ?? 0) + w * 16}px)` }} />
    </AbsoluteFill>
  );
};

/* hook: one-line red plate, fully visible on frame 0 */
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const settle = spring({ frame: f, fps, config: { damping: 16 } });
  const out = interpolate(f, [100, 112], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  return (
    <Img src={staticFile("hook_abuzar.png")} style={{ position: "absolute", left: 130, width: 820, top: 270 - out * 400,
      transform: `perspective(1200px) rotateX(${(1 - settle) * 14}deg) scale(${0.94 + 0.06 * settle})`,
      opacity: 1 - out, filter: `blur(${out * 10}px)` }} />
  );
};

/* "Buttery Milk ka naam": bag rises from below into a tilted glass card */
const NameCard: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const fly = spring({ frame: f, fps, config: { damping: 15, mass: 0.9 } });
  const out = interpolate(f, [len - 9, len], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const w = interpolate(fly, [0, 1], [160, 360]);
  const cy = interpolate(fly, [0, 1], [1500, 760]);
  return (
    <AbsoluteFill>
      <div style={{ ...glass, position: "absolute", left: 190, width: 700, top: 420, height: 720,
        transform: `perspective(1400px) rotateY(${(1 - fly) * 35}deg) scale(${0.6 + 0.4 * fly}) translateY(${-out * 420}px)`,
        opacity: fly * (1 - out), filter: `blur(${(1 - fly) * 12 + out * 8}px)` }}>
        <div style={{ position: "absolute", top: 26, left: 0, right: 0, textAlign: "center" }}><Pill text="BUTTERY MILK" color={BUTTER} /></div>
        <div style={{ position: "absolute", bottom: 34, left: 0, right: 0, textAlign: "center", color: "#fff", fontFamily: "Anton",
          fontSize: 44, letterSpacing: 3, opacity: 0.9 }}>CALF MILK REPLACER</div>
      </div>
      <Img src={staticFile("butter.png")} style={{ position: "absolute", width: w, left: 540 - w / 2, top: cy - w * 0.7,
        transform: `translateY(${-out * 420}px) rotate(${(1 - fly) * -10}deg)`, opacity: 1 - out,
        filter: `drop-shadow(0 20px 30px rgba(0,0,0,0.6)) blur(${out * 8}px)` }} />
    </AbsoluteFill>
  );
};

/* "poore Pakistan se orders": map card, city pins pop one after another */
const OrdersMap: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = spring({ frame: f, fps, config: { damping: 15 } });
  const out = interpolate(f, [len - 9, len], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const cities = Object.entries((pak as any).cities as Record<string, number[]>);
  const order = ["KARACHI", "QUETTA", "KHANPUR", "MULTAN", "LAHORE", "RAWALPINDI", "PESHAWAR"];
  const pinStart = s2f(7.54 - 5.82); // on "poore Pakistan"
  const head = spring({ frame: f - 4, fps, config: { damping: 12 } });
  return (
    <AbsoluteFill style={{ perspective: 1400 }}>
      <div style={{ position: "absolute", top: 260 - out * 400, left: 0, right: 0, textAlign: "center", opacity: head * (1 - out),
        transform: `scale(${0.6 + 0.4 * head})` }}>
        <Pill text="ORDERS · POORE PAKISTAN SE" color="#2ECC71" size={44} />
      </div>
      <div style={{ ...glass, position: "absolute", left: 150, width: 780, top: 380, height: 780,
        transform: `rotateY(${(1 - inn) * -30}deg) scale(${0.7 + 0.3 * inn}) translateY(${-out * 400}px)`,
        opacity: inn * (1 - out), filter: `blur(${(1 - inn) * 10 + out * 8}px)` }}>
        <svg width={780} height={780} viewBox={`-90 -60 ${pak.w + 180} ${pak.h + 160}`} style={{ position: "absolute", left: 0, top: 0 }}>
          <path d={pak.path} fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.75)" strokeWidth={2.5} />
          {order.map((n, i) => {
            const c = cities.find(([k]) => k === n)![1];
            const p = spring({ frame: f - pinStart - i * 4, fps, config: { damping: 9 } });
            const ring = interpolate(f - pinStart - i * 4, [0, 18], [0, 1], clamp);
            const left = ["QUETTA", "PESHAWAR", "KARACHI"].includes(n);
            return (
              <g key={n} opacity={Math.min(1, p * 1.5)}>
                <circle cx={c[0]} cy={c[1]} r={14 + ring * 40} fill="none" stroke={BUTTER} strokeWidth={3} opacity={1 - ring} />
                <circle cx={c[0]} cy={c[1]} r={13 * p} fill={BUTTER} stroke="#000" strokeWidth={3} />
                <text x={c[0] + (left ? -20 : 20)} y={c[1] + 12} textAnchor={left ? "end" : "start"} fill="#fff" fontFamily="Anton" fontSize={34}
                  style={{ paintOrder: "stroke", stroke: "rgba(0,0,0,0.75)", strokeWidth: 6 }}>{n}</text>
              </g>
            );
          })}
        </svg>
      </div>
    </AbsoluteFill>
  );
};

/* "wazan / golai / chamak": three glass widgets stack on the spoken word */
const Benefits: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const out = interpolate(f, [len - 9, len], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const items = [
    { at: 10.76, icon: "⚖️", ur: "وزن", en: "WEIGHT" },
    { at: 11.86, icon: "💪", ur: "گولائی", en: "BODY" },
    { at: 13.06, icon: "✨", ur: "چمک", en: "SHINE" },
  ];
  return (
    <AbsoluteFill>
      {items.map((it, i) => {
        const s = spring({ frame: f - s2f(it.at - 9.48), fps, config: { damping: 12 } });
        return (
          <div key={it.en} style={{ ...glass, position: "absolute", left: 170, width: 740, height: 160, top: 700 + i * 180,
            display: "flex", alignItems: "center", padding: "0 44px", gap: 30, borderRadius: 40,
            transform: `perspective(1400px) rotateX(${(1 - s) * 60}deg) scale(${0.7 + 0.3 * s}) translateY(${-out * 500}px)`,
            opacity: s * (1 - out), filter: `blur(${(1 - s) * 10 + out * 8}px)` }}>
            <div style={{ fontSize: 76, lineHeight: 1 }}>{it.icon}</div>
            <div style={{ flex: 1 }}>
              <div style={{ display: "flex", alignItems: "center", gap: 12, color: "rgba(255,255,255,0.85)", fontFamily: "MontBlack", fontSize: 30, letterSpacing: 3 }}>
                <span style={{ width: 16, height: 16, borderRadius: 8, background: BUTTER, boxShadow: `0 0 12px ${BUTTER}` }} />{it.en}
              </div>
            </div>
            <div style={{ direction: "rtl", fontFamily: "Aslam", fontSize: 92, color: "#FFD400", textShadow: "0 4px 16px rgba(0,0,0,0.6)", lineHeight: 1.3 }}>{it.ur}</div>
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

/* "Abuzar bhai ... kitne bag": name pill + repeat widget over the real dispatch clip */
const Customer: React.FC<{ len: number }> = ({ len }) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const name = spring({ frame: f - s2f(15.62 - 14.22), fps, config: { damping: 11 } });
  const rep = spring({ frame: f - s2f(16.66 - 14.22), fps, config: { damping: 13 } });
  const out = interpolate(f, [len - 8, len], [0, 1], clamp);
  const spin = interpolate(f, [0, len], [0, 400]);
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", top: 250, left: 0, right: 0, textAlign: "center", opacity: name * (1 - out),
        transform: `scale(${0.5 + 0.5 * name}) translateY(${-out * 300}px)` }}>
        <Pill text="ABUZAR BHAI" color={BUTTER} size={64} />
      </div>
      <div style={{ ...glass, position: "absolute", left: 160, width: 760, top: 380, padding: "26px 40px", borderRadius: 40,
        transform: `perspective(1400px) rotateX(${(1 - rep) * 50}deg) scale(${0.7 + 0.3 * rep}) translateY(${-out * 300}px)`,
        opacity: rep * (1 - out) }}>
        <div style={{ display: "flex", alignItems: "center", gap: 24 }}>
          <div style={{ fontSize: 80, transform: `rotate(${spin}deg)`, lineHeight: 1 }}>🔁</div>
          <div style={{ color: "#fff", fontFamily: "Anton", fontSize: 84, lineHeight: 1 }}>REPEAT ORDER</div>
        </div>
        <div style={{ direction: "rtl", textAlign: "right", fontFamily: "Aslam", fontSize: 62, color: "#FFD400", marginTop: 8 }}>نہ جانے کتنے بیگ</div>
      </div>
    </AbsoluteFill>
  );
};

/* ending: bag on a glass disc + "Result hai na" */
const Ending: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: f, fps, config: { damping: 12 } });
  const t = spring({ frame: f - 10, fps, config: { damping: 10 } });
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", top: 300, left: 0, right: 0, textAlign: "center", direction: "rtl", fontFamily: "Aslam",
        fontSize: 150, color: "#FFD400", textShadow: "0 6px 24px rgba(0,0,0,0.7)", transform: `scale(${0.4 + 0.6 * t})`, opacity: t }}>
        رزلٹ ہے نا!
      </div>
      <div style={{ ...glass, position: "absolute", left: 240, width: 600, top: 1060, height: 150, borderRadius: "50%",
        opacity: s, transform: `scale(${0.6 + 0.4 * s})` }} />
      <Img src={staticFile("butter.png")} style={{ position: "absolute", left: 335, width: 410, top: 1140 - 560,
        transform: `translateY(${(1 - s) * 400}px)`, opacity: s, filter: "drop-shadow(0 24px 30px rgba(0,0,0,0.6))" }} />
    </AbsoluteFill>
  );
};

const SFX: [string, number, number][] = [
  ["impact", 0.0, 0.35], ["whoosh", 3.7, 0.35], ["swoosh_up", 3.85, 0.3],
  ["whoosh_fast", 5.77, 0.35], ["pop", 7.6, 0.22], ["pop", 7.73, 0.22], ["pop", 7.86, 0.22], ["pop", 8.0, 0.22], ["pop", 8.13, 0.22], ["pop", 8.26, 0.22], ["pop", 8.4, 0.22],
  ["whoosh_fast", 9.43, 0.35], ["swish", 10.76, 0.3], ["swish", 11.86, 0.3], ["swish", 13.06, 0.3],
  ["whoosh_fast", 14.17, 0.35], ["pop", 15.62, 0.3], ["swoosh_up", 16.66, 0.3],
  ["whoosh", 18.87, 0.4], ["ding", 19.3, 0.3],
];

export const ABUZAR_LEN = s2f(21.2);

export const AbuzarReel: React.FC = () => (
  <AbsoluteFill style={{ background: "#000" }}>
    <style>{fontCss}</style>
    {BG.map((b) => (
      <Sequence key={b.from} from={s2f(b.from)} durationInFrames={s2f(b.to - b.from)}><BgSeg seg={b} /></Sequence>
    ))}
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.45) 100%)" }} />
    <Sequence from={0} durationInFrames={s2f(3.8)}><Hook /></Sequence>
    <Sequence from={s2f(3.7)} durationInFrames={s2f(5.82 - 3.7)}><NameCard len={s2f(5.82 - 3.7)} /></Sequence>
    <Sequence from={s2f(5.82)} durationInFrames={s2f(9.48 - 5.82)}><OrdersMap len={s2f(9.48 - 5.82)} /></Sequence>
    <Sequence from={s2f(9.48)} durationInFrames={s2f(14.22 - 9.48)}><Benefits len={s2f(14.22 - 9.48)} /></Sequence>
    <Sequence from={s2f(14.22)} durationInFrames={s2f(18.92 - 14.22)}><Customer len={s2f(18.92 - 14.22)} /></Sequence>
    <Sequence from={s2f(18.92)}><Ending /></Sequence>
    <Captions data={caps as any[]} />
    <Audio src={staticFile("voice_abuzar.wav")} />
    {SFX.map(([n, at, v], i) => (
      <Sequence key={i} from={s2f(at)}><Audio src={staticFile(`sfx_${n}.wav`)} volume={v} /></Sequence>
    ))}
  </AbsoluteFill>
);
