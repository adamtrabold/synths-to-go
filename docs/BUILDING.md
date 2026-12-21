# Building and checking: from a fresh clone to everything built

**Verified on** 2026-12-21: the site build (§3) and the layout checks (§4) run on a fresh clone of
`main` at `88390ab`, with Python 3.13, Pillow 13.0.0, numpy 2.5.3 and Python-Markdown 3.11. Publishing (§6) was
run from a fresh clone at `7c7c146` (`gh-pages` `72d947e`). Not run: the circuit simulations and the
concept renders.

Related: [`STANDARDS.md`](STANDARDS.md) · [`PROCESS.md`](PROCESS.md) · [`LOG.md`](LOG.md) ·
[`BACKLOG.md`](BACKLOG.md).

**Plain-language map.** This is a design repo: there is no app or firmware to compile. What gets
built is the project site, by a Python script that reads the records and images in the repo and
writes one web page plus web-sized copies of the pictures and sounds.

**How to run the blocks.** Every block starts with a `cd` using `REPO`, the absolute path of your
clone (set in §2). Agent shells don't keep variables between calls: set it again in every new
shell.

## 1. Prerequisites

Git and Python 3 with the packages `pillow`, `numpy`, `scipy` and `markdown`
(`pip install pillow numpy scipy markdown` if missing).

## 2. Clone and set the commit identity

Use a full clone: the build reads images from earlier commits.

```sh
git clone https://github.com/adamtrabold/synths-to-go synths-to-go
cd synths-to-go
REPO=$PWD
# Commit as the owner. A clone doesn't carry the repo's config: set it in every clone and worktree.
git config user.name "Adam Trabold"
git config user.email adamtrabold@users.noreply.github.com
```

Before any push:
```sh
cd "$REPO"
git log -1 --format='%an <%ae>'        # must print: Adam Trabold <adamtrabold@users.noreply.github.com>
```

## 3. Build

```sh
cd "$REPO"
python3 site/design/concepts/herbarium/prototype/build.py   # ends with a line "items … · total … MiB"
```

This rewrites the tracked `index.html` and adds files under `media/` in that folder, so the tree is
no longer clean. Undo with:

```sh
cd "$REPO"
P=site/design/concepts/herbarium/prototype
git checkout -q -- $P && git clean -qfd $P/media
```

## 4. Checks

Layout checkers for Big Energy. Each runs from its own folder; all exited 0 on the tree above.

```sh
cd "$REPO/design/concepts/_mock-src"
python3 fold_r5_check.py       # "TOTAL violations 0"
python3 layout_r4_check.py     # prints the positions table
python3 flat_r5_check.py       # "TOTAL 0"
cd "$REPO/design/branches/concepts"
python3 branch_check.py        # "TOTAL fails 0" (one section is skipped without openscad)
cd "$REPO/design/branches/concepts/cathedral"
python3 layout_check.py        # exits 0
```

The circuit simulations (`eng/sim/`) need ngspice and the reference netlists in `ref/README.md`.

## 5. Page checks

Open the built `index.html` at phone and desktop size (he looks on an iPhone in Safari). Run
Impeccable on the pages (`.claude/skills/impeccable/`).

## 6. Publish the site (`gh-pages`)

From a finished, committed tree. Use a throwaway clone so the rebuilt files don't dirty the one you
work in:

```sh
cd "$REPO"
PUB=$(mktemp -d)
git clone -q https://github.com/adamtrabold/synths-to-go "$PUB/stg"
git -C "$PUB/stg" log -1 --format=%h    # the commit being published
bash "$PUB/stg/site/publish.sh"         # builds, then force-pushes gh-pages as the owner
```

Live at https://adamtrabold.github.io/synths-to-go/.

## Known gaps

The circuit simulations and concept renders have no verified steps here. See
[`BACKLOG.md`](BACKLOG.md).
