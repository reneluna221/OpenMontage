import React from 'react';
import {Composition, AbsoluteFill, Sequence} from 'remotion';
import {FontFaces, T, C} from './common';
import {Scene1} from './Scene1';
import {Scene2} from './Scene2';
import {Scene3} from './Scene3';
import {Scene4} from './Scene4';
import {Scene5} from './Scene5';
import {Scene6, Cover} from './Scene6';

export const TOTAL = 1780; // 59.324 s · 30 fps
export const Short: React.FC = () => (
  <AbsoluteFill style={{background: C.ink}}>
    <FontFaces/>
    <Sequence from={0} durationInFrames={T(11.55)}><Scene1/></Sequence>
      <Sequence from={T(11.55)} durationInFrames={T(8.8)}><Scene2/></Sequence>
    <Sequence from={T(20.35)} durationInFrames={T(4.25)}><Scene3/></Sequence>
    <Sequence from={T(24.6)} durationInFrames={T(11.1)}><Scene4/></Sequence>
    <Sequence from={T(35.7)} durationInFrames={T(13.9)}><Scene5/></Sequence>
    <Sequence from={T(49.6)} durationInFrames={TOTAL - T(49.6)}><Scene6/></Sequence>
  </AbsoluteFill>
);
export const Root: React.FC = () => (
  <>
    <Composition id="Cover" component={Cover} durationInFrames={1} fps={30} width={1080} height={1920}/>
    <Composition id="Short" component={Short} durationInFrames={TOTAL} fps={30} width={1080} height={1920}/>
  </>
);
