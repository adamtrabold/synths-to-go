# Log

What changed, newest first, one entry per change that landed: what, why, the owner decision it
rests on (if any), the checks run, the commit.

Earlier history is in `git log`, `design/owner.md` and the team notes.

---

## 2026-12-21 — Adopt the house rules
- **What:** added `docs/HOUSE-RULES.md` and the project records in `docs/`; `HANDOFF.md` now points to the design-buds skill in place of the old "only 9 or higher" line, and to GIT-4/GIT-5 for publishing.
- **Why:** one set of working rules across his projects; the 9-only line was out of date.
- **Owner:** `design/owner.md` 2026-11-23 00:21 (he sees every round); housekeeping `DECISIONS.md` 2026-12-21.
- **Proof:** housekeeping `check.sh` OK; site build and layout checks in `BUILDING.md` run on a fresh clone.
