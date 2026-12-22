"""Round 5 quick line sketches: SILL + BANDS (the bar between the bands, never crossing them).

One sheet, r5-sketches.png:
  1. SILL + BANDS (main): flat end | tilted end | packed on a controller
                          from behind, tilted (bar and bands side by side) | underneath, flat
                          player-side 3/4 with the controller | trade line + director box
  2. OUTRIGGERS (variant, the owner's idea inverted): legs out at the corners, bands in.
  3. SLEEVE (variant, killed): bands fixed at both ends, the controller slides in endwise.
  4. SILL (round 2 baseline), small reference row.

Line language, poses and the band path come from r4_sketch (imported). End views look at the RIGHT end
(player on the left). Red = the bands (floss's one red, the director's round-4 ruling).

Director text: write r5_director.json as {"SILL + BANDS": [score, opinion, change], "OUTRIGGERS": ...,
"SLEEVE": ..., "SILL": ...} and re-run. Missing entries print as placeholders.

Run from this folder:  python3 r5_sketch.py
"""
import json, math, os, textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import r2_sketch as r2
import r4_sketch as r4
from r2_sketch import (wob, label, rounded, Mesh, draw_mesh, plane_circle, draw_keyboard, kb_mesh,
                       PAPER, INK, SOFT, RED, W, CAM, setup)
from r3_sketch import plate3, controls3, field3, end_rings3, sill_items, stubs
from r4_sketch import (D, T, TH, BAND, RED_LW, Pose, rot2, sec_slab, world_post, band_path, U,
                       EVF, ground_kb, grille, quad3, to3, director_box, KB_Y0)

HERE = os.path.dirname(os.path.abspath(__file__))
FAINT = "#d8d0c3"

# ------------------------------------------------------------------ geometry (systems r4-rigged)
MAIN = dict(bands=[(30, 50), (230, 250)], legs=[(62, 218)], knuckles=[70, 210], pads=False)
OUTR = dict(bands=[(85, 105), (175, 195)], legs=[(22, 50), (230, 258)], knuckles=[36, 244], pads=True)
SILL = dict(bands=[], legs=[(22, 258)], knuckles=[30, 250], pads=False)
PAD = 2.0          # OUTRIGGERS: corner pads stand 2 proud, so the inboard bands never touch the table


def secs():
    return sec_slab()


def pose_flat(g):
    sec, _ = secs()
    if g["pads"]:
        p = Pose(0, [sec]); p.dz += PAD; return p
    parts = [sec] + ([band_path()] if g["bands"] else [])
    return Pose(0, parts)


def pose_tilt(g):
    sec, _ = secs()
    parts = [sec] + ([band_path()] if g["bands"] and not g["pads"] else [])
    return Pose(TH, parts)


# ------------------------------------------------------------------ end views
def end_view(ax, g, tilted, labels=True, sub=None):
    sec, _ = secs()
    P = pose_tilt(g) if tilted else pose_flat(g)
    ground_kb(ax, U)
    body = P(sec)
    rc = P(np.array([(52, 17)]))[0]
    for arc in r2.rings_2d(tuple(rc), body, [12, 24]):
        wob(ax, U(arc), lw=0.9, color=SOFT, amp=0.2, passes=1, over=0)
    wob(ax, U(body), lw=2.4, closed=True)
    o = P(np.array([(0, T)]))[0]; e = rot2([(1, 0)], P.th)[0]
    stubs(ax, U, o, e, (22, 42))
    if tilted:
        post = world_post(P, 90.0, 98.0)
        wob(ax, U(post), lw=1.8, closed=True, passes=1, amp=0.08)
        if g["pads"]:      # front corner pad
            q = P(np.array([(2, 0), (14, 0)]))
            wob(ax, U(np.array([q[0], q[1], q[1] - [0, 0.1]])), lw=2.0, passes=1, amp=0.02, over=0)
    else:
        if g["pads"]:
            for y0, y1 in ((2, 14), (88, 103)):
                q = np.array([(y0, PAD), (y1, PAD), (y1, 0), (y0, 0)])
                wob(ax, U(q), lw=1.6, closed=True, passes=1, amp=0.03)
        else:
            q = P(np.array([(88, 0.6), (103, 0.6)]))
            wob(ax, U(q), lw=1.0, color=SOFT, passes=1, amp=0.03, over=0)
    if g["bands"]:
        bp = P(band_path())
        hidden = g["pads"]
        wob(ax, U(bp), lw=RED_LW*(0.6 if hidden else 1), color=RED, passes=1, amp=0.05, over=0,
            dashed=hidden)
        for p in (bp[0], bp[-1]):
            ax.plot(*U(np.array([p]))[0], "o", ms=4 if hidden else 5, color=RED, zorder=9)
    if labels and sub:
        label(ax, -52, 70 if tilted else -14, sub, size=12, color=RED, ha="center")


