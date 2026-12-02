"""Round 4 quick line sketches: SILL made more distinctive.

Sheet 1 (live):  SILL (baseline) · LEAN · SOLES · BAR · LEAN + SOLES, one row each:
    flat end view | tilted end view | an extra view where the idea needs one
    player-side 3/4 with the controller | trade line + director box
    and a thumbnail strip (every outline filled black, flat and tilted).
Sheet 2 (killed): C NOSING · D2 shock cord · D3 bar clasp · E SPLIT SLAB.

Same line language as r2/r3 (imported). End views look at the RIGHT end (front on the left),
all at one scale; 3/4 views from front-right, all at one scale. Red = the round-4 move.

Geometry from systems' round 4 files (r4-lean, r4-rigged, r4-bar, r4-nosing, r4-split):
D 105, T 35, theta = asin(17.5/100) ~ 10.1 deg (BAR: asin(17.5/97.5) ~ 10.3 deg).

Director text: write r4_director.json as {"SILL": [score, opinion, change], "LEAN": ..., "SOLES": ...,
"BAR": ..., "LEAN + SOLES": ..., "C NOSING": ..., "D2 SHOCK CORD": ..., "D3 BAR CLASP": ...,
"E SPLIT SLAB": ...} and re-run. Missing entries print as placeholders.

Run from this folder:  python3 r4_sketch.py
"""
import json, math, os, textwrap
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import r2_sketch as r2
import r3_sketch as r3
from r2_sketch import (wob, label, leader, rounded, Mesh, draw_mesh, plane_circle, draw_keyboard,
                       kb_mesh, Cam, PAPER, INK, SOFT, RED, W, CAM, setup)
from r3_sketch import plate3, controls3, field3, end_rings3, sill_items, stubs
KB_Y0 = -128.0       # controller set ~32 mm in front, so the front face (and SOLES' loops) shows

HERE = os.path.dirname(os.path.abspath(__file__))
D, T = 105.0, 35.0
TH = math.asin(17.5/100.0)            # ~10.1 deg
TH_BAR = math.asin(17.5/97.5)         # ~10.3 deg
S_LEAN = T*math.tan(TH)               # ~6.2
BAND = 1.5                            # bands stand 1.5 proud
RED_LW = 3.2


# ------------------------------------------------------------------ poses
def rot2(p, th):
    p = np.asarray(p, float).reshape(-1, 2)
    c, s = math.cos(th), math.sin(th)
    return np.column_stack([p[:, 0]*c - p[:, 1]*s, p[:, 0]*s + p[:, 1]*c])


class Pose:
    """Body frame (y from the front, z up) -> world end-view frame. Rotate about the front-bottom
    corner, then lift so the lowest point of the given parts sits on the table."""
    def __init__(self, th, parts):
        self.th = th
        allp = np.vstack([rot2(p, th) for p in parts])
        self.dz = -allp[:, 1].min()

    def __call__(self, p):
        q = rot2(p, self.th); q[:, 1] += self.dz
        return q


# ------------------------------------------------------------------ sections (body frame)
def sec_slab():
    return rounded([(0, 0), (D, 0), (D, T), (0, T)], [3, 3, 8, 8], per=8)


def sec_lean():
    return rounded([(0, 0), (D, 0), (D + S_LEAN, T), (S_LEAN, T)], [3, 3, 8, 8], per=8)


def sec_notch():   # BAR, tilted: the bar's place along the back is an open step
    return rounded([(0, 0), (100, 0), (100, 17.5), (D, 17.5), (D, T), (0, T)], [3, 1, 1, 1, 8, 8], per=6)


def bar_leg(y0=90.0, y1=98.0, th=TH):
    """SILL's flip-down bar, standing from the table to the slab's underside (body frame, so the
    pose turns it into a plumb post). Body z below 0 so that after rotation its foot is level."""
    s, c = math.sin(th), math.cos(th)
    # a post that is vertical in the world: pick body points whose world z = 0
    pts = []
    for y in (y0, y1):
        # world point (y*c, 0) back to body: rotate by -th
        pts.append(rot2([(y*c, 0)], -th)[0] if False else None)
    # simpler: build in world, return a function
    return (y0, y1)


def world_post(pose, y0, y1):
    """Plumb post from the table up to the slab's underside at body y0..y1 (world coords)."""
    a = pose(np.array([(y0, 0), (y1, 0)]))
    return rounded([(a[0, 0], 0), (a[1, 0], 0), (a[1, 0], a[1, 1]), (a[0, 0], a[0, 1])],
                   [1.5, 1.5, 0.01, 0.01], per=3)[0]


def band_path(lean=False, z_front=12.0, z_back=14.0):
    """A sole band in the body frame: front hook, down, under the base, up the back to its anchor."""
    k = S_LEAN/T if lean else 0.0
    o = BAND + 0.3
    return np.array([(-o + k*z_front, z_front), (-o + k*1, 1), (1, -o + 0.2), (D - 1, -o + 0.2),
                     (D + o + k*1, 1), (D + o + k*z_back, z_back)])


