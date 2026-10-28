# LEG_SPEC: side-view walk legs, 12-frame step at 24 fps

For the flat cutout lead (profile facing right, rigid thigh + shin + foot, flip-flop sole, planted foot locked).
What each source taught: `NOTES.md`. Timing and poses come from the animation sources (Williams, Baxter,
AnimSchool, DrawnSean, Doodley); angles are checked against gait data (Perry). Style target: Baxter's realistic
walk with a little animation snap, not a bouncy Milt Kahl walk.

The table is not hand-typed: `tools/spec_solve.py` solves it on this rig's own sizes (near leg: thigh 338,
shin 224, ankle 54/89 above the heel, ball 149 and toe 211 ahead of the heel, step 501 px) so that the planted
foot is locked, the hip comes from what the stance legs can reach, and the swing foot lands exactly on the next
strike. Output: `spec_numbers.json`. Solving frame by frame leaves 1 to 3 deg wobbles; smooth them, keep the shape.

## Conventions
- Frame 1 = leg A heel strike. Animation keys: 1 contact, 4 down, 7 passing, 10 up, 13 contact (leg B strikes).
- Leg B at frame k = leg A at frame k + 12 (the other step is the same table shifted by 12).
- Thigh: hip to knee, deg from straight down, + = forward. Knee: flex, 0 = straight, always forward.
- Shin = thigh minus knee. Sole: foot (heel to toe) against the floor, + = toes up.
- Ankle = sole minus shin, + = toes toward the shin (dorsiflexion).
- Heights in % of leg length (hip to floor 634 px here, so 1 % = 6.3 src px). Hip in src px above the floor.

## Leg A, full cycle (leg B = same rows shifted by 12)

| f | key | thigh | knee | shin | sole | ankle | foot state | heel % | toe % | hip px | hip % (low 0, high 100) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CONTACT | +23 | 2 | +21 | +18 | -3 | heel | 0.0 | 10.3 | 621 | 6 |
| 2 | down (realistic) | +26 | 14 | +12 | +7 | -5 | heel, toe slapping | 0.0 | 4.1 | 619 | 0 |
| 3 |  | +24 | 18 | +6 | 0 | -6 | flat | 0 | 0 | 621 | 5 |
| 4 | down (cartoon key) | +20 | 20 | 0 | 0 | 0 | flat | 0 | 0 | 630 | 34 |
| 5 |  | +13 | 12 | +1 | 0 | -1 | flat | 0 | 0 | 643 | 75 |
| 6 |  | +6 | 7 | -1 | 0 | +1 | flat | 0 | 0 | 649 | 95 |
| 7 | passing | +1 | 5 | -4 | 0 | +4 | flat | 0 | 0 | 650 | 100 |
| 8 |  | -3 | 4 | -7 | 0 | +7 | flat | 0 | 0 | 649 | 94 |
| 9 |  | -7 | 4 | -11 | -3 | +8 | ball, heel peels | 1.2 | 0 | 649 | 96 |
| 10 | up | -10 * | 4 | -14 | -7 | +8 | ball | 2.9 | 0 | 649 | 94 |
| 11 |  | -12 * | 17 | -29 | -11 | +16 | ball | 4.5 | 0 | 639 | 65 |
| 12 |  | -13 * | 25 | -38 | -15 | +20 | ball | 6.1 | 0 | 626 | 23 |
| 13 | CONTACT (B) | -14 * | 26 | -40 | -22 | +18 | ball, heel high | 8.6 | 0 | 621 | 6 |
| 14 |  | -14 | 31 | -45 | -30 * | +14 | toes bent, on the toe tip | 13.6 | 0 | 619 | 0 |
| 15 |  | -15 | 38 | -53 | -40 * | +13 | toe tip | 18.0 | 0 | 621 | 5 |
| 16 | toe-off | -12 | 45 | -57 | -50 | +7 | toe tip, last frame on the floor | 25.4 | 0 | 630 | 34 |
| 17 |  | -3 | 58 | -61 | -45 | +16 | air, foot hangs toe down | 27.0 | 3.5 | 643 | 75 |
| 18 |  | +8 | 63 | -55 | -32 | +23 | air, knee peak, heel highest behind | 22.0 | 4.4 | 649 | 95 |
| 19 | passing (B) | +16 | 57 | -41 | -18 | +23 | air, foot beside the stance ankle | 14.0 | 3.7 | 650 | 100 |
| 20 |  | +18 | 39 | -21 | -6 | +15 | air, lowest toe | 5.5 | 2.0 | 649 | 94 |
| 21 |  | +21 | 30 | -8 | +5 | +13 | air, leg unfolding | 3.0 | 5.9 | 649 | 96 |
| 22 | up (B) | +22 | 18 | +4 | +12 | +8 | air, toes up | 2.2 | 9.1 | 649 | 94 |
| 23 |  | +21 | 3 | +17 | +17 | 0 | air, leg straight | 1.2 | 10.9 | 639 | 65 |
| 24 |  | +22 | 3 | +20 | +18 | -2 | air, about to strike | 0.4 | 10.7 | 626 | 23 |