def strapped(ax, g, t=16.0, cd=84.0):
    """Packed: floss on a controller, keys up facing floss's base, bands wrapped round (dashed if inboard)."""
    sec, _ = secs()
    e = (D - cd)/2
    wob(ax, [(40, 0), (-125, 0)], lw=1.2, color=SOFT, passes=1, amp=0.1)
    ctrl = rounded([(e, 0), (e + cd, 0), (e + cd, t), (e, t)], [2, 2, 2, 2], per=4)[0]
    wob(ax, U(ctrl), lw=1.5, color=SOFT, closed=True, passes=1, amp=0.1)
    for i in range(7):
        y = e + 8 + i*(cd - 16)/6
        wob(ax, U(np.array([(y - 3.5, t), (y - 3.5, t - 3), (y + 3.5, t - 3), (y + 3.5, t)])), lw=0.7,
            color=SOFT, passes=1, amp=0.03, over=0)
    zb = t + 0.5 + (PAD if g["pads"] else 0)
    wob(ax, U(sec + [0, zb]), lw=2.2, closed=True)
    stubs(ax, U, (0, T + zb), (1, 0), (22, 42))
    ob = BAND + 0.3
    path = np.array([(-ob, zb + 12), (-ob, zb + 1), (-ob, zb - 0.3), (e - 1.2, -ob), (e + cd + 1.2, -ob),
                     (D + ob, zb - 0.3), (D + ob, zb + 1), (D + ob, zb + 14)])
    hid = g["pads"]
    wob(ax, U(path), lw=RED_LW*(0.6 if hid else 1), color=RED, passes=1, amp=0.05, over=0, dashed=hid)
    for p in (path[0], path[-1]):
        ax.plot(*U(np.array([p]))[0], "o", ms=4 if hid else 5, color=RED, zorder=9)
    label(ax, -52, 66, "packed: strapped to a controller", size=12, color=RED, ha="center")
    label(ax, -52, -12, "keys up, facing floss; nothing across them", size=10.5, color=SOFT, ha="center")