# ------------------------------------------------------------------ concepts
class C:
    pass


def make(name):
    c = C(); c.name = name
    c.lean = "LEAN" in name
    c.soles = "SOLES" in name
    c.bar = name == "BAR"
    c.sec, c.m = sec_lean() if c.lean else sec_slab()
    c.flat_sec = c.sec
    c.th = TH_BAR if c.bar else TH
    band = [band_path(c.lean)] if c.soles else []
    c.pose_flat = Pose(0, [c.sec] + band)
    if c.bar:
        c.tsec, c.tm = sec_notch()
        c.bar_body = rounded([(95, -17.5), (100, -17.5), (100, 0), (95, 0)], [1.5, 1.5, 0.5, 0.5], per=3)[0]
        c.pose_tilt = Pose(c.th, [c.tsec, c.bar_body])
    else:
        c.tsec, c.tm = c.sec, c.m
        c.pose_tilt = Pose(c.th, [c.sec] + band)
    c.band = band
    # bar along x: SILL 22..258; SOLES shortened to 62..218; BAR 17.5..262.5
    c.bar_x = (62, 156) if c.soles else ((17.5, 245) if c.bar else (22, W - 44))
    # plate: front-top point and direction in the body frame
    c.plate_o = (S_LEAN, T) if c.lean else (0, T)
    return c


def plate_world(c, pose):
    o = pose(np.array([c.plate_o]))[0]
    e = rot2([(1, 0)], pose.th)[0]
    return o, e


def tilted_parts(c):
    """World polygons for the tilted pose: [(pts, kind)] kind in body/bar."""
    P = c.pose_tilt
    out = [(P(c.tsec), "body")]
    if c.bar:
        out.append((P(c.bar_body), "bar"))
    else:
        out.append((world_post(P, 90.0, 98.0), "bar"))
    return out


def flat_parts(c):
    P = c.pose_flat
    out = [(P(c.sec), "body")]
    return out


# ------------------------------------------------------------------ end views
def ground_kb(ax, U, kb=False, ground=(-124, 40)):
    wob(ax, [(ground[0], 0), (ground[1], 0)], lw=1.2, color=SOFT, passes=1, amp=0.15)
    if kb:
        kq = np.array([(-38, 0), (-128, 0), (-128, 16), (-38, 16)])
        wob(ax, U(kq), lw=1.2, color=SOFT, closed=True, passes=1, amp=0.15)


U = r3.U_(0, 0)


def end_view(ax, c, tilted, labels=True, kb=True, ghost_sill=False):
    pose = c.pose_tilt if tilted else c.pose_flat
    ground_kb(ax, U)
    if ghost_sill:     # SILL's outline, dashed, for comparison
        sp = Pose(pose.th, [sec_slab()[0]])
        wob(ax, U(sp(sec_slab()[0])), lw=0.9, color=SOFT, closed=True, passes=1, dashed=True, amp=0.1)
    body = pose(c.tsec if tilted else c.sec)
    rc = pose(np.array([(52 + (S_LEAN/2 if c.lean else 0), 17)]))[0]
    for arc in r2.rings_2d(tuple(rc), body, [12, 24]):
        wob(ax, U(arc), lw=0.9, color=SOFT, amp=0.2, passes=1, over=0)
    wob(ax, U(body), lw=2.4, closed=True)
    o, e = plate_world(c, pose)
    stubs(ax, U, o, e, (22, 42))
    # the bar
    if c.bar:
        if tilted:
            wob(ax, U(pose(c.bar_body)), lw=RED_LW*0.8, color=RED, closed=True, passes=1, amp=0.06)
        else:
            q = pose(rounded([(100, 0.4), (D - 0.4, 0.4), (D - 0.4, 17.5), (100, 17.5)], [0.5]*4, per=2)[0])
            wob(ax, U(q), lw=RED_LW*0.8, color=RED, closed=True, passes=1, amp=0.05)
            # printed-metal cap: dashed square at the lower back corner of the end face
            cap = pose(np.array([(D - 19, 1.5), (D - 1.5, 1.5), (D - 1.5, 19), (D - 19, 19)]))
            wob(ax, U(cap), lw=0.9, color=SOFT, closed=True, passes=1, dashed=True, amp=0.05)
    else:
        if tilted:
            post = world_post(pose, 90.0, 98.0) if not c.soles else world_post(pose, 90.0, 98.0)
            wob(ax, U(post), lw=1.8 if not c.soles else 1.6, closed=True, passes=1, amp=0.08)
        else:
            q = pose(np.array([(88, 0.6), (103, 0.6)]))
            wob(ax, U(q), lw=1.0, color=SOFT, passes=1, amp=0.03, over=0)
    if c.soles:
        bp = pose(c.band[0])
        wob(ax, U(bp), lw=RED_LW, color=RED, passes=1, amp=0.05, over=0)
        for p in (bp[0], bp[-1]):
            ax.plot(*U(np.array([p]))[0], "o", ms=5, color=RED, zorder=9)
    if c.lean and labels:
        # rake marks: dashed verticals at the front and back faces
        a = pose(np.array([(0, 0), (S_LEAN, T)])); b = pose(np.array([(D, 0), (D + S_LEAN, T)]))
        for p in (a, b):
            wob(ax, U(np.array([p[0], (p[0, 0], p[0, 1] + T + 6)])), lw=0.9, color=RED, passes=1,
                dashed=True, amp=0.03, over=0)
    if labels:
        if c.lean:
            txt = "leans back ≈ 10° (SILL dashed)" if not tilted else "front and back plumb"
            label(ax, -52, 70 if tilted else 56, txt, size=12.5, color=RED, ha="center")
        if c.soles and not tilted:
            label(ax, -52, -14, "two bands = the feet", size=12, color=RED, ha="center")
        if c.bar and not tilted:
            label(ax, -52, 52, "the bar = lower half of the back", size=12, color=RED, ha="center")
        if c.bar and tilted:
            label(ax, -52, 70, "swung 180°: the leg, a step left behind", size=12, color=RED, ha="center")
        if c.name == "SILL":
            if tilted:
                label(ax, -52, 70, "≈ 10° on its flip-down bar", size=12.5, ha="center")


