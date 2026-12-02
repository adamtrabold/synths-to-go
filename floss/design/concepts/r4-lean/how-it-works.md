# LEAN: how it works (systems, idea level), round 4

2026-12-02. PROPOSAL. Owner 12:54, verbatim: "i like the idea of sill -- you could have elastic bands on the back you could stretch around a controller even to attach them. how might we make it more distinctive?" Director's direction B. The slab is SILL's at **D 105** (one driver, eng option C ≈ 120 cm³). [calc] = my arithmetic (`/tmp/r4/calc.py`, throwaway). Mass 0.8 kg and COM at mid-section are ESTIMATES. UNVERIFIED = needs eng or a trial.

## The idea
The end view is a **parallelogram**. Draw SILL in its tilted pose with its front and back faces plumb, then set it down flat: the faces rake back by the tilt angle. One flip of the bar and the slab stands with its front and back dead vertical and only the plate sloping. **The silhouette is the tilt**, and the rake isn't picked: it equals the bar's angle.

## Correction to the steer (it matters for the drawing)
The steer asks for two things that can't both be true: "flat, its front edge reaching over the controller" and "on the bar, the back face dead vertical".
- Lifting the back by θ tips every face **forward** by θ.
- So to land plumb when tilted, the faces must lean **back** by θ when flat. The top edge sits 6.2 *behind* the base edge, at the front and at the back.
- If the top reached forward instead, tilting would double the lean to ≈ 20°.
- **Draw it with the top shifted back.** Flat, it reads as a slab leaning back, like a lectern's front. Tilted, it reads as a plumb block with a sloped lid.

## Structure [calc]
- **Section:** a parallelogram, base 105, height 35, faces raked θ ≈ 10.1°, shift s = 35 · tan θ ≈ **6.2**.
- **Overall flat:** 280 × **111.2** × 35. Footprint 280 × 105.
- **Inside:** the same section area as SILL's 105 × 35, so the same volume. The stack (eng r3 §1: cells 2–9.5, board 12–16.5, deck 23–25, knob tops 34, rim 35) shifts back with height: ≈ 4.2 at the deck, ≈ 2.5 at the board.
- **The bar:** SILL's, unchanged: ≈ 236 × 17.5 × 3.5, flush in the base's rear band (y ≈ 85–103), with two knuckles (x ≈ 30 / 250), a flexure detent and a past-90° stop.
- **Corners:** n 5 plan corners and family edge radii, unchanged. The obtuse corner (front-top) and the acute corner (back-top) get the same radius so the rake reads as a lean, not a skew. That's visual's call.

## The angle, from its parts
θ = asin(h / (D − 5)) with h = T/2 = 17.5 and D = 105, so **θ ≈ 10.1°**. The rake is the same θ, so one number sets both the pose and the silhouette. If D moves, both are restated.

## States and moves
| State | How | Move |
|---|---|---|
| **Flat** | on the whole base; faces lean back 10.1° | none |
| **Slightly angled** | bar down; **front and back faces plumb**; plate at 10.1° | one fingertip flip to the stop |
| **Packed** | flat, bar flush | none |

## Stability [calc, ESTIMATES]
- **Flat:**
  - The top overhangs the base's back edge by 6.2.
  - A press right on the rear rim tips it at ≈ 62 N, which is never reached.
  - Front presses land over the base.
- **Tilted:**
  - The plate's front edge sits directly above the front foot (world x 0.0), so **a wrist on the front edge can't tip it forward at any force**.
  - The plate's rear edge is at x ≈ 103.4, behind the bar's foot at ≈ 100.4. A press right on the rear rim tips it back at ≈ 127 N, which is never reached.
  - Knob presses sit well inside the base.
- **Lap and grass:** as SILL: whole base flat, or two full-width lines tilted (≈ 3.5 kPa on grass).

## Ports and speaker: nothing lost
- **Host USB-C** on the front face. Flat, the face looks 10° upward and the plug enters 10° downward; tilted, it's horizontal. A straight plug clears the table at both.
- **Jacks:** one row of 5 on the right end, in the end face's straight run (y ≈ 17.5–87.5). **Port mouth** at the left end's centroid. Neither moves.
- **Speaker:** one grille on the axis. The box keeps its volume (a parallelogram section), and the bar recess plus knuckles take ≈ 21 cm³, as SILL at D 105: OK against C's 120 cm³ in a ≈ 323 cm³ rear region (eng r3), UNVERIFIED (eng places it).

## Parts: bought vs printed
- **Printed:** the shell (two halves as SILL), the bar, the flexure detent, the TPU strips.
- **Bought:** knobs (Tayda Ø 10 × 8) and the Ø 3 steel pin, or printed-metal stubs instead. That's all.
- **Printing:** a 10° back-face overhang prints without support.

## Kill checks
- One moving part (the bar). ✓
- No leftover space: the section is the same area, just sheared. ✓
- Nothing outside the outline when packed. ✓

## Risks and owner forks
- **Owner 19:02 (GNOMON):** "I don’t like the angle on the back when laying flat. Make the base and the back 90 degrees when sitting flat."
  - LEAN meets that **only in the tilted pose**. Flat, the back rakes 10° from the base, which is the thing he disliked.
  - It's the first question to put to him. If it fails, LEAN is dead, and no tweak saves it: a back square to the base is SILL.
- "Skewed" vs "leaning" is a drawing risk, and equal corner radii are the fix.
- Packed bounding box +6 % in depth (111 vs 105).

## UNVERIFIED
- Box placement in a sheared section (eng);
- detent fatigue (as SILL);
- mass and COM.
