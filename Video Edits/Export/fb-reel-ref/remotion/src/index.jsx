import React from 'react';
import {
  registerRoot, Composition, AbsoluteFill, Sequence, OffthreadVideo, Img, staticFile,
  useCurrentFrame, interpolate, spring, useVideoConfig, Easing,
} from 'remotion';

// Buttery Milk reel, style stat-canvas. Design space 1080x1920 (rendered x2 = 4K).
// Safe zone: top 12% (230px), bottom 25% (>1440 empty), left 6%, right 14%.
const FPS = 30;
const s = (sec) => Math.round(sec * FPS);
const RED = '#E0262B', GREEN = '#1E9A3A', GOLD = '#F2B705', INK = '#141414';
const CX = 497; // centre of the safe area (65..929)
const URDU = "'Nastaliq', serif";
const SANS = "'Mont', sans-serif";

const fontCss = `
@font-face{font-family:'Nastaliq';src:url(${staticFile('fonts/NotoNastaliqUrdu-700.ttf')});font-weight:700}
@font-face{font-family:'Nastaliq';src:url(${staticFile('fonts/NotoNastaliqUrdu-400.ttf')});font-weight:400}
@font-face{font-family:'Mont';src:url(${staticFile('fonts/Montserrat-900.ttf')});font-weight:900}
@font-face{font-family:'Mont';src:url(${staticFile('fonts/Montserrat-800.ttf')});font-weight:800}
@font-face{font-family:'Mont';src:url(${staticFile('fonts/Montserrat-500.ttf')});font-weight:500}
`;

// ---------- helpers ----------
const usePop = (delay = 0, damping = 13) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return spring({ frame: f - delay, fps, config: { damping, stiffness: 170, mass: 0.7 } });
};
const fadeOut = (f, dur, len = 6) => interpolate(f, [dur - len, dur], [1, 0], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });

const Canvas = () => (
  <AbsoluteFill style={{
    background: `radial-gradient(120% 60% at 20% 10%, #FFFFFF 0%, rgba(255,255,255,0) 60%),
      radial-gradient(90% 50% at 90% 70%, #FAFAF7 0%, rgba(250,250,247,0) 70%),
      linear-gradient(160deg, #F1F2EE 0%, #E6E8E3 45%, #F3F3EF 62%, #E2E5DF 100%)`,
  }}>
    {/* satin folds */}
    <AbsoluteFill style={{ background: 'linear-gradient(115deg, rgba(255,255,255,0) 30%, rgba(255,255,255,.65) 42%, rgba(255,255,255,0) 54%)' }} />
    <AbsoluteFill style={{ background: 'linear-gradient(115deg, rgba(0,0,0,0) 60%, rgba(0,0,0,.035) 70%, rgba(0,0,0,0) 80%)' }} />
  </AbsoluteFill>
);

const Header = () => (
  <div style={{ position: 'absolute', top: 236, left: 65, width: 864, textAlign: 'center',
    fontFamily: SANS, fontWeight: 800, fontSize: 19, letterSpacing: 5.5, color: INK }}>
    BUTTERY <span style={{ color: RED }}>MILK</span>
    <span style={{ color: '#9A9A9A', fontWeight: 500 }}>  ·  CALF MILK REPLACER</span>
  </div>
);

