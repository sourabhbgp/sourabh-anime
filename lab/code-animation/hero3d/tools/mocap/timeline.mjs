// The performance, as CMU segments on a timeline. Times in seconds; a move plays source time from..to at real speed.
// arm: 'R' or 'L' (rig arm) or omit for both. mirror: play the performer's other arm. fi, fo: blend in and out.
// pp: [a, b] after source time b, drift back and forth inside a..b until `dur` is used up (a living hold, no frozen arm).
// theta: added to the elbow flex (radians), to fit a hand to OUR head. Credits and licences: notes/mocap.md.
const open = { open: 0.75, relaxed: 0.25 }, soft = { relaxed: 0.85, open: 0.15 }, rel = { relaxed: 1 };

const WAVE = 1.15, POINT = 3.9, THUMB = 6.75, CHIN = 9.3, TALK = 12.5, SHRUG = 16.75;

export const TIMELINE = {
  dur: 18.5,
  idle: { clip: '18_08', from: 1, to: 9.5 },
  moves: [
    { t: WAVE, clip: '111_37', from: 0, to: 2.35, arm: 'R', fi: 0.5, fo: 0.38 },
    { t: POINT + 0.55, clip: '80_14', from: 12.15, to: 14.2, arm: 'L', mirror: true, fi: 0.45, fo: 0.35 },
    { t: THUMB + 0.2, clip: '80_14', from: 6.85, to: 8.6, arm: 'R', fi: 0.42, fo: 0.38, thumbUpR: true, thetaR: -0.4 },
    { t: CHIN - 0.15, clip: '74_12', from: 0.85, to: 2.9, dur: 3.15, pp: [2.2, 2.9], fi: 0.55, fo: 0.45, thetaR: -0.3 },
    { t: TALK, clip: '19_08', from: 3.6, to: 5.7, fi: 0.4, fo: 0.5 },
    { t: TALK + 1.6, clip: '19_08', from: 9.5, to: 11.9, fi: 0.5, fo: 0.38 },
    { t: SHRUG, clip: '18_08', from: 16.3, to: 17.3, fi: 0.15, fo: 0.2, shrug: 0.6 },
  ],
  hands: {
    R: [[WAVE + 0.1, open], [WAVE + 2.1, rel], [THUMB + 0.5, { thumbsUp: 1 }], [THUMB + 2.1, rel], [CHIN + 0.4, { grip: 1 }], [CHIN + 2.7, rel], [TALK + 0.1, soft], [SHRUG, { open: 0.6, relaxed: 0.4 }], [SHRUG + 0.9, rel]],
    L: [[POINT + 0.75, { point: 1 }], [POINT + 2.3, rel], [TALK + 0.1, soft], [SHRUG, { open: 0.6, relaxed: 0.4 }], [SHRUG + 0.9, rel]],
  },
  beats: [['wave', WAVE - 0.1], ['point', POINT - 0.1], ['thumb', THUMB - 0.1], ['chin', CHIN - 0.1], ['talk', TALK - 0.1], ['shrug', SHRUG - 0.1]],
  talk: [TALK + 0.1, TALK + 4.1],
  mouth: [[WAVE, WAVE + 2.3, 'relaxed'], [THUMB, THUMB + 2.4, 'relaxed']],
  credits: ['CMU Graphics Lab Motion Capture Database, mocap.cs.cmu.edu (NSF EIA-0196217), not for resale even converted; BVH conversion by Bruce Hahne'],
};
