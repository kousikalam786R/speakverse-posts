import React from "react";
import {
  AbsoluteFill,
  CalculateMetadataFunction,
  Easing,
  Img,
  Sequence,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { Audio } from "@remotion/media";
import { loadFont } from "@remotion/fonts";

// ---------- Brand ----------
const BLUE = "#23417A"; // deep SpeakVerse blue
const NAVY = "#1D1D1F"; // ink
const YELLOW = "#F6E8BF"; // butter highlighter
const SAGE = "#D5E4D0";
const PEACH = "#F6DCCD";
const CREAM = "#F4EBDD";
const BG = "#FBF8F1";
const PAPER = {
  backgroundColor: BG,
  backgroundImage:
    "linear-gradient(#ECE5D8 2px, transparent 2px), linear-gradient(90deg, #ECE5D8 2px, transparent 2px)",
  backgroundSize: "60px 60px",
} as const;
const FONT = "Lora";
const DISPLAY = "Fraunces";

loadFont({ family: FONT, url: staticFile("fonts/lora-latin-400-normal.woff2"), weight: "400" });
loadFont({ family: FONT, url: staticFile("fonts/lora-latin-500-normal.woff2"), weight: "500" });
loadFont({ family: FONT, url: staticFile("fonts/lora-latin-600-normal.woff2"), weight: "700" });
loadFont({ family: FONT, url: staticFile("fonts/lora-latin-400-italic.woff2"), weight: "400", style: "italic" });
loadFont({ family: DISPLAY, url: staticFile("fonts/fraunces-latin-800-normal.woff2"), weight: "800" });
loadFont({ family: DISPLAY, url: staticFile("fonts/fraunces-latin-900-normal.woff2"), weight: "900" });

// ---------- Data ----------
export type Item = {
  image: string; // file in public/, e.g. "objects/key.svg"
  word: string; // "Umbrella"
  ipa: string; // "/ʌmˈbrel.ə/"
  answer: string; // "It's an umbrella."
  tip?: string; // optional short note, e.g. "Always plural!"
};

export type WhatIsThisProps = {
  title: string; // intro hook
  subtitle: string;
  items: Item[];
  outroTitle: string;
  outroCta: string;
};

// ---------- Timing (seconds) ----------
const INTRO = 3;
const ROUND = 4.6;
const REVEAL_AT = 2.4; // seconds into a round
const OUTRO = 4;

export const calculateWhatIsThisMetadata: CalculateMetadataFunction<WhatIsThisProps> = ({
  props,
}) => {
  const fps = 30;
  return {
    durationInFrames: Math.round((INTRO + props.items.length * ROUND + OUTRO) * fps),
    fps,
  };
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// ---------- Shared pieces ----------
const Logo: React.FC<{ size?: number; dark?: boolean }> = ({ size = 76, dark = true }) => (
  <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
    <div
      style={{
        width: size,
        height: size,
        borderRadius: size * 0.26,
        background: "#FFFFFF",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        boxShadow: "0 6px 18px rgba(11,31,58,0.12)",
      }}
    >
      <Img src={staticFile("logo.png")} style={{ width: size * 0.78, height: size * 0.78, objectFit: "contain" }} />
    </div>
    <span style={{ fontSize: size * 0.5, fontWeight: 800, fontFamily: DISPLAY, color: dark ? BLUE : CREAM }}>SpeakVerse</span>
  </div>
);

// ---------- Intro ----------
const Intro: React.FC<{ title: string; subtitle: string; count: number }> = ({ title, subtitle, count }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: BLUE, padding: "180px 90px", justifyContent: "center", gap: 48 }}>
      <div
        style={{
          alignSelf: "flex-start",
          background: YELLOW,
          color: NAVY,
          fontWeight: 500,
          fontSize: 50,
          padding: "10px 30px 14px",
          borderRadius: 18,
          opacity: interpolate(frame, [0, 0.4 * fps], [0, 1], clamp),
        }}
      >
        English quiz · {count} words
      </div>
      <div
        style={{
          fontSize: 118,
          lineHeight: 1.05,
          fontWeight: 900,
          fontFamily: DISPLAY,
          color: CREAM,
          letterSpacing: -1,
          opacity: interpolate(frame, [0.15 * fps, 0.6 * fps], [0, 1], clamp),
          translate: interpolate(frame, [0.15 * fps, 0.8 * fps], ["0px 60px", "0px 0px"], {
            ...clamp,
            easing: Easing.bezier(0.16, 1, 0.3, 1),
          }),
        }}
      >
        {title}
      </div>
      <div
        style={{
          fontSize: 52,
          lineHeight: 1.35,
          color: "#C9D4EA",
          fontStyle: "italic",
          opacity: interpolate(frame, [0.6 * fps, 1.1 * fps], [0, 1], clamp),
        }}
      >
        {subtitle}
      </div>
    </AbsoluteFill>
  );
};