def strapped_inset(ax, c, t=16.0, cd=84.0):
    """Packed: floss on a controller, keys up facing floss's base, bands wrapped round."""
    e = (D - cd)/2
    wob(ax, [(40, 0), (-125, 0)], lw=1.2, color=SOFT, passes=1, amp=0.1)
    ctrl = rounded([(e, 0), (e + cd, 0), (e + cd, t), (e, t)], [2, 2, 2, 2], per=4)[0]
    wob(ax, U(ctrl), lw=1.5, color=SOFT, closed=True, passes=1, amp=0.1)
    for i in range(7):   # key tops, facing up
        y = e + 8 + i*(cd - 16)/6
        wob(ax, U(np.array([(y - 3.5, t), (y - 3.5, t - 3), (y + 3.5, t - 3), (y + 3.5, t)])), lw=0.7,
            color=SOFT, passes=1, amp=0.03, over=0)
    body = c.sec + [0, t + 0.5]
    wob(ax, U(body), lw=2.2, closed=True)
    o = np.array(c.plate_o) + [0, t + 0.5]
    stubs(ax, U, o, (1, 0), (22, 42))
    k = S_LEAN/T if c.lean else 0.0
    ob = BAND + 0.3
    zb = t + 0.5
    path = np.array([(-ob + k*12, zb + 12), (-ob + k, zb + 1), (-ob, zb - 0.3), (e - 1.2, -ob), (e + cd + 1.2, -ob),
                     (D + ob, zb - 0.3), (D + ob + k, zb + 1), (D + ob + k*14, zb + 14)])
    wob(ax, U(path), lw=RED_LW, color=RED, passes=1, amp=0.05, over=0)
    for p in (path[0], path[-1]):
        ax.plot(*U(np.array([p]))[0], "o", ms=5, color=RED, zorder=9)
    label(ax, -52, 66, "packed: strapped to a controller", size=12, color=RED, ha="center")
    label(ax, -52, -12, "keys up, under floss", size=10.5, color=SOFT, ha="center")


# ------------------------------------------------------------------ 3/4 views
def grille(ax, cam, fr):
    o, eu, ev, en = fr
    gc = o + eu*243 + ev*72
    wob(ax, cam.P(plane_circle(gc, eu, ev, 21, n=40)), lw=1.1, closed=True, passes=1, amp=0.15, z=5.7)
    for i in range(-3, 4):
        x = i*5.5; hh = math.sqrt(max(21**2 - x**2, 0)) - 5
        wob(ax, cam.P(np.array([gc + eu*x - ev*hh, gc + eu*x + ev*hh])), lw=0.9, passes=1, amp=0.05,
            over=0, z=5.7)


def quad3(ax, cam, pts3, color=RED, lw=1.6, z=6.0, fill=PAPER):
    P = cam.P(np.asarray(pts3))
    ax.fill(P[:, 0], P[:, 1], color=fill, zorder=z)
    wob(ax, P, lw=lw, color=color, closed=True, passes=1, amp=0.05, z=z + 0.1)


def to3(x, yz):
    yz = np.asarray(yz).reshape(-1, 2)
    return np.column_stack([np.full(len(yz), x), yz])