// Urdu line; parts: [{t, c?:colour, plate?:bool}] ; rtl
const UrduLine = ({ parts, top, size = 64, delay = 0, stagger = 6 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  return (
    <div style={{ position: 'absolute', top, left: 65, width: 864, direction: 'rtl', textAlign: 'center',
      fontFamily: URDU, fontWeight: 700, fontSize: size, lineHeight: 1.9, color: INK }}>
      {parts.map((p, i) => {
        const d = delay + (p.at !== undefined ? p.at : i * stagger);
        const k = spring({ frame: f - d, fps, config: { damping: 12, stiffness: 190, mass: 0.6 } });
        const plate = p.plate;
        return (
          <span key={i} style={{
            display: 'inline-block', margin: '0 0.12em', opacity: Math.min(1, k * 1.4),
            transform: `translateY(${(1 - k) * 26}px) scale(${(0.85 + 0.15 * k) * (p.pulse !== undefined ? 1 + 0.12 * Math.max(0, Math.sin(Math.PI * interpolate(f, [p.pulse, p.pulse + 9], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' }))) : 1)})`,
            filter: `blur(${(1 - Math.min(1, k)) * 6}px)`,
            color: plate ? '#fff' : (p.c || INK),
            background: plate ? RED : 'transparent',
            padding: plate ? '0 0.35em 0.12em' : 0, borderRadius: plate ? 18 : 0,
            boxShadow: plate ? '0 10px 26px rgba(224,38,43,.35)' : 'none',
            lineHeight: plate ? 1.75 : undefined,
          }}>{p.t}</span>
        );
      })}
    </div>
  );
};

// rounded footage window
const Window = ({ src, from = 0, top, w = 780, h = 760, delay = 0, pill, zoom = [1.0, 1.08], objectPosition = '50% 50%' }) => {
  const f = useCurrentFrame();
  const k = usePop(delay, 15);
  const z = interpolate(f, [0, 150], zoom, { extrapolateRight: 'clamp' });
  return (
    <div style={{ position: 'absolute', top, left: CX - w / 2, width: w, height: h,
      transform: `translateY(${(1 - k) * 60}px) scale(${0.92 + 0.08 * k})`, opacity: Math.min(1, k * 1.6) }}>
      <div style={{ position: 'absolute', inset: 0, borderRadius: 34, overflow: 'hidden', background: '#ddd',
        border: '7px solid #fff', boxShadow: '0 26px 60px rgba(30,35,30,.22), 0 4px 12px rgba(0,0,0,.08)' }}>
        <OffthreadVideo src={staticFile(src)} startFrom={s(from)} muted
          style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition, transform: `scale(${z})` }} />
      </div>
      {pill && (
        <div style={{ position: 'absolute', bottom: -26, left: '50%', transform: 'translateX(-50%)', whiteSpace: 'nowrap',
          background: '#fff', border: `3px solid ${GOLD}`, borderRadius: 40, padding: '6px 26px 8px',
          display: 'flex', alignItems: 'center', gap: 14, boxShadow: '0 8px 20px rgba(0,0,0,.12)' }}>
          <span style={{ fontFamily: SANS, fontWeight: 800, fontSize: 17, letterSpacing: 2.5, color: '#9A6B00' }}>{pill.en}</span>
          <span style={{ fontFamily: URDU, fontWeight: 700, fontSize: 24, color: INK, direction: 'rtl' }}>{pill.ur}</span>
        </div>
      )}
    </div>
  );
};

const Wordmark = ({ top, size = 92, delay = 0 }) => {
  const k = usePop(delay, 11);
  return (
    <div style={{ position: 'absolute', top, left: 65, width: 864, textAlign: 'center', fontFamily: SANS, fontWeight: 900,
      fontSize: size, letterSpacing: -1, color: INK, opacity: Math.min(1, k * 1.5),
      transform: `scale(${0.7 + 0.3 * k})` }}>
      BUTTERY <span style={{ color: RED }}>MILK</span>
    </div>
  );
};

// ---------- scenes ----------
const S1Hook = ({ dur }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ opacity: fadeOut(f, dur) }}>
      <UrduLine top={262} size={66} parts={[
        { t: 'بکرا ہو یا بچھڑا،', at: -30 },
        { t: 'وزن چاہیے؟', plate: true, at: -30, pulse: s(1.55) },
      ]} />
      <Window src="feeder.mp4" from={0.2} top={470} w={780} h={760} delay={-20} zoom={[1.0, 1.05]} objectPosition="40% 45%" />
      <UrduLine top={1262} size={56} delay={s(2.7)} parts={[
        { t: 'تو دودھ بھی' }, { t: 'تگڑا', c: RED }, { t: 'چاہیے!' },
      ]} stagger={4} />
    </AbsoluteFill>
  );
};

const S2Brand = ({ dur }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ opacity: fadeOut(f, dur) }}>
      <Wordmark top={290} size={96} />
      <Window src="shop.mp4" from={7.6} top={450} w={760} h={900} delay={3} zoom={[1.0, 1.06]} objectPosition="50% 45%"
        pill={{ en: 'CALF MILK REPLACER', ur: '۲۰ کلو' }} />
    </AbsoluteFill>
  );
};

