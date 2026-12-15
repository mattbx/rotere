import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from "remotion";

/** recorded screen frames in public/frames (f0001.png ...), 128 x 64 each */
export const FRAMES = 609;
const BG = "#e9e7e3"; // the promo images' flat warm grey
const DEVICE = { w: 4560, h: 2988 }; // public/device.png: Grey Area's black norns, screen blank
// the screen's glass in the device picture, as fractions of its width and height
const GLASS = { x: 0.09459, y: 0.58525, w: 0.40633, h: 0.31006 };
const SCREEN_CENTRE = { x: GLASS.x + GLASS.w / 2, y: GLASS.y + GLASS.h / 2 };

const frameSrc = (i: number) => staticFile(`frames/f${String(Math.min(Math.max(i, 1), FRAMES)).padStart(4, "0")}.png`);

const Screen: React.FC<{ index: number; opacity?: number }> = ({ index, opacity = 1 }) => (
  <Img
    src={frameSrc(index)}
    style={{
      position: "absolute",
      left: `${GLASS.x * 100}%`,
      top: `${GLASS.y * 100}%`,
      width: `${GLASS.w * 100}%`,
      height: `${GLASS.h * 100}%`,
      imageRendering: "pixelated",
      opacity,
    }}
  />
);

/** the norns, `width` px wide, with the point `focus` (fractions of the device) at the stage's centre */
const Norns: React.FC<{
  width: number;
  focus: { x: number; y: number };
  stage: { w: number; h: number };
  index: number;
  blend?: { index: number; opacity: number };
}> = ({ width, focus, stage, index, blend }) => {
  const height = (width * DEVICE.h) / DEVICE.w;
  return (
    <div
      style={{
        position: "absolute",
        width,
        height,
        left: stage.w / 2 - focus.x * width,
        top: stage.h / 2 - focus.y * height,
        filter: `drop-shadow(0 ${width * 0.02}px ${width * 0.035}px rgba(0, 0, 0, 0.32))`,
      }}
    >
      <Img src={staticFile("device.png")} style={{ position: "absolute", inset: 0, width: "100%", height: "100%" }} />
      <Screen index={index} />
      {blend && blend.opacity > 0 ? <Screen index={blend.index} opacity={blend.opacity} /> : null}
    </div>
  );
};

const ease = Easing.inOut(Easing.cubic);

/** 20 s: the light (Paper) norns, framed exactly as rotere-promo-cover.png (1280 x 854,
 * the device 780 px wide, centred, 8 px above the middle), the screen playing, no camera
 * move. public/cover-light.png is that cover's background, shadow and device with a blank
 * screen, at 2x: render with --scale=2. */
const COVER = { w: 1280, h: 854, device: { x: 250, y: 163.5, w: 780, h: 511 } };
export const Main: React.FC = () => {
  const f = useCurrentFrame();
  const d = COVER.device;
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      <Img src={staticFile("cover-light.png")} style={{ position: "absolute", inset: 0, width: COVER.w, height: COVER.h }} />
      <div style={{ position: "absolute", left: d.x, top: d.y, width: d.w, height: d.h }}>
        <Screen index={f + 1} />
      </div>
    </AbsoluteFill>
  );
};

/** the same 20 s, square, framed on the screen throughout */
export const Square: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      <Norns width={900 / GLASS.w} focus={SCREEN_CENTRE} stage={{ w: 1080, h: 1080 }} index={f + 1} />
    </AbsoluteFill>
  );
};

/** 5 s loop for covers: eight balls tumbling, close on the screen. The last 10 frames of
 * the stretch fade under its first ones, so the end runs into the start. */
const LOOP = { start: 100, length: 150, fade: 10 };
export const Loop: React.FC = () => {
  const f = useCurrentFrame();
  const fadeOut = f < LOOP.fade ? 1 - f / LOOP.fade : 0;
  return (
    <AbsoluteFill style={{ backgroundColor: BG }}>
      <Norns
        width={1500 / GLASS.w}
        focus={SCREEN_CENTRE}
        stage={{ w: 1920, h: 1080 }}
        index={LOOP.start + f}
        blend={{ index: LOOP.start + LOOP.length + f, opacity: fadeOut }}
      />
    </AbsoluteFill>
  );
};