def concept_34(ax, cam, c, kb=True, flat=False):
    pose = c.pose_flat if flat else c.pose_tilt
    if flat:
        sec = pose(c.sec); m = c.m
        S = Mesh(sec, 0, W, r_plan=17.5, r_roll=3, mids=[m[0], m[1]], soft_mids=[m[2], m[3]])
        draw_mesh(ax, cam, S, z=4)
        o2, e2 = plate_world(c, pose); fr = plate3(o2, e2)
        field3(ax, cam, fr, 6, 99); grille(ax, cam, fr); controls3(ax, cam, fr, sill_items())
        rc = pose(np.array([(52 + (S_LEAN/2 if c.lean else 0), 17)]))[0]
        end_rings3(ax, cam, S, tuple(rc))
        return
    # BAR: the mesh uses the plain slab (draw_mesh's visibility test can't take the concave notch);
    # the step is drawn on the right end face below
    sec = pose(c.sec)
    m = c.m
    mids = [m[0], m[1]]
    soft = [m[2], m[3]]
    S = Mesh(sec, 0, W, r_plan=17.5, r_roll=3, mids=mids, soft_mids=soft)
    if c.bar:
        bsec = pose(c.bar_body)
    else:
        bsec = world_post(pose, 90.0, 98.0)
    B = Mesh(bsec, c.bar_x[0], c.bar_x[1], r_plan=3, r_roll=1.5)
    draw_mesh(ax, cam, B, lw=1.6, z=3, color=RED if c.bar else INK)
    draw_mesh(ax, cam, S, z=4)
    o2, e2 = plate_world(c, pose)
    fr = plate3(o2, e2)
    field3(ax, cam, fr, 6, 99)
    grille(ax, cam, fr)
    controls3(ax, cam, fr, sill_items())
    rc = pose(np.array([(52 + (S_LEAN/2 if c.lean else 0), 17)]))[0]
    xc = end_rings3(ax, cam, S, tuple(rc))
    if c.bar:
        st = pose(np.array([(100, 0.5), (100, 17.5), (D - 0.5, 17.5)]))
        wob(ax, cam.P(to3(xc + 0.3, st)), lw=1.6, color=RED, passes=1, amp=0.03, over=0, z=6)
    if c.soles:     # the band loops on the front face, x 30-50 and 230-250
        k = S_LEAN/T if c.lean else 0.0
        for x0 in (30, 230):
            yz = pose(np.array([(-BAND - 0.3 + k*(-1), -1.2), (-BAND - 0.3 + k*13, 13)]))
            q = [to3(x0, yz[0])[0], to3(x0 + 20, yz[0])[0], to3(x0 + 20, yz[1])[0], to3(x0, yz[1])[0]]
            quad3(ax, cam, q, lw=1.8, z=6.6)
            pk = pose(np.array([(-BAND - 0.6 + k*9, 9)]))[0]
            cc = plane_circle(np.array([x0 + 10, pk[0], pk[1]]), np.array([1, 0, 0]),
                              np.array([0, -math.sin(pose.th) * 0 + 0, 1]), 2.6, n=14)
            wob(ax, cam.P(cc), lw=1.1, color=RED, closed=True, passes=1, amp=0.03, z=6.8)
    if kb: draw_keyboard(ax, cam, W/2 - 165, KB_Y0)


CAM_R = Cam(-146, 22)


def bar_rear(ax, cam=CAM_R):
    """BAR from behind, flat: the signature is a strip along the lower half of the back."""
    sec, m = sec_slab()
    S = Mesh(sec, 0, W, r_plan=17.5, r_roll=3, mids=[m[0], m[1]], soft_mids=[m[2], m[3]])
    draw_mesh(ax, cam, S, z=4)
    y = D + 0.2
    # the strip: top line at z 17.5 between the caps, ends, sparse hatching
    x0, x1 = 17.5, W - 17.5
    wob(ax, cam.P(np.array([(x0, y, 17.5), (x1, y, 17.5)])), lw=2.0, color=RED, passes=1, amp=0.06, z=6)
    for x in (x0, x1):
        wob(ax, cam.P(np.array([(x, y, 0.8), (x, y, 17.5)])), lw=2.0, color=RED, passes=1, amp=0.04, over=0, z=6)
    for i in range(1, 24):
        x = x0 + i*(x1 - x0)/24
        wob(ax, cam.P(np.array([(x - 4, y, 2), (x + 4, y, 15.5)])), lw=0.8, color=RED, passes=1, amp=0.02,
            over=0, z=6)


def bounds(cam, meshes_pts, pad=6):
    P = cam.P(np.vstack(meshes_pts))
    return P[:, 0].min() - pad, P[:, 0].max() + pad, P[:, 1].min() - pad, P[:, 1].max() + pad + 4


def b34_all():
    pts = []
    for nm in LIVE:
        c = make(nm)
        sec = c.pose_tilt(c.tsec)
        pts.append(Mesh(sec, 0, W).R.reshape(-1, 3))
    pts.append(kb_mesh(W/2 - 165, KB_Y0).R.reshape(-1, 3))
    return bounds(CAM, pts)


# ------------------------------------------------------------------ thumbnails
def silhouettes(c, tilted):
    out = []
    if tilted:
        for p, k in tilted_parts(c): out.append(p)
    else:
        for p, k in flat_parts(c): out.append(p)
    return out


def thumb(ax, c, tilted, ox):
    for p in silhouettes(c, tilted):
        q = np.column_stack([ox - p[:, 0], p[:, 1]])
        ax.fill(q[:, 0], q[:, 1], color=INK, zorder=3)