const Ring = ({ pct, color, size = 330, start = 0, dur = 36 }) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [start, start + dur], [0, pct], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) });
  const r = size / 2 - 22, C = 2 * Math.PI * r;
  // show 28% as a strong arc: map 0..100 over the ring
  return (
    <div style={{ position: 'relative', width: size, height: size }}>
      <svg width={size} height={size} style={{ transform: 'rotate(-90deg)' }}>
        <circle cx={size / 2} cy={size / 2} r={r} stroke="#EFEFEA" strokeWidth={22} fill="none" />
        <circle cx={size / 2} cy={size / 2} r={r} stroke={color} strokeWidth={22} fill="none" strokeLinecap="round"
          strokeDasharray={`${C * p / 100} ${C}`} />
      </svg>
      <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center',
        fontFamily: SANS, fontWeight: 900, fontSize: 112, color: INK, letterSpacing: -3 }}>
        {Math.round(p)}<span style={{ fontSize: 52, marginTop: 30 }}>%</span>
      </div>
    </div>
  );
};

const S3Fat = ({ dur }) => {
  const f = useCurrentFrame();
  const k = usePop(0, 14);
  return (
    <AbsoluteFill style={{ opacity: fadeOut(f, dur) }}>
      <div style={{ position: 'absolute', top: 300, left: CX - 390, width: 780, height: 760, background: '#fff', borderRadius: 40,
        boxShadow: '0 30px 70px rgba(30,35,30,.16)', display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center',
        transform: `translateY(${(1 - k) * 70}px) scale(${0.9 + 0.1 * k})`, opacity: Math.min(1, k * 1.5) }}>
        <Ring pct={28} color={GOLD} start={4} dur={34} />
        <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 78, color: GOLD, marginTop: 26, letterSpacing: 1 }}>MILK FAT</div>
        <div style={{ fontFamily: URDU, fontWeight: 700, fontSize: 40, direction: 'rtl', color: INK, marginTop: -6 }}>
          <span style={{ color: '#C98F00' }}>مِلک فیٹ</span> یعنی مکھن والی چکنائی
        </div>
      </div>
      <UrduLine top={1150} size={60} delay={s(8.2 - 6.42)} parts={[
        { t: 'بھرپور طاقت،', c: RED }, { t: 'بھرا بھرا جانور!', at: s(9.24 - 8.2) },
      ]} />
    </AbsoluteFill>
  );
};

const CountUp = ({ to, start = 0, dur = 30 }) => {
  const f = useCurrentFrame();
  return Math.round(interpolate(f, [start, start + dur], [0, to], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic) }));
};

const S4Protein = ({ dur }) => {
  const f = useCurrentFrame();
  const k = usePop(0, 12);
  return (
    <AbsoluteFill style={{ opacity: fadeOut(f, dur) }}>
      <div style={{ position: 'absolute', top: 262, left: 65, width: 864, display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 22,
        opacity: Math.min(1, k * 1.5), transform: `scale(${0.8 + 0.2 * k})` }}>
        <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 150, color: GREEN, letterSpacing: -6, lineHeight: 1 }}>
          <CountUp to={34} start={2} dur={26} /><span style={{ fontSize: 70 }}>%</span>
        </div>
        <div>
          <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 66, color: INK, lineHeight: 1 }}>PROTEIN</div>
          <div style={{ fontFamily: URDU, fontWeight: 700, fontSize: 34, direction: 'rtl', color: INK, marginTop: 4 }}>
            <span style={{ color: GREEN }}>پروٹین</span> یعنی گوشت بنانے والا
          </div>
        </div>
      </div>
      <Window src="field.mp4" from={1.6} top={470} w={780} h={700} delay={5} zoom={[1.04, 1.12]} objectPosition="45% 55%" />
      <UrduLine top={1232} size={62} delay={s(12.46 - 10.82)} parts={[
        { t: 'گوشت اور' }, { t: 'پٹھے!', c: RED }, { t: '💪' },
      ]} stagger={4} />
    </AbsoluteFill>
  );
};