`*` hand-smoothed. Sole: the solver gave -35 then -33 where its pivot switches from ball to toe tip. Thigh,
frames 10 to 13: the solver gave -11, -9, -10, -13 (a back-and-forth hitch as the hip drops); keep it monotonic.
`spec_numbers.json` keeps the raw solver output.

Read across both legs at the four keys:
- **Contact (1):** front leg straight (2), heel only, toes up 18. Back leg knee about 26, on the ball, heel up
  about 9 %. Hip 621.
- **Down (2 to 4):** front knee snaps to 14 the next frame and reaches 18 to 20; toe flat by frame 3. Back foot is
  on its toe tip, knee 31 to 45, and leaves the floor after frame 4. The body is lowest on frame 2 and rising by 4.
- **Passing (7):** stance leg straight (5) and vertical under the hip. Swing foot beside the stance ankle, heel up
  about 14 %, toe 2 to 4 % off the floor, knee about 57, shin pointing back.
- **Up (10):** stance leg straight (4) with the heel starting to peel. Swing leg unfolding, thigh at its most
  forward (+22), knee 18, toes coming up. Hip on its plateau.
- **Back to contact (11 to 13):** the hip drops about 28 px in 3 frames, the swing leg straightens (3) one or two
  frames before the heel hits, the stance knee starts to give.

Hip: lowest at frame 2 (619), highest from passing to up (649 to 650). Bob about 31 px = 2.1 % of height
(ours now: 58 px, 4 %). Rise over 5 frames, plateau 5 frames, fall over 3: "big down, little up" timing.

## Rules (each one is checked in DIAGNOSIS.md)

Contact and stride
- **R1. Front leg straight at contact.** Knee 0 to 5 on the strike frame. It snaps to about 14 on the next frame
  and peaks 18 to 20 by frame 3 or 4 (Williams, Wimshurst "the snap", Perry 15 to 20).
- **R2. Back leg long at contact.** Thigh behind vertical (at least -12), knee no more than about 25, heel up
  about 9 % on the ball. The two leg lines make an inverted V around the hip (Williams, Baxter, live reference).
- **R3. Strike heel 0.38 of a step ahead of the hip** (190 px here; ours 0.47 = 236 px). Further forward makes the
  front thigh swing to +35 or more and leaves no room for the back leg: the legs then work in front of the body.
- **R4. Toe slaps flat within 2 frames** of the heel strike (Baxter: the very next frame). Never ease it.

Stance leg
- **R5. The stance leg is straight from passing to up** (knee 4 to 5, frames 7 to 10). It is the leg the body
  vaults over. It never bends more than 20 while it carries the weight alone.
- **R6. The heel peels from frame 9** (about a third of the cycle), rotating about the ball. The knee stays
  straight only for frames 9 and 10; then it starts to give as the hip drops. Heel up about 3 % at the up, 9 % at
  the other contact.
- **R7. The trailing knee starts to fold two frames before the other contact**, not at passing: 17 on frame 11,
  about 25 at the other contact, then 31, 38, 45 at toe-off (frame 16, the last frame the toe touches). In ours it
  starts folding at frame 9 and is 55 at the other contact.