# ------------------------------------------------------------------ text
LIVE = ["SILL", "LEAN", "SOLES", "BAR", "LEAN + SOLES"]

INFO = {
    "SILL": ("round 2 · the baseline",
             "280 × 105 × 35 · flat or ≈ 10° on one flip-down bar under the back. Calm, the flattest pack, "
             "one moving part. You said it isn't distinctive enough: the idea hides underneath."),
    "LEAN": ("the outline is the tilt",
             "280 × 111 × 35 · flat, the slab leans back ≈ 10°; on its bar, the front and back go plumb and "
             "only the plate slopes. The rake is the bar's own angle. The only one whose outline changes. "
             "Watch: flat, the back isn't square to the base (your GNOMON note)."),
    "SOLES": ("your bands, as the feet",
              "280 × 105 × 35 · two silicone bands are the only feet; unhook the fronts and they wrap a "
              "controller underneath, keys facing floss. One part, three jobs (feet, grip, carry). "
              "Honest: the end outline is SILL's; what's new is two loops at the front edge."),
    "BAR": ("the bar you can see",
            "280 × 105 × 35 · ≈ 10.3° · the lower half of the back is the bar (a contrasting print, "
            "printed-metal caps carry its pin); swing it 180° and it's the leg. "
            "The signature faces away from you: from the player's side it's SILL plus a step."),
    "LEAN + SOLES": ("both, still one moving part",
                     "280 × 111 × 35 · LEAN's outline with SOLES' bands. The outline changes and the bands "
                     "give it a line you see from the front. Costs: LEAN's back question plus SOLES' "
                     "underside hold. It reads."),
}

KILLED = ["C NOSING", "D2 SHOCK CORD", "D3 BAR CLASP", "E SPLIT SLAB"]
KINFO = {
    "C NOSING": ("a window-sill lip over the controller",
                 "the undercut leaves 5 mm of lip over a 25 mm controller; the lip holds no controls "
                 "(D grows to 120); a wrist on it tips floss at ≈ 23 N."),
    "D2 SHOCK CORD": ("bungee laced through cleats underneath",
                      "more moves (lace, tension, cleat) and loose ends; the X crosses the bar's band; "
                      "no better fit than the bands."),
    "D3 BAR CLASP": ("the bar swings past 90° to hook the controller",
                     "fits one controller depth (≈ 95) and ≤ 15 thick, and holding it shut needs a latch: "
                     "a second moving part."),
    "E SPLIT SLAB": ("the top layer hinges up like a typewriter lid",
                     "two joints, a harness flexed through the hinge every session, and the gap breaks a "
                     "ported speaker box. It looks propped."),
}