# ------------------------------------------------------------------ from behind (tilted), 2-D elevation
def behind(ax, g, dims=True, big=True):
    """Seen from behind, tilted: the back face, the underside strip below it (tilted 10°, so it shows),
    the bar(s) standing on the table, and the bands running down the back and under. Viewer's left =
    floss's right end, so u = W - x."""
    sec, _ = secs()
    P = pose_tilt(g)
    zbt = P(np.array([(D, T)]))[0, 1]
    zbb = P(np.array([(D, 0)]))[0, 1]
    zf = P(np.array([(0, 0)]))[0, 1]
    zanc = P(np.array([(D, 14)]))[0, 1]
    zleg = P(np.array([(94, 0)]))[0, 1]
    u = lambda x: W - x
    wob(ax, [(-12, 0), (W + 12, 0)], lw=1.2, color=SOFT, passes=1, amp=0.15)
    # outline: back face over underside strip
    out = rounded([(u(W), zf + 0.5), (u(0), zf + 0.5), (u(0), zbt), (u(W), zbt)], [3, 3, 8, 8], per=6)[0]
    wob(ax, out, lw=2.2, closed=True, amp=0.15)
    wob(ax, [(u(W) + 4, zbb), (u(0) - 4, zbb)], lw=1.0, color=SOFT, passes=1, amp=0.08, over=0)
    # bar(s): stand from the table to the underside, in front of the strip
    for x0, x1 in g["legs"]:
        q = np.array([(u(x0), 0), (u(x1), 0), (u(x1), zleg), (u(x0), zleg)])
        ax.fill(q[:, 0], q[:, 1], color=PAPER, zorder=4)
        wob(ax, q, lw=2.4, closed=True, passes=1, amp=0.06, z=5)
        for i in range(1, int((x1 - x0)//9)):
            xx = x0 + i*9
            wob(ax, [(u(xx) + 2.5, 1.5), (u(xx) - 2.5, zleg - 1.5)], lw=0.7, color=SOFT, passes=1, amp=0.02,
                over=0, z=5)
    for k in g["knuckles"]:
        ax.plot(u(k), zleg + 0.2, "o", ms=6, mfc=PAPER, mec=INK, mew=1.4, zorder=6)
    # bands: down the back face from the anchor, over the edge, along the underside to the table
    for x0, x1 in g["bands"]:
        q = np.array([(u(x0), 0.3), (u(x1), 0.3), (u(x1), zanc + 3), (u(x0), zanc + 3)])
        ax.fill(q[:, 0], q[:, 1], color="#e9c9bf", zorder=6)
        wob(ax, q, lw=2.2, color=RED, closed=True, passes=1, amp=0.05, z=7)
        slot = np.array([(u(x0) + 2, zanc + 1), (u(x1) - 2, zanc + 1), (u(x1) - 2, zanc + 5),
                         (u(x0) + 2, zanc + 5)])
        wob(ax, slot, lw=1.1, closed=True, passes=1, amp=0.02, z=7.5)
    if dims and g["bands"] and len(g["legs"]) == 1:
        (b0, b1), (b2, b3) = g["bands"]; l0, l1 = g["legs"][0]
        y = -9
        for a, b, txt, col in ((l0, l1, f"bar {l1 - l0:.0f}", INK), (b1, l0, f"{l0 - b1:.0f}", RED),
                               (l1, b2, f"{b2 - l1:.0f}", RED)):
            ax.annotate("", xy=(u(a), y), xytext=(u(b), y),
                        arrowprops=dict(arrowstyle="<->", color=col, lw=1.2, shrinkA=0, shrinkB=0))
            ax.text((u(a) + u(b))/2, y - 2.5, txt, fontsize=12 if big else 10, color=col, ha="center", va="top")
    if dims and g["pads"]:
        ax.text(W/2, -6, "legs at the corners · bands between them", fontsize=12 if big else 10.5, color=RED,
                ha="center", va="top")


# ------------------------------------------------------------------ underneath (flat), plan
def underneath(ax, g):
    """Looking up at the base, front (player) at the bottom. Mirrored like the rear view (u = W - x)."""
    u = lambda x: W - x
    sl = rounded([(0, 0), (W, 0), (W, D), (0, D)], [17.5]*4, per=8)[0]
    wob(ax, sl, lw=2.2, closed=True, amp=0.2)
    for x0, x1 in g["legs"]:      # folded bar in its recess at the back
        q = np.array([(u(x0), 88), (u(x1), 88), (u(x1), 101), (u(x0), 101)])
        wob(ax, q, lw=2.2, closed=True, passes=1, amp=0.05)
        for i in range(1, int((x1 - x0)//9)):
            xx = x0 + i*9
            wob(ax, [(u(xx) + 3, 89.5), (u(xx) - 3, 99.5)], lw=0.7, color=SOFT, passes=1, amp=0.02, over=0)
    for k in g["knuckles"]:
        ax.plot(u(k), 94.5, "o", ms=6, mfc=PAPER, mec=INK, mew=1.4, zorder=6)
    for x0, x1 in g["bands"]:
        q = np.array([(u(x0), -2), (u(x1), -2), (u(x1), D + 2), (u(x0), D + 2)])
        ax.fill(q[:, 0], q[:, 1], color="#e9c9bf", zorder=4)
        wob(ax, q, lw=2.2, color=RED, closed=True, passes=1, amp=0.05, z=5)
        ax.plot((u(x0) + u(x1))/2, -4.5, "o", ms=5, color=RED, zorder=6)     # front hook
    ax.text(W/2, -9, "front (player)", fontsize=11.5, color=SOFT, ha="center", va="top")
    ax.text(W/2, 84, "bar folded flat between the bands", fontsize=11.5, color=INK, ha="center", va="top")


# ------------------------------------------------------------------ 3/4 (player side, tilted)
def c34(ax, cam, g, kb=True, flat=False):
    sec, m = secs()
    P = pose_flat(g) if flat else pose_tilt(g)
    S = Mesh(P(sec), 0, W, r_plan=17.5, r_roll=3, mids=[m[0], m[1]], soft_mids=[m[2], m[3]])
    if not flat:
        for x0, x1 in g["legs"]:
            B = Mesh(world_post(P, 90.0, 98.0), x0, x1 - x0, r_plan=3, r_roll=1.5)
            draw_mesh(ax, cam, B, lw=1.6, z=3)
    draw_mesh(ax, cam, S, z=4)
    o2 = P(np.array([(0, T)]))[0]; e2 = rot2([(1, 0)], P.th)[0]
    fr = plate3(o2, e2)
    field3(ax, cam, fr, 6, 99); grille(ax, cam, fr); controls3(ax, cam, fr, sill_items())
    rc = P(np.array([(52, 17)]))[0]
    end_rings3(ax, cam, S, tuple(rc))
    for x0, x1 in g["bands"]:     # band loops on the front face
        yz = P(np.array([(-BAND - 0.3, -1.2), (-BAND - 0.3, 13)]))
        q = [to3(x0, yz[0])[0], to3(x1, yz[0])[0], to3(x1, yz[1])[0], to3(x0, yz[1])[0]]
        quad3(ax, cam, q, lw=1.8, z=6.6)
        pk = P(np.array([(-BAND - 0.6, 9)]))[0]
        cc = plane_circle(np.array([(x0 + x1)/2, pk[0], pk[1]]), np.array([1, 0, 0]), np.array([0, 0, 1]),
                          2.6, n=14)
        wob(ax, cam.P(cc), lw=1.1, color=RED, closed=True, passes=1, amp=0.03, z=6.8)
    if kb: draw_keyboard(ax, cam, W/2 - 165, KB_Y0)


def b34():
    sec, _ = secs()
    pts = [Mesh(pose_tilt(MAIN)(sec), 0, W).R.reshape(-1, 3), kb_mesh(W/2 - 165, KB_Y0).R.reshape(-1, 3)]
    return r4.bounds(CAM, pts)


# ------------------------------------------------------------------ SLEEVE (killed): front elevation
def sleeve_front(ax):
    """From the player: floss lifted, two closed bands hanging under it, a controller pushed in endwise."""
    t = 16.0
    wob(ax, [(-60, 0), (W + 120, 0)], lw=1.0, color=FAINT, passes=1, amp=0.1)
    z0 = t + 1
    body = rounded([(0, z0), (W, z0), (W, z0 + T), (0, z0 + T)], [3, 3, 8, 8], per=6)[0]
    wob(ax, body, lw=2.2, closed=True, amp=0.15)
    for x in range(30, 260, 24):
        wob(ax, [(x - 5, z0 + T), (x - 5, z0 + T + 7), (x + 5, z0 + T + 7), (x + 5, z0 + T)], lw=1.0,
            passes=1, amp=0.05, over=0)
    # controller, half in, sliding from the right
    cx0 = 150
    ctrl = rounded([(cx0, 0.5), (cx0 + 330, 0.5), (cx0 + 330, t), (cx0, t)], [2]*4, per=4)[0]
    wob(ax, ctrl, lw=1.5, color=SOFT, closed=True, passes=1, amp=0.1)
    # bands: closed loops; the one at x 230-250 stretched round the controller, the other still empty
    for x0, x1, low in ((30, 50, z0 - 3), (230, 250, -2.5)):
        q = np.array([(x0, z0 + 12), (x0, low), (x1, low), (x1, z0 + 12)])
        wob(ax, q, lw=RED_LW, color=RED, passes=1, amp=0.05, over=0)
    ax.annotate("", xy=(cx0 - 6, t/2), xytext=(cx0 + 70, t/2),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.2), zorder=9)
    ax.text(cx0 + 115, t/2 + 1, "push ≈ 20–30 N", fontsize=11.5, color=RED, va="center")
    ax.text(330, z0 + T - 4, "both band ends fixed:\nno hooks on the front", fontsize=11.5, color=INK,
            ha="left", va="center")
    ax.text(-22, -6, "silicone grips the controller like the table: it drags",
            fontsize=11, color=RED, ha="left", va="top")


def sleeve_end(ax):
    sec, _ = secs()
    t = 16.0
    ground_kb(ax, U)
    body = sec + [0, t + 0.5]
    wob(ax, U(body), lw=2.2, closed=True)
    stubs(ax, U, (0, T + t + 0.5), (1, 0), (22, 42))
    ctrl = np.array([(10.5, 0), (94.5, 0), (94.5, t), (10.5, t)])
    wob(ax, U(ctrl), lw=1.4, color=SOFT, closed=True, passes=1, amp=0.1)
    ob = BAND + 0.3; zb = t + 0.5
    path = np.array([(-ob, zb + 12), (-ob, zb - 0.3), (10.5 - 1.2, -ob), (94.5 + 1.2, -ob), (D + ob, zb - 0.3),
                     (D + ob, zb + 14)])
    wob(ax, U(path), lw=RED_LW, color=RED, passes=1, amp=0.05, over=0)
    for p in (path[0], path[-1]):    # both ends girth-hitched through slots
        q = np.array([p + [-1.6, -2.5], p + [1.6, -2.5], p + [1.6, 2.5], p + [-1.6, 2.5]])
        wob(ax, U(q), lw=1.4, closed=True, passes=1, amp=0.02)
    label(ax, -52, 66, "both ends slotted, never unhooked", size=11.5, color=RED, ha="center")


# ------------------------------------------------------------------ text
INFO = {
    "SILL + BANDS": (
        "the bar between the bands, never crossing",
        "280 × 105 × 35 · flat or ≈ 10° · the bar is cut to 156 (x 62–218) so two red silicone bands "
        "(x 30–50, 230–250) run outside its ends with 12 mm clear each side. Flat, the bands are the feet. "
        "Tilted, the bar stands between them. Packed, unhook the fronts and wrap a controller, keys facing "
        "floss, nothing across the keys. One moving part. Honest: the end outline is still SILL's; side tip "
        "falls from ≈ 156 N to ≈ 23 N with the shorter bar (knob turns are 2–5 N)."),
    "OUTRIGGERS": (
        "your idea turned round: legs out, bands in",
        "280 × 105 × 35 + 2 pads · two short flip-down legs at the back corners (x 22–50, 230–258), bands "
        "inboard (x 85–105, 175–195). It stands on four corners like a small bench: the widest stance of "
        "any SILL, flat or tilted. Costs: two legs to flip, not one (a rod through the body could link "
        "them); the bands stop being the feet (four corner pads do that), so one part loses a job. From "
        "the player's side the legs hide behind it and only the inboard loops show; the outline is still SILL's."),
}
KINFO = {
    "SLEEVE": ("bands fixed at both ends; slide the controller in",
               "the bands that grip the table also grip the controller. Pushing a 325 mm controller "
               "through two clamped silicone loops takes ≈ 20–30 N and drags its keys along floss's base "
               "[est]. A slippery band would slide, but then it's no foot. Needs three hands."),
}
SILL_TXT = ("round 2 · the reference",
            "280 × 105 × 35 · flat or ≈ 10° on one 236 mm flip-down bar. Calm; you said not distinctive "
            "enough. Director 8, held.")


def director():
    p = os.path.join(HERE, "r5_director.json")
    return json.load(open(p)) if os.path.exists(p) else {}


# ------------------------------------------------------------------ sheet
LH = lambda fs, ls=1.28: fs*ls/72.0          # line height in inches


def dbox(fig, Dj, key, x, y, w, Hi, wrap=68, fs=10.8, hfs=11.5):
    """Director box sized to its text. Returns its bottom (inches from the top)."""
    t = Dj.get(key, ["[pending]", "[pending]", "[pending]"])
    fy = lambda inch: 1 - inch/Hi
    yy = y + 0.12
    for k, v in (("Director's score", t[0]), ("Opinion", t[1]), ("What I'd change", t[2])):
        fig.text(x + 0.008, fy(yy), k, fontsize=hfs, weight="bold", color=INK, va="top")
        yy += LH(hfs, 1.35)
        wl = textwrap.wrap(str(v), wrap) or [str(v)]
        fig.text(x + 0.008, fy(yy), "\n".join(wl), fontsize=fs, color=INK if v != "[pending]" else SOFT,
                 va="top", linespacing=1.22)
        yy += LH(fs, 1.22)*len(wl) + 0.12
    bot = yy + 0.05
    fig.patches.append(plt.Rectangle((x, fy(bot)), w, (bot - y)/Hi, transform=fig.transFigure, fill=False,
                                     ec=SOFT, lw=1.2, ls=(0, (4, 3))))
    return bot


def para(fig, x, y, txt, width, fs, Hi, color=INK):
    lines = textwrap.wrap(txt, width)
    fig.text(x, 1 - y/Hi, "\n".join(lines), fontsize=fs, color=color, va="top", linespacing=1.28)
    return y + LH(fs)*len(lines)


def sheet(path, Hi=40.0):
    Dj = director()
    Wi = 14.0
    fig = plt.figure(figsize=(Wi, Hi), dpi=110, facecolor=PAPER)
    fy = lambda inch: 1 - inch/Hi
    cap = lambda ax, s, col=SOFT: ax.text(0.02, 0.98, s, transform=ax.transAxes, fontsize=12, color=col, va="top")
    fig.text(0.035, fy(0.35), "floss: round 5, SILL + bands", fontsize=27, weight="bold", color=INK, va="top")
    fig.text(0.035, fy(0.85), "line sketches · end views from the right end, player on the left · "
             "red = the bands (floss's one red)", fontsize=14.5, color=SOFT, va="top")
    B34 = b34()

    def head(y, nm, sub, col=RED, size=25):
        fig.text(0.035, fy(y), nm, fontsize=size, weight="bold", color=RED if nm == "SLEEVE" else INK, va="top")
        fig.text(0.035 + 0.0185*len(nm)*size/25 + 0.02, fy(y + 0.05), sub, fontsize=15.5, color=col, va="top")

    def rule(y):
        fig.add_artist(plt.Line2D([0.03, 0.97], [fy(y)]*2, color=FAINT, lw=1.2))

    # ---------------- 1. SILL + BANDS
    y = 1.35
    head(y, "SILL + BANDS", INFO["SILL + BANDS"][0])
    ey, eh = y + 0.55, 2.3
    for j, (tl, c_, sub) in enumerate(((False, "flat", "two bands = the feet"), (True, "tilted", None))):
        ax = fig.add_axes([0.01 + j*0.33, fy(ey + eh), 0.32, eh/Hi]); setup(ax, *EVF, flip=r2.FLIP)
        end_view(ax, MAIN, tl, sub=sub); cap(ax, c_)
        if tl: label(ax, -52, 70, "bar down, between the bands", size=12, color=RED, ha="center")
    ax = fig.add_axes([0.67, fy(ey + eh), 0.32, eh/Hi]); setup(ax, *EVF, flip=r2.FLIP)
    strapped(ax, MAIN)
    ry, rh = ey + eh + 0.3, 2.5
    fig.text(0.035, fy(ry - 0.05), "from behind, tilted: the bar and the bands side by side", fontsize=14,
             weight="bold", color=RED, va="top")
    ax = fig.add_axes([0.01, fy(ry + rh), 0.56, (rh - 0.3)/Hi]); setup(ax, -14, W + 14, -16, 60)
    behind(ax, MAIN)
    fig.text(0.60, fy(ry - 0.05), "underneath, flat", fontsize=14, weight="bold", color=INK, va="top")
    ax = fig.add_axes([0.60, fy(ry + rh), 0.38, (rh - 0.3)/Hi]); setup(ax, -10, W + 10, -18, D + 8)
    underneath(ax, MAIN)
    iy, ih = ry + rh + 0.15, 3.35
    ax = fig.add_axes([0.0, fy(iy + ih), 0.56, ih/Hi]); setup(ax, *B34)
    c34(ax, CAM, MAIN); cap(ax, "playing, ≈ 10°")
    ty = para(fig, 0.575, iy, INFO["SILL + BANDS"][1], 54, 12.6, Hi)
    bot = dbox(fig, Dj, "SILL + BANDS", 0.57, ty + 0.2, 0.415, Hi, wrap=66)
    y = max(bot, iy + ih) + 0.25; rule(y)

    # ---------------- 2. OUTRIGGERS
    y += 0.2
    head(y, "OUTRIGGERS", INFO["OUTRIGGERS"][0])
    ey, eh = y + 0.55, 1.75
    for j, (tl, c_) in enumerate(((False, "flat, on 4 corner pads"), (True, "tilted"))):
        ax = fig.add_axes([0.01 + j*0.245, fy(ey + eh), 0.235, eh/Hi]); setup(ax, *EVF, flip=r2.FLIP)
        end_view(ax, OUTR, tl, labels=False); cap(ax, c_)
    ax = fig.add_axes([0.50, fy(ey + eh), 0.245, eh/Hi]); setup(ax, *EVF, flip=r2.FLIP)
    strapped(ax, OUTR)
    ax = fig.add_axes([0.755, fy(ey + eh), 0.235, eh/Hi]); setup(ax, -14, W + 14, -22, 82)
    behind(ax, OUTR, big=False); cap(ax, "from behind, tilted", RED)
    fig.text(0.035, fy(ey + eh + 0.05), "bands dashed: they run inboard, hidden from the end", fontsize=11,
             color=SOFT, va="top")
    iy, ih = ey + eh + 0.35, 2.9
    ax = fig.add_axes([0.0, fy(iy + ih), 0.52, ih/Hi]); setup(ax, *B34)
    c34(ax, CAM, OUTR); cap(ax, "playing, ≈ 10°")
    ty = para(fig, 0.545, iy, INFO["OUTRIGGERS"][1], 56, 12.4, Hi)
    bot = dbox(fig, Dj, "OUTRIGGERS", 0.54, ty + 0.2, 0.445, Hi, wrap=70)
    y = max(bot, iy + ih) + 0.25; rule(y)

    # ---------------- 3. SLEEVE (killed)
    y += 0.2
    head(y, "SLEEVE", KINFO["SLEEVE"][0] + " · killed", col=RED)
    sy, sh = y + 0.55, 2.3
    ax = fig.add_axes([0.01, fy(sy + sh), 0.62, sh/Hi]); setup(ax, -30, W + 215, -14, 72)
    sleeve_front(ax); cap(ax, "from the front, packing")
    ax.text(0.5, 0.5, "KILLED", transform=ax.transAxes, fontsize=44, color=RED, alpha=0.10, ha="center",
            va="center", rotation=8, weight="bold", zorder=0)
    ax = fig.add_axes([0.66, fy(sy + sh), 0.32, sh/Hi]); setup(ax, *EVF, flip=r2.FLIP)
    sleeve_end(ax); cap(ax, "packed")
    ky = sy + sh + 0.2
    ty = para(fig, 0.035, ky, "Killed because: " + KINFO["SLEEVE"][1], 56, 12.6, Hi, color=RED)
    bot = dbox(fig, Dj, "SLEEVE", 0.54, ky, 0.445, Hi, wrap=70)
    y = max(bot, ty) + 0.25; rule(y)

    # ---------------- 4. SILL reference
    y += 0.2
    head(y, "SILL", SILL_TXT[0], col=SOFT)
    ey, eh = y + 0.55, 1.75
    for j, (tl, c_) in enumerate(((False, "flat"), (True, "tilted"))):
        ax = fig.add_axes([0.01 + j*0.245, fy(ey + eh), 0.235, eh/Hi]); setup(ax, *EVF, flip=r2.FLIP)
        end_view(ax, SILL, tl, labels=False); cap(ax, c_)
    ax = fig.add_axes([0.50, fy(ey + eh + 0.2), 0.49, (eh + 0.2)/Hi]); setup(ax, *B34)
    c34(ax, CAM, SILL)
    ty = ey + eh + 0.35
    t1 = para(fig, 0.035, ty, SILL_TXT[1], 60, 12.4, Hi)
    t2 = para(fig, 0.035, t1 + 0.2, "Thumbnail check: SILL + BANDS, OUTRIGGERS and SLEEVE all fill to SILL's "
              "black slab from the end. This round changes where things sit, not the outline.", 60, 11.5, Hi,
              color=SOFT)
    bot = dbox(fig, Dj, "SILL", 0.54, ty, 0.445, Hi, wrap=70)
    used = max(bot, t2) + 0.35
    fig.savefig(path, facecolor=PAPER); plt.close(fig)
    return used


def single(path):
    """Just SILL + BANDS, for the concept folder."""
    Wi, Hi = 9.0, 12.5
    fig = plt.figure(figsize=(Wi, Hi), dpi=170, facecolor=PAPER)
    fig.text(0.05, 0.98, "SILL + BANDS", fontsize=26, weight="bold", color=INK, va="top")
    fig.text(0.05, 0.948, INFO["SILL + BANDS"][0] + " · sketch · round 5", fontsize=13.5, color=RED, va="top")
    for j, tl in enumerate((False, True)):
        ax = fig.add_axes([0.02 + j*0.49, 0.74, 0.47, 0.18]); setup(ax, *EVF, flip=r2.FLIP)
        end_view(ax, MAIN, tl, sub=None if tl else "two bands = the feet")
        ax.text(0.02, 0.98, "tilted" if tl else "flat", transform=ax.transAxes, fontsize=11, color=SOFT, va="top")
    fig.text(0.05, 0.725, "from behind, tilted", fontsize=12, weight="bold", color=RED, va="top")
    ax = fig.add_axes([0.03, 0.54, 0.94, 0.18]); setup(ax, -14, W + 14, -16, 60); behind(ax, MAIN)
    ax = fig.add_axes([0.0, 0.24, 1.0, 0.30]); setup(ax, *b34()); c34(ax, CAM, MAIN)
    ax = fig.add_axes([0.25, 0.08, 0.5, 0.16]); setup(ax, *EVF, flip=r2.FLIP); strapped(ax, MAIN)
    fig.savefig(path, facecolor=PAPER); plt.close(fig)


if __name__ == "__main__":
    base = os.path.join(HERE, "..")
    os.makedirs(os.path.join(base, "r5-sill-bands"), exist_ok=True)
    out = os.path.join(base, "r5-sketches.png")
    used = sheet(out)
    sheet(out, Hi=round(used, 2))
    single(os.path.join(base, "r5-sill-bands", "sketch.png"))
    print("ok")