Swing leg
- **R8. The swing arc peaks behind the body.** Heel highest (25 to 27 %) in the 2 frames after toe-off, with the
  knee at its peak (about 60) and the foot hanging toe down (Baxter: the heel picks up high in the back).
- **R9. At passing the foot skims.** Toe 2 to 4 % above the floor, never more than about 5 % (Baxter "almost
  touching", Animator Builder "too high looks like marching").
- **R10. The leg unfolds after passing:** knee 57, 39, 30, 18, then straight (3) two frames before the strike.
  The knee leads and the shin swings out after it.
- **R11. The swing thigh peaks at about +22** and holds; it does not swing past the strike angle and retract.
- **R12. In late swing the toe never rises above its height at heel strike** (10 to 11 % here; ours reaches 21 %).
- **R13. Toes come up late and only to the strike angle:** sole -6 at frame 20, +5, +12, +17, +18 at the strike.
  No extra lift past +18.
- **R14. The swing foot keeps moving into the floor.** It eases out of toe-off; in the last frame before the strike
  it still moves at least 40 % of its fastest frame (here 49 of 124 px). Never hover then drop (Doodley).

Hip
- **R15. Hip from the legs, not legs from a hip curve.** Set the hip each frame as high as the loaded legs allow
  with their target knees (the front leg after contact, the back leg at contact), then lower it in the last 2 to 3
  frames before each strike so the straight swing leg can reach. This gives the plateau and the quick drop.
  A single cosine per step cannot do both "straight at contact" and "straight from passing to up".
- **R16. No knee pop:** an IK knee near full reach races then reverses. Keep reach at or under 0.999 and let the
  heel peel take the last length (Camporota).

Also
- Arms opposite the legs, 2 frames behind (done). Do not mirror the steps exactly: the far leg is drawn 28 px
  higher and has its own floor line (DrawnSean, Motion Design School).

## For a snappier, more "animated" walk (optional)
Williams' cartoon keys: put the down on frame 4 with the front knee 25 to 30 (hip about 8 px under the contact),
and give the swing knee about 25 at the up (frame 10) so the shin snaps forward over the last two frames. Keep
R1, R2, R8, R9 and R12 as they are; those are what read as "wrong legs".

## On twos
A 12-frame step on twos is 6 drawings: 1, 3, 5, 7, 9, 11 (each held 2 frames). Use those rows. The down falls on
3 and the up on 9. Williams: walks on 8s or 16s divide evenly on twos; 12s puts keys on thirds.
On twos the whole picture must hold, background included. If the room pans on ones while the legs hold, the
planted foot slides one frame of travel (14.5 screen px) every second frame. Keep ones (as NOTES already chose).

## Cutout tricks
- Plant the feet in world space and pose hip, thigh and shin to them (our analytic IK does this). Never put the
  bob on a parent of the feet, or the tweens dip the feet through the floor (Fabio Gioffre).
- One floor guide per foot (far foot higher) and hip guides for contact, down, passing and up. Check the planted
  foot's x is the same on every frame of its stance (DrawnSean).
- Rigid knee: keep the round knee cap (v3). For bends past about 45 deg (swing frames 16 to 19) swap in a
  bent-knee drawing with the fold at the back of the knee drawn; pros duplicate the leg as a drawing
  substitution and toggle it where the rigid piece breaks (Toon Boom forum).
- Feet: swap drawings by state rather than rotating one rigid foot: heel strike (toes up), flat, ball (heel off,
  toes flat), toe tip (foot steep, toes bent), swing (relaxed, toes slightly down). The flip-flop sole stays flat
  on the floor while the foot peels and hangs off the foot in swing (v2 already does this).
- Rigid legs look worst at the extremes (deep knee bend, steep foot at toe-off). Those frames are where the swing
  leg passes behind the stance leg, so the swaps above hide most of it.
- A puppet's line does not "boil" like a drawing, so add small life by hand (Baxter): a 1-frame foot squash on the
  down (DrawnSean), cloth lag, and steps that are not exact mirrors.