def director():
    p = os.path.join(HERE, "r4_director.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def director_box(fig, D_, key, bx, by, bw, bh, wrap=78, fs=11.2, hfs=12):
    fig.patches.append(plt.Rectangle((bx, by), bw, bh, transform=fig.transFigure, fill=False,
                                     ec=SOFT, lw=1.2, ls=(0, (4, 3))))
    t = D_.get(key, ["[pending]", "[pending]", "[pending]"])
    H = fig.get_size_inches()[1]
    line = (fs*1.25/72)/H
    yy = by + bh - 0.08/H
    for k, v in (("Director's score", t[0]), ("Opinion", t[1]), ("What I'd change", t[2])):
        fig.text(bx + 0.008, yy, f"{k}", fontsize=hfs, weight="bold", color=INK, va="top")
        wl = textwrap.wrap(str(v), wrap) or [str(v)]
        fig.text(bx + 0.008, yy - line*1.05, "\n".join(wl), fontsize=fs,
                 color=INK if v != "[pending]" else SOFT, va="top", linespacing=1.2)
        yy -= line*1.0 + line*1.2*len(wl) + 0.03/H


# ------------------------------------------------------------------ sheet 1
EVF = (-124, 56, -20, 74)   # end-view frame (u, z): one scale for every end view on both sheets


def sheet_live(path):
    Dj = director()
    Wi, Hi = 14.0, 38.5
    fig = plt.figure(figsize=(Wi, Hi), dpi=110, facecolor=PAPER)
    fy = lambda inch: 1 - inch/Hi
    fig.text(0.035, fy(0.35), "floss: round 4, SILL made more distinctive (1 of 2: live)", fontsize=27,
             weight="bold", color=INK, va="top")
    fig.text(0.035, fy(0.85), "line sketches · end views from the right end, player on the left, one scale · "
             "3/4 views one scale · red = this round's move", fontsize=14.5, color=SOFT, va="top")
    B34 = b34_all()
    top = 1.35
    RH = 6.7
    for i, nm in enumerate(LIVE):
        c = make(nm)
        y0 = top + i*RH
        sub, trade = INFO[nm]
        fig.text(0.035, fy(y0), nm, fontsize=25, weight="bold", color=INK, va="top")
        fig.text(0.035 + 0.0185*len(nm) + 0.02, fy(y0 + 0.05), sub, fontsize=15.5, color=RED if nm != "SILL" else SOFT,
                 va="top")
        # ends row
        eh = 2.3
        ey = y0 + 0.5
        for j, (tilted, cap) in enumerate(((False, "flat"), (True, "tilted"))):
            ax = fig.add_axes([0.01 + j*0.33, fy(ey + eh), 0.32, eh/Hi]); setup(ax, *EVF, flip=r2.FLIP)
            end_view(ax, c, tilted, ghost_sill=(c.lean and not tilted))
            ax.text(0.02, 0.98, cap, transform=ax.transAxes, fontsize=12, color=SOFT, va="top")
        ax = fig.add_axes([0.67, fy(ey + eh), 0.32, eh/Hi])
        if c.soles:
            setup(ax, *EVF, flip=r2.FLIP); strapped_inset(ax, c)
        elif c.bar:
            pts = [Mesh(sec_slab()[0], 0, W).R.reshape(-1, 3)]
            setup(ax, *bounds(CAM_R, pts, pad=4)); bar_rear(ax)
            ax.text(0.02, 0.98, "from behind (flat)", transform=ax.transAxes, fontsize=12, color=RED, va="top")
        else:
            sec = c.pose_flat(c.sec)
            setup(ax, *bounds(CAM, [Mesh(sec, 0, W).R.reshape(-1, 3)], pad=4))
            concept_34(ax, CAM, c, flat=True)
            ax.text(0.02, 0.98, "flat",
                    transform=ax.transAxes, fontsize=12, color=SOFT, va="top")
        # 3/4 + text
        iy = ey + eh + 0.05
        ih = 3.35
        ax = fig.add_axes([0.0, fy(iy + ih), 0.56, ih/Hi]); setup(ax, *B34)
        concept_34(ax, CAM, c)
        ax.text(0.03, 0.97, "playing, ≈ 10°", transform=ax.transAxes, fontsize=12, color=SOFT, va="top")
        fig.text(0.575, fy(iy + 0.05), textwrap.fill(trade, 52), fontsize=13.2, color=INK, va="top",
                 linespacing=1.3)
        director_box(fig, Dj, nm, 0.57, fy(iy + ih), 0.415, 1.98/Hi, wrap=66, fs=10.6, hfs=11.5)
        if i < len(LIVE) - 1:
            fig.add_artist(plt.Line2D([0.03, 0.97], [fy(y0 + RH - 0.12)]*2, color="#d8d0c3", lw=1.2))
    # thumbnail strip
    ty = top + len(LIVE)*RH + 0.05
    fig.text(0.035, fy(ty), "Thumbnail test: every outline filled black (flat above, tilted below)",
             fontsize=17, weight="bold", color=INK, va="top")
    fig.text(0.035, fy(ty + 0.38), "the bands and the bar's strip vanish at this size; only LEAN changes the outline",
             fontsize=13.5, color=SOFT, va="top")
    ax = fig.add_axes([0.02, fy(ty + 0.8 + 2.1), 0.96, 2.1/Hi])
    span = 150
    xs = [i*span for i in range(len(LIVE))]
    ax.set_xlim(-25, xs[-1] + 135); ax.set_ylim(-70, 66); ax.set_aspect("equal"); ax.axis("off")
    for nm, x in zip(LIVE, xs):
        c = make(nm)
        ax.text(x + 55, 64, nm, fontsize=14, weight="bold", color=INK, ha="center", va="top")
        for tilted, dz in ((False, 0), (True, -62)):
            for p in silhouettes(c, tilted):
                q = np.column_stack([x + p[:, 0], dz + p[:, 1]])
                ax.fill(q[:, 0], q[:, 1], color=INK)
    fig.savefig(path, facecolor=PAPER); plt.close(fig)


# ------------------------------------------------------------------ sheet 2: killed
def nosing_end(ax):
    t = 25.0
    ground_kb(ax, U, kb=False)
    body = rounded([(15, 0), (D, 0), (D, T), (0, T), (0, t + 4.6), (15, t + 4.6)], [3, 3, 8, 2.6, 1.5, 1], per=6)[0]
    wob(ax, U(body), lw=2.4, closed=True)
    stubs(ax, U, (0, T), (1, 0), (22, 42))
    ctrl = np.array([(12, 0), (-72, 0), (-72, t), (12, t)])
    wob(ax, U(ctrl), lw=1.4, color=SOFT, closed=True, passes=1, amp=0.1)
    # wrist arrow at the lip
    ax.annotate("", xy=tuple(U(np.array([(3, T + 2)]))[0]), xytext=tuple(U(np.array([(3, T + 26)]))[0]),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=2.2), zorder=9)
    label(ax, -10, T + 36, "wrist ≈ 23 N lifts the back", size=11.5, color=RED, ha="center")
    label(ax, -30, 12, "25 mm\ncontroller", size=10.5, color=SOFT, ha="center")
    leader(ax, (-60, T + 14), tuple(U(np.array([(7, t + 7)]))[0]), color=RED)
    label(ax, -60, T + 16, "5 mm of lip left", size=11, color=RED, ha="center", va="bottom")