// ---------- One round ----------
const Round: React.FC<{ item: Item; index: number; total: number }> = ({ item, index, total }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const reveal = REVEAL_AT * fps;
  const revealed = frame >= reveal;
  const secsLeft = Math.max(1, Math.ceil((reveal - frame) / fps));

  return (
    <AbsoluteFill style={{ ...PAPER, padding: "150px 90px 160px", alignItems: "center" }}>
      {/* top bar: counter + logo */}
      <div style={{ width: "100%", display: "flex", justifyContent: "space-between", alignItems: "center" }}>
        <div
          style={{
            background: SAGE,
            color: NAVY,
            fontSize: 46,
            fontWeight: 500,
            padding: "8px 28px 12px",
            borderRadius: 16,
          }}
        >
          {index + 1} / {total}
        </div>
        <Logo size={70} />
      </div>

      {/* object card */}
      <div
        style={{
          marginTop: 70,
          width: 820,
          height: 820,
          borderRadius: 64,
          background: "#FFFFFF",
          boxShadow: "0 24px 60px rgba(35,65,122,0.14)",
          rotate: "-2deg",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          scale: interpolate(frame, [0, 0.45 * fps], [0.6, 1], {
            ...clamp,
            easing: Easing.spring({ damping: 12 }),
            output: "perceptual-scale",
          }),
          opacity: interpolate(frame, [0, 0.2 * fps], [0, 1], clamp),
        }}
      >
        <Img
          src={staticFile(item.image)}
          style={{
            width: 560,
            height: 560,
            objectFit: "contain",
            rotate: interpolate(frame, [0, 0.6 * fps, 1.2 * fps], ["-8deg", "4deg", "0deg"], clamp),
          }}
        />
      </div>

      {/* question / answer zone */}
      <div style={{ marginTop: 70, width: "100%", height: 420, position: "relative" }}>
        {/* question */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            gap: 34,
            opacity: interpolate(frame, [reveal - 4, reveal + 2], [1, 0], clamp),
          }}
        >
          <div style={{ fontSize: 120, fontWeight: 900, fontFamily: DISPLAY, color: BLUE, letterSpacing: -1 }}>What is this?</div>
          <div style={{ display: "flex", alignItems: "center", gap: 30 }}>
            <div
              style={{
                width: 120,
                height: 120,
                borderRadius: 999,
                background: YELLOW,
                color: NAVY,
                fontSize: 64,
                fontWeight: 700,
                display: "flex",
                alignItems: "center",
                justifyContent: "center",
              }}
            >
              {revealed ? 0 : secsLeft}
            </div>
            <div style={{ width: 520, height: 24, borderRadius: 999, background: "#DCE8F8", overflow: "hidden" }}>
              <div
                style={{
                  height: "100%",
                  background: BLUE,
                  width: interpolate(frame, [0.3 * fps, reveal], ["100%", "0%"], clamp),
                }}
              />
            </div>
          </div>
        </div>

        {/* answer */}
        <div
          style={{
            position: "absolute",
            inset: 0,
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            gap: 16,
            opacity: interpolate(frame, [reveal, reveal + 0.25 * fps], [0, 1], clamp),
            translate: interpolate(frame, [reveal, reveal + 0.45 * fps], ["0px 50px", "0px 0px"], {
              ...clamp,
              easing: Easing.bezier(0.16, 1, 0.3, 1),
            }),
          }}
        >
          <div style={{ fontSize: 140, fontWeight: 900, fontFamily: DISPLAY, color: BLUE, letterSpacing: -1, lineHeight: 1.05 }}>
            {item.word}
          </div>
          <div style={{ fontSize: 50, color: "#5B5B60", fontStyle: "italic" }}>{item.ipa}</div>
          <div
            style={{
              marginTop: 18,
              background: SAGE,
              borderRadius: 18,
              padding: "12px 34px 16px",
              fontSize: 56,
              color: NAVY,
            }}
          >
            “{item.answer}”
          </div>
          {item.tip ? (
            <div style={{ marginTop: 14, fontSize: 48, color: NAVY, background: PEACH, borderRadius: 16, padding: "8px 28px 12px" }}>{item.tip}</div>
          ) : null}
        </div>
      </div>

      {/* sounds */}
      <Audio src={staticFile("sfx/pop.wav")} volume={0.8} />
      {[1, 2].map((s) => (
        <Sequence key={s} from={Math.round(reveal - s * fps)} durationInFrames={5} layout="none">
          <Audio src={staticFile("sfx/tick.wav")} volume={0.7} />
        </Sequence>
      ))}
      <Sequence from={Math.round(reveal)} durationInFrames={Math.round(1.2 * fps)} layout="none">
        <Audio src={staticFile("sfx/ding.wav")} volume={0.55} />
      </Sequence>
    </AbsoluteFill>
  );
};