const S5Equation = ({ dur }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const kb = usePop(0, 12), ke = usePop(5, 12), kn = usePop(s(15.4 - 14.26) - 4, 10);
  const glasses = 10;
  return (
    <AbsoluteFill style={{ opacity: fadeOut(f, dur) }}>
      <div style={{ position: 'absolute', top: 290, left: 65, width: 864, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 30 }}>
        <Img src={staticFile('bag.png')} style={{ height: 430, opacity: Math.min(1, kb * 1.5), transform: `translateY(${(1 - kb) * 80}px) rotate(${(1 - kb) * -8}deg)`,
          filter: 'drop-shadow(0 26px 30px rgba(0,0,0,.25))' }} />
        <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 120, color: RED, opacity: ke, transform: `scale(${ke})` }}>=</div>
        <div style={{ textAlign: 'center', opacity: Math.min(1, kn * 1.4), transform: `scale(${0.6 + 0.4 * kn})`, width: 250 }}>
          <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 190, color: '#1E3FA0', lineHeight: .9, letterSpacing: -8 }}>10</div>
          <div style={{ fontFamily: SANS, fontWeight: 900, fontSize: 48, color: INK, letterSpacing: 6 }}>LITRE</div>
        </div>
      </div>
      {/* the 1 kg tag on the bag */}
      <div style={{ position: 'absolute', top: 690, left: CX - 330, background: INK, color: '#fff', fontFamily: SANS, fontWeight: 900,
        fontSize: 34, padding: '6px 20px', borderRadius: 14, opacity: kb, transform: `rotate(-6deg) scale(${kb})` }}>1 KG</div>
      {/* glasses fill in */}
      <div style={{ position: 'absolute', top: 800, left: CX - 390, width: 780, height: 260, background: '#fff', borderRadius: 34,
        boxShadow: '0 24px 60px rgba(30,35,30,.14)', display: 'flex', flexWrap: 'wrap', alignContent: 'center', justifyContent: 'center', gap: '18px 46px', padding: '0 70px' }}>
        {Array.from({ length: glasses }).map((_, i) => {
          const g = spring({ frame: f - (s(15.4 - 14.26) - 6 + i * 2), fps, config: { damping: 12, stiffness: 200 } });
          const fill = interpolate(f, [s(15.4 - 14.26) + i * 2, s(15.4 - 14.26) + i * 2 + 10], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' });
          return (
            <div key={i} style={{ width: 74, height: 96, position: 'relative', opacity: Math.min(1, g * 1.5), transform: `translateY(${(1 - g) * 20}px)` }}>
              <div style={{ position: 'absolute', inset: 0, border: '5px solid #D9DDD6', borderTop: 'none', borderRadius: '6px 6px 18px 18px',
                clipPath: 'polygon(0 0,100% 0,88% 100%,12% 100%)', background: '#F7F8F5', overflow: 'hidden' }}>
                <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: `${fill * 82}%`, background: 'linear-gradient(#FFFDF4,#F4EED8)' }} />
              </div>
            </div>
          );
        })}
      </div>
      <UrduLine top={1120} size={62} parts={[
        { t: 'ایک کلو پاؤڈر،', at: 2 }, { t: 'دس لیٹر', c: RED, at: s(15.4 - 14.26) }, { t: 'دودھ!', at: s(15.4 - 14.26) + 4 },
      ]} />
      <div style={{ position: 'absolute', top: 1335, left: CX - 140, width: 280, textAlign: 'center', background: GREEN, color: '#fff',
        fontFamily: SANS, fontWeight: 900, fontSize: 26, letterSpacing: 2, padding: '8px 0', borderRadius: 30, opacity: kn, transform: `scale(${kn})` }}>
        1 KG = 10 LITRE
      </div>
    </AbsoluteFill>
  );
};