def cord_plan(ax):
    """Underside plan (looking up): slab, controller under it, cord X through cleats."""
    sl = rounded([(0, 0), (W, 0), (W, D), (0, D)], [17.5]*4, per=8)[0]
    ct = np.array([(-22, 10.5), (W + 22, 10.5), (W + 22, 94.5), (-22, 94.5)])
    wob(ax, ct, lw=1.3, color=SOFT, closed=True, passes=1, amp=0.1)
    wob(ax, sl, lw=2.2, closed=True, amp=0.2)
    # the bar's band along the back (dashed)
    wob(ax, np.array([(22, 88), (258, 88), (258, 102), (22, 102)]), lw=1.0, color=SOFT, closed=True,
        passes=1, dashed=True, amp=0.05)
    cleats = [(40, -3), (140, -3), (240, -3), (40, 108), (140, 108), (240, 108)]
    for x, y in cleats:
        wob(ax, np.array([(x - 5, y - 2), (x + 5, y - 2), (x + 5, y + 2), (x - 5, y + 2)]), lw=1.2,
            closed=True, passes=1, amp=0.03)
    path = [(40, -3), (140, 108), (240, -3), (240, 108), (140, -3), (40, 108), (40, -3)]
    wob(ax, np.array(path), lw=2.2, color=RED, passes=1, amp=0.1, over=0)
    ax.text(140, 118, "seen from underneath: the cord's X crosses the bar's band", fontsize=11, color=RED,
            ha="center", va="bottom")
    ax.text(W + 30, 52, "loose\nends", fontsize=10.5, color=SOFT, ha="left", va="center")


def clasp_end(ax):
    t = 15.0
    ground_kb(ax, U, kb=False)
    body = sec_slab()[0] + [0, t + 0.5]
    wob(ax, U(body), lw=2.2, closed=True)
    stubs(ax, U, (0, T + t + 0.5), (1, 0), (22, 42))
    ctrl = np.array([(5, 0), (100, 0), (100, t), (5, t)])
    wob(ax, U(ctrl), lw=1.4, color=SOFT, closed=True, passes=1, amp=0.1)
    ctrl2 = np.array([(15, 0), (94, 0), (94, t), (15, t)])
    wob(ax, U(ctrl2), lw=0.9, color=SOFT, closed=True, passes=1, dashed=True, amp=0.05)
    # bar: hinge at the back, swung down past 90 to hook the controller's back edge
    bar = np.array([(103, t + 0.5), (106.5, t + 0.5), (106.5, -3), (97, -3), (97, -0.2), (103, -0.2)])
    wob(ax, U(bar), lw=2.2, color=RED, closed=True, passes=1, amp=0.05)
    ax.plot(*U(np.array([(104.5, t + 1.5)]))[0], "o", ms=6, mfc=PAPER, mec=RED, mew=1.6, zorder=9)
    hook = np.array([(2, t + 6), (-1.5, t + 6), (-1.5, -3), (8, -3), (8, -0.2), (2, -0.2)])
    wob(ax, U(hook), lw=1.6, closed=True, passes=1, amp=0.05)
    label(ax, -52, 66, "fits one depth (≈ 95); needs a latch", size=11.5, color=RED, ha="center")
    label(ax, -52, -14, "dashed: an 84 deep controller falls out", size=10.5, color=SOFT, ha="center")


def split_end(ax):
    ground_kb(ax, U, kb=False)
    base = rounded([(0, 0), (D, 0), (D, 12), (0, 12)], [3, 3, 1, 1], per=5)[0]
    wob(ax, U(base), lw=2.2, closed=True)
    th = math.radians(10)
    lid = rounded([(0, 0), (D, 0), (D, 23), (0, 23)], [1, 1, 8, 8], per=6)[0]
    lid = rot2(lid, th) + [0, 12.2]
    wob(ax, U(lid), lw=2.4, closed=True)
    stubs(ax, U, rot2([(0, 23)], th)[0] + [0, 12.2], (math.cos(th), math.sin(th)), (22, 42))
    ax.plot(*U(np.array([(1.5, 12.5)]))[0], "o", ms=7, mfc=PAPER, mec=INK, mew=1.6, zorder=9)
    wob(ax, U(np.array([(92, 12), (92, 12 + 92*math.tan(th) - 0.5)])), lw=1.8, passes=1, amp=0.03, over=0)
    # harness through the hinge
    wob(ax, U(np.array([(20, 5), (6, 8), (4, 16), (14, 20)])), lw=1.6, color=RED, passes=1, amp=0.1,
        dashed=True, over=0)
    label(ax, 30, 40, "harness flexes\nthrough the hinge", size=10.5, color=RED, ha="center")
    label(ax, -60, 70, "a gap that changes size: no ported box", size=11.5, color=RED, ha="center")
    label(ax, -60, -14, "front hinge + a stay: two joints", size=10.5, color=SOFT, ha="center")