// ---------- Outro ----------
const Outro: React.FC<{ title: string; cta: string; total: number }> = ({ title, cta, total }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ background: BLUE, padding: "180px 90px", justifyContent: "center", gap: 56 }}>
      <div
        style={{
          fontSize: 116,
          lineHeight: 1.05,
          fontWeight: 900,
          fontFamily: DISPLAY,
          color: CREAM,
          letterSpacing: -1,
          opacity: interpolate(frame, [0, 0.4 * fps], [0, 1], clamp),
        }}
      >
        {title}
      </div>
      <div
        style={{
          alignSelf: "flex-start",
          background: YELLOW,
          color: NAVY,
          fontSize: 58,
          fontWeight: 500,
          padding: "14px 36px 18px",
          borderRadius: 20,
          whiteSpace: "nowrap",
          scale: interpolate(frame, [0.3 * fps, 0.8 * fps], [0.7, 1], {
            ...clamp,
            easing: Easing.spring({ damping: 10 }),
            output: "perceptual-scale",
          }),
          opacity: interpolate(frame, [0.3 * fps, 0.5 * fps], [0, 1], clamp),
        }}
      >
        Comment your score: 0–{total}
      </div>
      <div style={{ fontSize: 50, lineHeight: 1.4, color: "#C9D4EA", fontStyle: "italic" }}>{cta}</div>
      <div style={{ marginTop: 40, opacity: interpolate(frame, [0.8 * fps, 1.2 * fps], [0, 1], clamp) }}>
        <Logo size={96} dark={false} />
      </div>
    </AbsoluteFill>
  );
};

// ---------- Full video ----------
export const WhatIsThis: React.FC<WhatIsThisProps> = ({ title, subtitle, items, outroTitle, outroCta }) => {
  const { fps } = useVideoConfig();
  return (
    <AbsoluteFill style={{ fontFamily: FONT, ...PAPER }}>
      <Sequence name="Intro" durationInFrames={INTRO * fps}>
        <Intro title={title} subtitle={subtitle} count={items.length} />
        <Audio src={staticFile("sfx/whoosh.wav")} volume={0.6} />
      </Sequence>
      {items.map((item, i) => (
        <Sequence
          key={item.word}
          name={`Round ${i + 1}: ${item.word}`}
          from={Math.round((INTRO + i * ROUND) * fps)}
          durationInFrames={Math.round(ROUND * fps)}
        >
          <Round item={item} index={i} total={items.length} />
        </Sequence>
      ))}
      <Sequence name="Outro" from={Math.round((INTRO + items.length * ROUND) * fps)} durationInFrames={OUTRO * fps}>
        <Outro title={outroTitle} cta={outroCta} total={items.length} />
        <Audio src={staticFile("sfx/whoosh.wav")} volume={0.6} />
      </Sequence>
    </AbsoluteFill>
  );
};