const Graph = ({ delay }) => {
  const f = useCurrentFrame();
  const k = usePop(delay, 14);
  const p = interpolate(f, [delay + 4, delay + 30], [0, 1], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic) });
  const L = 900;
  return (
    <div style={{ position: 'absolute', top: 1130, left: CX - 390, width: 780, height: 170, background: '#fff', borderRadius: 26,
      boxShadow: '0 20px 50px rgba(30,35,30,.14)', opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 40}px)` }}>
      <svg width={780} height={170} style={{ position: 'absolute', inset: 0 }}>
        <path d="M40 140 C 260 135, 420 120, 560 80 S 720 25, 745 20" stroke={RED} strokeWidth={9} fill="none" strokeLinecap="round"
          strokeDasharray={L} strokeDashoffset={L * (1 - p)} />
        <circle cx={40} cy={140} r={9} fill={RED} />
      </svg>
      <div style={{ position: 'absolute', left: 34, bottom: 8, fontFamily: SANS, fontWeight: 800, fontSize: 16, letterSpacing: 3, color: '#8A8A8A' }}>WEIGHT ↑</div>
    </div>
  );
};

const S6Growth = ({ dur }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ opacity: fadeOut(f, dur) }}>
      <UrduLine top={262} size={50} parts={[
        { t: 'جانور' }, { t: 'شوق سے', c: GREEN }, { t: 'پیے،' },
        { t: 'تیزی سے', c: GREEN, at: s(18.24 - 16.62) }, { t: 'بڑھے!', at: s(18.24 - 16.62) + 4 },
      ]} stagger={4} />
      <Window src="goats.mp4" from={2.6} top={470} w={780} h={620} delay={2} zoom={[1.05, 1.12]} objectPosition="50% 45%" />
      <Graph delay={s(18.24 - 16.62) - 6} />
    </AbsoluteFill>
  );
};

const S7End = () => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const kb = spring({ frame: f - 3, fps, config: { damping: 13, stiffness: 140 } });
  const p1 = usePop(14, 11), p2 = usePop(19, 11);
  const float = Math.sin(f / 18) * 6;
  const pill = (k, bg, txt) => (
    <div style={{ background: bg, color: '#fff', fontFamily: SANS, fontWeight: 900, fontSize: 28, letterSpacing: 1.5, padding: '10px 26px',
      borderRadius: 40, opacity: k, transform: `scale(${k})`, boxShadow: '0 10px 24px rgba(0,0,0,.15)' }}>{txt}</div>
  );
  return (
    <AbsoluteFill>
      <Wordmark top={272} size={100} />
      {/* soft disc behind the bag */}
      <div style={{ position: 'absolute', top: 470, left: CX - 330, width: 660, height: 660, borderRadius: '50%',
        background: 'radial-gradient(circle, rgba(255,255,255,1) 0%, rgba(255,255,255,0.6) 50%, rgba(255,255,255,0) 72%)', opacity: kb }} />
      <Img src={staticFile('bag.png')} style={{ position: 'absolute', top: 430 + (1 - kb) * 160 + float, left: CX - 258, height: 720,
        transform: `scale(${0.85 + 0.15 * kb})`, opacity: Math.min(1, kb * 1.4), filter: 'drop-shadow(0 34px 40px rgba(0,0,0,.28))' }} />
      <div style={{ position: 'absolute', top: 1150, left: 65, width: 864, display: 'flex', justifyContent: 'center', gap: 22 }}>
        {pill(p1, GOLD, '28% MILK FAT')}{pill(p2, GREEN, '34% PROTEIN')}
      </div>
      <UrduLine top={1238} size={66} delay={s(20.6 - 19.36)} parts={[
        { t: 'قربانی کا جانور' }, { t: 'بھرپور!', plate: true, at: 6 },
      ]} />
    </AbsoluteFill>
  );
};

// ---------- timeline (voice times) ----------
const T = [
  [0, 5.26, S1Hook], [5.26, 6.42, S2Brand], [6.42, 10.82, S3Fat], [10.82, 14.26, S4Protein],
  [14.26, 16.62, S5Equation], [16.62, 19.36, S6Growth], [19.36, 24.0, S7End],
];
export const DURATION = s(24.0);

const Main = () => (
  <AbsoluteFill style={{ background: '#EEF0EC' }}>
    <style>{fontCss}</style>
    <Canvas />
    {T.map(([a, b, C], i) => (
      <Sequence key={i} from={s(a)} durationInFrames={s(b) - s(a) + (i < T.length - 1 ? 3 : 0)}>
        <C dur={s(b) - s(a) + 3} />
      </Sequence>
    ))}
    <Header />
  </AbsoluteFill>
);

const Root = () => (
  <Composition id="Main" component={Main} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
);
registerRoot(Root);
