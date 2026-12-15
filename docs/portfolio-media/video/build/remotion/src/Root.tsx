import { Composition } from "remotion";
import { Main, Square, Loop, FRAMES } from "./Rotere";

// rotere on norns: the real screen, one frame per 1/30 s, recorded from the script
// itself (frames.lua), inside Grey Area's drawn norns. Silent.
export const Root = () => (
  <>
    <Composition id="rotere" component={Main} durationInFrames={600} fps={30} width={1920} height={1080} />
    <Composition id="rotere-square" component={Square} durationInFrames={600} fps={30} width={1080} height={1080} />
    <Composition id="rotere-loop" component={Loop} durationInFrames={150} fps={30} width={1920} height={1080} />
  </>
);

export { FRAMES };