KFUN = {"C NOSING": nosing_end, "D2 SHOCK CORD": cord_plan, "D3 BAR CLASP": clasp_end, "E SPLIT SLAB": split_end}


def sheet_killed(path):
    Dj = director()
    Wi, Hi = 14.0, 17.0
    fig = plt.figure(figsize=(Wi, Hi), dpi=110, facecolor=PAPER)
    fy = lambda inch: 1 - inch/Hi
    fig.text(0.035, fy(0.35), "floss: round 4 (2 of 2: killed, with why)", fontsize=27, weight="bold",
             color=INK, va="top")
    fig.text(0.035, fy(0.85), "same end-view scale as sheet 1 · killed by systems, round 4 turn 1",
             fontsize=14.5, color=SOFT, va="top")
    cw = 0.47
    for i, nm in enumerate(KILLED):
        r, cidx = divmod(i, 2)
        x0 = 0.025 + cidx*(cw + 0.03)
        y0 = 1.35 + r*7.75
        sub, why = KINFO[nm]
        fig.text(x0 + 0.01, fy(y0), nm, fontsize=22, weight="bold", color=RED, va="top")
        fig.text(x0 + 0.01, fy(y0 + 0.45), sub, fontsize=13.5, color=SOFT, va="top")
        ax = fig.add_axes([x0, fy(y0 + 0.8 + 2.6), cw, 2.6/Hi])
        if nm == "D2 SHOCK CORD":
            setup(ax, -40, W + 60, -20, 135)
        else:
            setup(ax, *EVF, flip=r2.FLIP)
        KFUN[nm](ax)
        ax.text(0.5, 0.5, "KILLED", transform=ax.transAxes, fontsize=40, color=RED, alpha=0.10,
                ha="center", va="center", rotation=10, weight="bold", zorder=0)
        fig.text(x0 + 0.01, fy(y0 + 3.55), textwrap.fill("Killed because: " + why, 54), fontsize=13,
                 color=RED, va="top", linespacing=1.3)
        director_box(fig, Dj, nm, x0 + 0.005, fy(y0 + 7.45), cw - 0.01, 2.55/Hi, wrap=62, fs=11.5, hfs=12)
    fig.add_artist(plt.Line2D([0.5, 0.5], [fy(16.8), fy(1.2)], color="#d8d0c3", lw=1.2))
    fig.add_artist(plt.Line2D([0.03, 0.97], [fy(9.0)]*2, color="#d8d0c3", lw=1.2))
    fig.savefig(path, facecolor=PAPER); plt.close(fig)


# ------------------------------------------------------------------ per-concept sketches
def single(path, nm):
    c = make(nm)
    Wi, Hi = 9.0, 11.5
    fig = plt.figure(figsize=(Wi, Hi), dpi=170, facecolor=PAPER)
    fig.text(0.05, 0.98, nm, fontsize=26, weight="bold", color=INK, va="top")
    fig.text(0.05, 0.948, INFO[nm][0] + " · sketch · round 4", fontsize=13.5, color=RED, va="top")
    for j, (tilted, cap) in enumerate(((False, "flat"), (True, "tilted"))):
        ax = fig.add_axes([0.02 + j*0.49, 0.72, 0.47, 0.19]); setup(ax, *EVF, flip=r2.FLIP)
        end_view(ax, c, tilted, ghost_sill=(c.lean and not tilted))
        ax.text(0.02, 0.98, cap, transform=ax.transAxes, fontsize=11, color=SOFT, va="top")
    ax = fig.add_axes([0.0, 0.33, 1.0, 0.38]); setup(ax, *b34_all())
    concept_34(ax, CAM, c)
    if c.soles or c.bar:
        ax = fig.add_axes([0.25, 0.14, 0.5, 0.18])
        if c.soles:
            setup(ax, *EVF, flip=r2.FLIP); strapped_inset(ax, c)
        else:
            setup(ax, *bounds(CAM_R, [Mesh(sec_slab()[0], 0, W).R.reshape(-1, 3)], pad=4)); bar_rear(ax)
            ax.text(0.0, 1.0, "from behind (flat)", transform=ax.transAxes, fontsize=11, color=RED, va="top")
    fig.text(0.05, 0.12, textwrap.fill(INFO[nm][1], 78), fontsize=12.5, color=INK, va="top", linespacing=1.35)
    fig.savefig(path, facecolor=PAPER); plt.close(fig)


if __name__ == "__main__":
    base = os.path.join(HERE, "..")
    sheet_live(os.path.join(base, "r4-sketches.png"))
    sheet_killed(os.path.join(base, "r4-sketches-killed.png"))
    single(os.path.join(base, "r4-lean", "sketch.png"), "LEAN")
    single(os.path.join(base, "r4-rigged", "sketch.png"), "SOLES")
    single(os.path.join(base, "r4-bar", "sketch.png"), "BAR")
    print("ok")
