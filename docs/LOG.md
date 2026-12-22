# Log

What changed, newest first, one entry per change that landed: what, why, the owner decision it
rests on (if any), the checks run, the commit.

Earlier history is in `git log`, `design/owner.md` and the team notes.

---

## 2026-12-21 — Publish the site (gh-pages `72d947e`, built from `7c7c146`)
- **What:** rebuilt and published the site from a fresh clone; the last build was from `2e30f0e`.
- **Why:** the site is where he sees the work.
- **Owner:** housekeeping `DECISIONS.md` 2026-12-21 ("Agents can land and publish freely"); `site/design/owner.md` 2026-11-13 (sessions rebuild and push after changes).
- **Proof:** `gh-pages` holds 260 files: `.nojekyll`, `index.html`, `media/` (jpg, wav, `vendor/lightbox.js`). No `notes/` files, `NOTES.md`, Markdown or PDFs.

## 2026-12-21 — Adopt the house rules
- **What:** added `docs/HOUSE-RULES.md` and the project records in `docs/`; `HANDOFF.md` now points to the design-buds skill in place of the old "only 9 or higher" line, and to GIT-4/GIT-5 for publishing.
- **Why:** one set of working rules across his projects; the 9-only line was out of date.
- **Owner:** `design/owner.md` 2026-11-23 00:21 (he sees every round); housekeeping `DECISIONS.md` 2026-12-21.
- **Proof:** housekeeping `check.sh` OK; site build and layout checks in `BUILDING.md` run on a fresh clone.

## 2026-12-21 — floss: owner's SILL + shorter-bar note logged
- **What:** recorded Adam's 22:19 note in `design/owner.md`; round 5 (SILL with bands outside a shorter bar) started in `floss/design/`.
- **Why:** he keeps SILL as the lead shape and wants the bands clear of the bar.
- **Owner:** `design/owner.md` 2026-12-21 22:19.
- **Proof:** records only.

## 2026-12-21 — floss: round 5 sketches (SILL + bands)
- **What:** `floss/design/concepts/r5-sketches.png` (SILL + BANDS, OUTRIGGERS, SLEEVE killed, SILL reference), `r5-sill-bands/`, `_src/r5_sketch.py`; director boxes pending.
- **Why:** Adam's 22:19 note: shorter bar with the bands outside it.
- **Owner:** `design/owner.md` 2026-12-21 22:19.
- **Proof:** sheet rendered and opened.

## 2026-12-21 — floss: round 5 scored
- **What:** director scores on `r5-sketches.png` (SILL + BANDS 8, OUTRIGGERS 6, SLEEVE killed, SILL 7); `scores.md`, `notes/director.md` updated.
- **Why:** owner's riff: he sees every round with the director's notes.
- **Owner:** `design/owner.md` 2026-11-23 00:21, 2026-12-21 22:19.
- **Proof:** sheet re-rendered and opened; text fits its boxes.

## 2026-12-22 — floss: SILL + bands chosen as the direction
- **What:** owner answer logged; `floss/REQUIREMENTS.md` direction line added; refinement round starts.
- **Owner:** `design/owner.md` 2026-12-22 (button answer).
- **Proof:** records only.
