import React from "react";
import { AbsoluteFill, Img, OffthreadVideo, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing } from "remotion";

const fontCss = `
@font-face{font-family:Aslam;src:url(${staticFile("Aslam-400.ttf")});}
@font-face{font-family:Anton;src:url(${staticFile("Anton-400.ttf")});}`;

const glass: React.CSSProperties = {
  background: "linear-gradient(160deg, rgba(255,255,255,0.22), rgba(20,20,30,0.30))",
  border: "2px solid rgba(255,255,255,0.45)",
  borderRadius: 44,
  backdropFilter: "blur(18px) saturate(1.3)",
  boxShadow: "0 30px 80px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.6)",
};

const Pill: React.FC<{ text: string; color: string }> = ({ text, color }) => (
  <div style={{ display: "inline-flex", alignItems: "center", gap: 12, padding: "10px 24px", borderRadius: 999,
    background: "rgba(15,15,20,0.55)", border: "1.5px solid rgba(255,255,255,0.35)", backdropFilter: "blur(10px)",
    color: "#fff", fontFamily: "Anton", fontSize: 34, letterSpacing: 1.5 }}>
    <span style={{ width: 16, height: 16, borderRadius: 8, background: color, boxShadow: `0 0 14px ${color}` }} />
    {text}
  </div>
);

const products = [
  { img: "hepta.png", name: "HEPTA SEF", color: "#B23BB8" },
  { img: "butter.png", name: "BUTTERY MILK", color: "#E6D21E" },
  { img: "gripe.png", name: "GRIPE WATER", color: "#3E4FC9" },
];

export const ArTest: React.FC = () => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();

  // 1) hook: 3D tilt-in from blur, then lifts away
  const hIn = spring({ frame: f, fps, config: { damping: 14, mass: 0.8 } });
  const hOut = interpolate(f, [66, 80], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  const hookStyle: React.CSSProperties = {
    position: "absolute", left: 90, width: 900, top: 250 - hOut * 500,
    transform: `perspective(1200px) rotateX(${(1 - hIn) * 55}deg) scale(${0.7 + 0.3 * hIn})`,
    filter: `blur(${(1 - hIn) * 18 + hOut * 10}px)`, opacity: Math.min(1, hIn * 1.5) * (1 - hOut),
  };

  // 2) chip in the hand zone -> tap -> flies up into a glass card
  const chipIn = spring({ frame: f - 70, fps, config: { damping: 12 } });
  const TAP = 100;
  const fly = spring({ frame: f - TAP, fps, config: { damping: 16, mass: 0.9 } });
  const ripple = interpolate(f, [TAP, TAP + 18], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const cardOut = interpolate(f, [150, 162], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.in(Easing.cubic) });
  const chipX = 540, chipY = interpolate(fly, [0, 1], [1420, 760]);
  const chipW = interpolate(fly, [0, 1], [150, 360]);

  // 3) curved carousel of three glass panels
  const carIn = spring({ frame: f - 158, fps, config: { damping: 15 } });
  const spin = interpolate(f, [158, 240], [-28, 22]);

  const bgDim = interpolate(f, [60, 100], [0.15, 0.4], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <style>{fontCss}</style>
      <OffthreadVideo src={staticFile("footage.mp4")} muted style={{ width: "100%", height: "100%", objectFit: "cover",
        filter: `contrast(1.08) saturate(0.9) brightness(${1 - bgDim})` }} />
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 40%, rgba(0,0,0,0.55) 100%)" }} />

      {f < 82 && <Img src={staticFile("hook.png")} style={hookStyle} />}

      {f >= 70 && f < 162 && (
        <>
          {/* glass card the product lands in */}
          <div style={{ ...glass, position: "absolute", left: 140, width: 800, top: 430, height: 700,
            transform: `perspective(1400px) rotateY(${(1 - fly) * -35}deg) scale(${0.6 + 0.4 * fly}) translateY(${-cardOut * 400}px)`,
            opacity: fly * (1 - cardOut), filter: `blur(${(1 - fly) * 12 + cardOut * 8}px)` }}>
            <div style={{ position: "absolute", top: 28, left: 0, right: 0, textAlign: "center" }}><Pill text="BUTTERY MILK" color="#E6D21E" /></div>
            <div style={{ position: "absolute", bottom: 40, left: 0, right: 0, textAlign: "center", direction: "rtl",
              fontFamily: "Aslam", fontSize: 92, color: "#FFD400", textShadow: "0 4px 18px rgba(0,0,0,0.6)" }}>
              وزن بڑھے گا
            </div>
          </div>
          {/* the product chip */}
          <Img src={staticFile("butter.png")} style={{ position: "absolute", width: chipW, left: chipX - chipW / 2, top: chipY - chipW * 0.7,
            transform: `scale(${chipIn}) translateY(${-cardOut * 400}px) rotate(${(1 - fly) * -8}deg)`, opacity: 1 - cardOut,
            filter: `drop-shadow(0 20px 30px rgba(0,0,0,0.6)) blur(${cardOut * 8}px)` }} />
          {/* tap ripple */}
          {f >= TAP && f < TAP + 18 && (
            <div style={{ position: "absolute", left: chipX - 160 * ripple, top: 1420 - 160 * ripple, width: 320 * ripple, height: 320 * ripple,
              borderRadius: "50%", border: "4px solid rgba(255,255,255,0.9)", opacity: 1 - ripple }} />
          )}
          {f < TAP && f >= 75 && (
            <div style={{ position: "absolute", top: 1560, left: 0, right: 0, textAlign: "center", opacity: chipIn }}>
              <Pill text="TAP" color="#ffffff" />
            </div>
          )}
        </>
      )}

      {f >= 158 && (
        <AbsoluteFill style={{ perspective: 1600 }}>
          <div style={{ position: "absolute", left: 540, top: 820, transformStyle: "preserve-3d",
            transform: `rotateY(${spin}deg) scale(${0.75 + 0.25 * carIn})`, opacity: carIn }}>
            {products.map((p, i) => {
              const a = (i - 1) * 30;
              return (
                <div key={p.name} style={{ ...glass, position: "absolute", width: 320, height: 520, left: -160, top: -260,
                  transform: `rotateY(${a}deg) translateZ(600px)`, borderRadius: 36, overflow: "hidden" }}>
                  <Img src={staticFile(p.img)} style={{ position: "absolute", left: 30, top: 60, width: 260, height: 380, objectFit: "contain",
                    filter: "drop-shadow(0 14px 20px rgba(0,0,0,0.5))" }} />
                  <div style={{ position: "absolute", bottom: 22, left: 0, right: 0, textAlign: "center" }}>
                    <Pill text={p.name} color={p.color} />
                  </div>
                </div>
              );
            })}
          </div>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};
