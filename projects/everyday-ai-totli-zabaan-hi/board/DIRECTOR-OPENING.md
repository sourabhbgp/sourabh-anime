# Opening: director note

## His idea, read precisely
"Top to bottom, through the window, at 45 degrees" = a **crane down and in**: the camera starts high, at canopy and
roof level, looks down on the house, then drops diagonally toward the window and passes through the glass.

## Top 3 (most cinematic on a phone)
1. **Crane down through the canopy (winner).** Soft dark leaves fill the top of the frame and part as the camera drops
   onto the lit window. Depth plus a reveal reads as film on a small screen.
2. **Glide past the gate.** Gate bars slide across the foreground, then the camera turns into a push. It has strong
   parallax, but the sideways move fights the straight-in dive and needs one more drawing.
3. **Straight frontal push (current).** Clean but flat. Its eye level does not match the high-angle room.

## Winner, with one change: 30 to 35 degrees down, not 45
K-03t1 already looks down on the bed and tray, so a high exterior lines up with it and the pass through the glass
reads as one camera. A true 45 squashes the window to a slot about 0.7 of its height, and the room behind it is lost
at phone size.

**Against the ending:** same house, same frontal axis, different height. We come in high, looking down on a helpless
house, and leave at eye level in morning light. A bookend with an arc, not a repeat.

## The shot
- **0.00, already moving:** blurred leaves cover the top 40 percent. The parapet shows in the upper third. The lit
  window sits at centre x 0.45, y 0.62, width 0.35 of the frame, with both figures readable on frame 0.
- **0.0 to 1.5** ("Khana kyun nahi kha rahi ho aap?"): the camera descends and pushes in. The leaves rise out fastest and sharpen slightly as they go, for a rack-focus feel. The window climbs
  to the centre and grows to 0.75 of the frame width.
- **1.5 to 2.4** ("Dawai bhi khaani hai!"): the window frame grows past the frame edges. The wall scales faster than
  the room behind it (parallax).
- **2.4 to 2.9:** ease out onto the exact K-03t1 framing.
- **2.9 to 3.27:** a 1 to 2 percent drift, then the cut to her hand.

## Drawings: layers, never a blend of the room
The flickers came from crossfading two drawings of the room. Here the room is ONE plate behind window holes.

- **D1, exterior master (new, tall, highest resolution):** the S9-house design (pink single storey, parapet with
  square holes, window left of the porch, gate right), late-afternoon gold light. Camera about 6 m up, looking down
  30 to 35 degrees, normal lens. Panes drawn as one flat plain colour with nothing inside, then cut to
  alpha. The inner jamb depth and sill shadow are drawn.
- **D2, near exterior (new):** the same wall and window from the same angle, with the window 0.7 of the frame width
  and centred, panes flat. Align D2 to D1 on the window corners and sill
 , then crossfade over 10 frames at 1.0 to 1.3 s while the leaves cross. Only the wall changes in that blend.
- **D3, room plate:** K-03t1 outpainted sideways to about square (curtain wall to the left, door to the right, a
  little ceiling), with the K-03t1 pixels unchanged in the centre. It lands exactly on the K-03t1 crop at 2.9 s.
- **D4, leaves (new, cutout PNG):** dark-gold branches, a soft gaussian blur that eases off as they rise out of frame.
- **Glass layer (no drawing):** a sky and leaf reflection at 15 percent opacity over the panes, fading to 0 on the
  pass-through.

All layers move in one camera rig. Keyframes are frame-exact, and opacity changes by at most 0.15 per frame.

## Risks
- **Angle mismatch** between the exterior and the room (about 25 degrees). If it shows, lower D1 toward 25 degrees;
  do not redraw the room.
- **A mullion on her eyes** at around 1.5 s. Check frame by frame and nudge the window position.
- **The hook dies** if frame 0 shows only leaves and roof.
