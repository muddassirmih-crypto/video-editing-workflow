import React from "react";
import { Composition } from "remotion";
import { ArTest } from "./ArTest";
import { MubeenReel, MUBEEN_LEN } from "./MubeenReel";
import { AbuzarReel, ABUZAR_LEN } from "./AbuzarReel";
export const Root: React.FC = () => (
  <>
    <Composition id="ArTest" component={ArTest} durationInFrames={240} fps={30} width={1080} height={1920} />
    <Composition id="MubeenReel" component={MubeenReel} durationInFrames={MUBEEN_LEN} fps={30} width={1080} height={1920} />
    <Composition id="AbuzarReel" component={AbuzarReel} durationInFrames={ABUZAR_LEN} fps={30} width={1080} height={1920} />
  </>
);
