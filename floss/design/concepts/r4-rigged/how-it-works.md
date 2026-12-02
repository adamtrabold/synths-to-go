# RIGGED (SOLES): how it works (systems, idea level), round 4

2026-12-02. PROPOSAL. Owner 12:54, verbatim: "i like the idea of sill -- you could have elastic bands on the back you could stretch around a controller even to attach them. how might we make it more distinctive?" His bands are one possibility (CLAUDE.md item 5). Here they're tested alongside shock cord and a bar clasp. Director's direction D. The slab is SILL's at **D 105** (one driver, option C). [calc] mine; mass and COM ESTIMATES; UNVERIFIED as marked.

**Randomness (`secrets`):** "rock climbing" + "Do nothing for as long as possible".
- Climbing shoes grip by soft rubber smeared on rock.
- A sling is fixed with a girth hitch (lark's head): no hardware, replaced by hand.
- Together: **the feet are the straps.** They do nothing visible until you pack, then they let go of the table and take hold of the controller.

## The idea (D1, recommended)
Two flat **silicone bands** run front to back under the slab and are its only feet. Each is fixed at the back face (girth-hitched through a printed slot) and hooked at the front face. Playing, they're grippy soles. Packing, you unhook the fronts, set floss on the controller, wrap the bands under it and hook them again. One part has three jobs: feet, grip, carry. What you see is two bands wrapping the slab's back edge and two short loops at the front edge: rigging, not an accessory.

## Structure [calc]
- **Bands:** two flat silicone bands, ≈ 20 wide × 2.5 thick, bought ("stuff"). Each runs at **x ≈ 30–50 and 230–250**, the outermost straight run of the front face (the n 5 corners curve the faces beyond).
- **Locating ribs, not grooves:** two printed ribs 1 mm tall either side of each band. The band stands ≈ 1.5 proud as the foot. Grooves would thin the 2 mm floor under the cells (eng r3 §1).
- **Back anchor:** a slot with a printed bridge in the back face, z ≈ 6–14, with the band girth-hitched through it. Replacement: thread a new loop and pull it through itself.
- **Front hook:** a printed peg in a pocket on the front face, z ≈ 6–12, flush with the face.
- **The bar is shortened to ≈ 156 (x ≈ 62–218)** so it sits between the bands, with knuckles at x ≈ 70 / 210. Same h = 17.5 and stop.
- **Packed alone:** bands hooked and taut along the base, ≈ 10 % stretch.

## The angle
As SILL: **θ = asin(17.5 / 100) ≈ 10.1°**.

## States and moves
| State | Rests on | Move |
|---|---|---|
| **Flat** | the two band soles (x 40 / 240, front to back) | none |
| **Slightly angled** | the band ends at the front edge (two grippy pads) and the bar's TPU edge | flip the bar (1) |
| **Strapped to a controller** | (packed) | unhook 2 → stack on the controller, keys facing floss's base → wrap and hook 2 |

## Band geometry for controllers 11–25 thick [calc]
- **Paths:** stowed ≈ 120 (105 base + anchor and hook offsets). Strapped = 2 · √(e² + t²) + depth + 15, where e = (105 − controller depth)/2.

| Controller (depth × thickness) | Strapped path | vs stowed | Down-pull share at each edge |
|---|---|---|---|
| 84 × 11 (**K-Board C**) | 129 | +9 | 0.72 |
| 84 × 16 | 137 | +17 | 0.84 |
| 84 × 25 | 153 | +33 | 0.92 |
| 105 × 11 | 142 | +22 | 1.00 |
| 105 × 25 | 170 | +50 | 1.00 |
| **135 × 16** | (overhangs floss 15 each side) | n/a | the band crosses 15 of its top, front and back |

- **Stretch:** with a relaxed length ≈ 109, stowed is 10 % and strapped **19 % (84 × 11) to 56 % (105 × 25)**, well inside silicone's range.
- **Clamp:** a 20 × 2.5 silicone band at E ≈ 1–3 MPa [est] gives ≈ 10–20 N at 19 %. Four edge pulls at 0.72 make ≈ 30 N against the controller's 3.3 N weight: ≈ 9 g of shock [est].
- **The thinnest controller gets the weakest clamp.** Pick the band from a published force-elongation curve (UNVERIFIED).
- **Width doesn't matter:** 325–388 all overhang the 280 slab at the ends, clear of the bands.
- **Depth does:** up to 105 (floss's own depth), the bands touch only the controller's underside and back and front faces. From 105 to 135, they run over its top front and back strips. What's there varies by model (UNVERIFIED).
- **Cable:** the coiled cable tucks under a band on the controller's underside, so it has one place.

## What a real slim USB-C controller's underside allows
- **The K-Board C** is 325 × 84 × 11, 0.34 kg, USB-C bus-powered, in an "ABS polycarbonate" enclosure [chk: Thomann via eng `controller.md`; tanotis listing]. Its underside (flat or footed) and its socket position aren't published (UNVERIFIED).
- **D1 doesn't depend on either.** The bands bear on whatever the underside is, along two lines, and the controller sits fully inside floss's depth (84 < 105).
- **Its top faces floss's base,** so the keys are sandwiched and covered, and **nothing crosses them**.
- **The cost:** floss's base rests on the key or pad surface. The clamp is ≈ 30–45 N over the key area, ≈ 1–2 N per key. On the K-Board C's sensor top that's trivial. On mini keys some keys may be held down while packed (powered off, so silent); rubber-dome set over hours is UNVERIFIED.

## Stability [calc, ESTIMATES]
- **Flat on two band lines:**
  - A press on the end knob at x 270 tips it at ≈ 26 N, and it then lands 1.5 mm down on the base edge. Fine.
  - Silicone grips far better than ASA (μ est 0.7+ vs 0.3–0.5).
- **Tilted:** the front band pads plus the 156 bar. The worst press is the rear-row end knob, which tips sideways at ≈ 23 N (≈ 156 N with SILL's 236 bar). Knob turns are ≈ 2–5 N. ✓
- **Lap and grass:** two soft lines across the thighs flat. On grass, ≈ 3.5 kPa under the bar edge, as SILL.

## Ports and speaker
- Host port at the front-face centre, clear of the hooks at x 40 / 240.
- Jacks on the right end and the port mouth on the left end, untouched.
- The back face carries only the two anchor slots.
- Speaker: nothing lost. The knuckles move inboard to x 70 / 210, still ≈ 21 cm³ against C's box, which eng places (UNVERIFIED).

## Parts: bought vs printed
- **Bought:** 2 silicone bands (a consumable, like a watch strap), knobs, the Ø 3 pin (or printed stubs).
- **Printed:** everything rigid (pegs, bridges, ribs, bar).
- **Perishing:** latex perishes in sun and ozone; silicone resists both [est]; woven elastic loses stretch over time. Silicone recommended.

## Killed within D
- **D2, shock cord through printed cleats: killed.**
  - It needs more moves (lace, tension, cleat) and has loose ends.
  - Its X crosses the rear band where the bar lives.
  - Its coverage is no better: deep controllers still get cord over their tops.
- **D3, the bar swung to clasp the controller: killed.**
  - With a fixed front hook it fits one controller depth (≈ 95) and thickness ≤ ≈ 15.
  - Holding it shut needs a latch, a second moving part.
- **Lengthwise bands (a fallback for 105–135 deep controllers):**
  - Anchored high on the end faces (z ≈ 25), they never touch keys or plate, and any width fits.
  - But the clamp falls from 0.74 to 0.42 as width grows 325 → 388.
  - Stowed, they cross the right end's jack row. Not recommended.

## Owner forks
- **Job 3** says "held by its ends, never across its keys". D1 holds by the underside with the keys covered by floss's base. That wording was ours (director turn 3), not his, and his band idea implies an underside hold. Ask.
- Is a silicone band "stuff"? (Bought and flexible; I read yes.)
- **Controllers deeper than 105:** accept the band over their top strip, or "slim = no deeper than floss".
- **D1 can replace SHOE/S9:** no per-keyboard pads, nothing in the base (pending him).

## UNVERIFIED
- Band force vs stretch (choose from a datasheet);
- K-Board C underside and socket;
- key hold-down under the clamp;
- silicone μ on ASA-adjacent surfaces;
- mass and COM.
