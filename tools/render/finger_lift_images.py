"""Finger-lift hardware pictures for docs/finger-lifts.md.

Hardware is drawn as simple stand-ins (cylinders, a coil, a hex nut) at the
positions measured on the inboard arm. Sizes are nominal catalogue sizes, so
treat the pictures as a guide to order and position, not exact shapes.

    python3 finger_lift_images.py            # writes docs/images/finger_lift_*.png
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import *

OUT = os.path.join(REPO, 'docs', 'images')
P = load()
IN = 25.4

# ---------------------------------------------------------------- measured positions (inboard arm, rest)
U_Y, U_Z = 183.29, 390.05                       # upper guide screw axis, along +x
EAR_IN, EAR_OUT = 36.44, 55.49                  # outer faces of the lift ears
BA = np.array([0, -0.174, 0.985]); BA /= np.linalg.norm(BA)   # spring bore axis (up)
BC = np.array([46.03, 182.4, 395.0])            # point on the bore axis; distances below are from here
SPRING_LO, SCREW_TIP, SEAT_LO, ARM_TOP = -2.64, 7.47, 9.38, 17.0
LA = np.array([0, 0.985, 0.174]); LA /= np.linalg.norm(LA)    # lower guide screw axis (toward the arm)
LC = np.array([48.45, 189.48, 334.11])          # point on the 4-40 insert axis
BOSS = -1.02                                    # arm boss face (insert flush), lift front face is -7.60

STEEL = (0.22, 0.22, 0.25)
NYLON = (0.40, 0.40, 0.43)
BRASS = (0.86, 0.66, 0.26)
SPRING = (0.78, 0.80, 0.84)


def frame(axis):
    a = np.asarray(axis, float); a /= np.linalg.norm(a)
    t = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 0, 1.0])
    e1 = np.cross(a, t); e1 /= np.linalg.norm(e1)
    return a, e1, np.cross(a, e1)


def place(m, origin, axis):
    """m is built along +z from z=0; put it at origin pointing along axis."""
    a, e1, e2 = frame(axis)
    T = np.eye(4); T[:3, 0], T[:3, 1], T[:3, 2], T[:3, 3] = e1, e2, a, origin
    m = m.copy(); m.apply_transform(T)
    return m


def cyl(r, z0, z1, sections=40):
    m = trimesh.creation.cylinder(radius=r, height=z1 - z0, sections=sections)
    m.apply_translation((0, 0, (z0 + z1) / 2))
    return m


def tube(ro, ri, z0, z1):
    m = trimesh.creation.annulus(r_min=ri, r_max=ro, height=z1 - z0, sections=48)
    m.apply_translation((0, 0, (z0 + z1) / 2))
    return m


def hexnut(af, t, hole):
    m = trimesh.creation.cylinder(radius=af / np.sqrt(3), height=t, sections=6)
    h = trimesh.creation.cylinder(radius=hole / 2, height=t * 2, sections=24)
    m = m.difference(h, engine='manifold')
    m.apply_translation((0, 0, t / 2))
    return m


def screw(head_d, head_h, d, length):
    """Head on z<0, shank 0..length."""
    return trimesh.util.concatenate([cyl(head_d / 2, -head_h, 0), cyl(d / 2, 0, length, 24)])


def coil(od, wire, length, turns, closed_ends=True):
    rc = (od - wire) / 2
    n = int(turns * 48)
    t = np.linspace(0, turns * 2 * np.pi, n)
    # closed ends: first and last turn flat
    s = t / t[-1]
    if closed_ends and turns > 3:
        u = turns
        zt = np.interp(t / (2 * np.pi), [0, 1, u - 1, u], [0, wire, length - wire, length])
    else:
        zt = s * length
    path = np.stack([rc * np.cos(t), rc * np.sin(t), zt], 1)
    ring = 10
    verts, faces = [], []
    for i in range(n):
        tan = path[min(i + 1, n - 1)] - path[max(i - 1, 0)]; tan /= np.linalg.norm(tan)
        rad = np.array([np.cos(t[i]), np.sin(t[i]), 0])
        b = np.cross(tan, rad); b /= np.linalg.norm(b)
        nrm = np.cross(b, tan)
        for k in range(ring):
            a = 2 * np.pi * k / ring
            verts.append(path[i] + wire / 2 * (np.cos(a) * nrm + np.sin(a) * b))
    for i in range(n - 1):
        for k in range(ring):
            a0, a1 = i * ring + k, i * ring + (k + 1) % ring
            b0, b1 = a0 + ring, a1 + ring
            faces += [[a0, b0, a1], [a1, b0, b1]]
    return trimesh.Trimesh(np.array(verts), np.array(faces), process=False)


def crop(m, lo, hi):
    """Keep faces whose centre is inside the box (for framing only)."""
    c = m.triangles_center
    keep = np.all((c >= lo) & (c <= hi), axis=1)
    return trimesh.Trimesh(m.vertices, m.faces[keep], process=False)


def header(img, text, h=64):
    """Put a white title band above a BGR image."""
    W = img.shape[1]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, h)
    ctx = cairo.Context(surf)
    ctx.set_source_rgb(1, 1, 1); ctx.paint()
    ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(28); ctx.set_source_rgb(0.12, 0.13, 0.16)
    ctx.move_to(24, 44); ctx.show_text(text)
    band = np.ndarray((h, W, 4), np.uint8, surf.get_data())[:, :, :3].copy()
    return np.vstack([band, img])


def hardware(explode=False):
    """Return a list of (name, mesh, rgb) for one finger lift, plus label anchors."""
    e = 1.0 if explode else 0.0
    ux = np.array([1.0, 0, 0])
    items, anchors = [], {}
    # upper guide: #4-40 x 7/8 pan screw from inboard, 0.469 spacer between the ears, nut outboard
    o = np.array([EAR_IN - 26 * e, U_Y, U_Z])
    items.append(('hw_screw_up', place(screw(0.219 * IN, 0.080 * IN, 0.112 * IN, 0.875 * IN), o, ux), STEEL))
    anchors['screw_up'] = o + ux * (6 if e else -1.5)
    sp0 = (36.44 + 2.54 + 52.95) / 2 - 0.4688 * IN / 2
    o = np.array([sp0 - 16 * e, U_Y, U_Z])
    items.append(('hw_spacer_up', place(tube(0.094 * IN, 0.058 * IN, 0, 0.4688 * IN), o, ux), NYLON))
    anchors['spacer_up'] = o + ux * 6
    o = np.array([EAR_OUT + 16 * e, U_Y, U_Z])
    items.append(('hw_nut', place(hexnut(0.25 * IN, 0.094 * IN, 0.112 * IN), o, ux), STEEL))
    anchors['nut'] = o + ux * 1.2
    # spring, 1/4-20 insert, 1/4-20 x 3/8 cap screw along the bore
    if explode:
        s0, sl = ARM_TOP + 8, 1.0 * IN
    else:
        s0, sl = SPRING_LO, SCREW_TIP - SPRING_LO
    turns = 9 if explode else 9
    items.append(('hw_spring', place(coil(0.24 * IN, 0.02 * IN, sl, turns), BC + BA * s0, BA), SPRING))
    anchors['spring'] = BC + BA * (s0 + sl * 0.5) + np.array([0, 0, 0])
    ins0 = ARM_TOP + 8 + sl + 6 if explode else SEAT_LO
    items.append(('hw_insert_up', place(tube(0.178 * IN, 0.125 * IN, 0, ARM_TOP - SEAT_LO), BC + BA * ins0, BA), BRASS))
    anchors['insert_up'] = BC + BA * (ins0 + 4)
    sc0 = ins0 + (ARM_TOP - SEAT_LO) + (8 if explode else 0)
    items.append(('hw_cap', place(trimesh.util.concatenate([cyl(0.25 * IN / 2, -0.375 * IN, 0, 24),
                                                           cyl(0.375 * IN / 2, 0, 0.25 * IN)]),
                                  BC + BA * sc0, BA), STEEL))
    anchors['cap'] = BC + BA * (sc0 + 4)
    # lower guide: 4-40 insert in the arm, 9/32 spacer through the slot, #6 washer, #4-40 x 1/2 pan screw
    items.append(('hw_insert_lo', place(tube(0.087 * IN, 0.056 * IN, 0, 4.0), LC + LA * BOSS, LA), BRASS))
    anchors['insert_lo'] = LC + LA * (BOSS + 2) + np.array([0, 0, 0])
    spl = 9 / 32 * IN
    o = LC + LA * (BOSS - spl - 10 * e)
    items.append(('hw_spacer_lo', place(tube(0.094 * IN, 0.058 * IN, 0, spl), o, LA), NYLON))
    anchors['spacer_lo'] = o + LA * spl * 0.5
    o = LC + LA * (BOSS - spl - 0.8 - 20 * e)
    items.append(('hw_washer', place(tube(0.1875 * IN, 0.075 * IN, 0, 0.8), o, LA), STEEL))
    anchors['washer'] = o + LA * 0.4 - np.array([0, 0, 0.1875 * IN * 0.8])
    o = LC + LA * (BOSS - spl - 0.8 - 30 * e)
    items.append(('hw_screw_lo', place(screw(0.219 * IN, 0.080 * IN, 0.112 * IN, 0.5 * IN), o, LA), STEEL))
    anchors['screw_lo'] = o - LA * 1.0
    return items, anchors


LABELS = {
    'cap': ('1/4-20 x 3/8" cap screw', 'r'),
    'insert_up': ('1/4-20 heat-set insert', 'r'),
    'spring': ('Spring, 0.24" OD x 1.0" long', 'r'),
    'nut': ('#4-40 nut', 'r'),
    'spacer_up': ('Spacer #4 x 0.469" long', 'l'),
    'screw_up': ('#4-40 x 7/8" screw', 'l'),
    'insert_lo': ('4-40 heat-set insert', 'r'),
    'spacer_lo': ('Spacer #4 x 9/32" long', 'l'),
    'washer': ('#6 washer', 'l'),
    'screw_lo': ('#4-40 x 1/2" screw', 'l'),
}


def exploded():
    """Two views side by side: from inboard-aft (most parts) and from outboard (the nut side)."""
    hw, an = hardware(explode=True)
    lo, hi = np.array([20, 150, 318]), np.array([70, 240, 470])
    arm = crop(P['arm_in'], lo, hi)
    lift = crop(P['lift_in'], lo, hi)
    items = [('arm_in', arm, C['arm_in']), ('lift_in', lift, C['lift_in'])] + hw
    fit = [('l', lift, 0)] + hw
    left = [(LABELS[k][0], an[k], 'r') for k in LABELS if k not in ('nut', 'insert_lo')]
    left += [('Arm', (34.0, 196.0, 380.0), 'l'), ('Finger lift', (47.5, 178.0, 365.0), 'r')]
    render(items, az=35, el=22, size=(1000, 1200), margin=30, labels=left, fit_items=fit,
           out=os.path.join(OUT, '_fl_a.png'), depth_jump=0.8)
    right = [(LABELS['nut'][0], an['nut'], 'l'), (LABELS['spring'][0], an['spring'], 'l')]
    render(items, az=140, el=20, size=(760, 1200), margin=30, labels=right, fit_items=fit,
           out=os.path.join(OUT, '_fl_b.png'), depth_jump=0.8)
    ia = header(cv2.imread(os.path.join(OUT, '_fl_a.png')), 'Finger lift hardware, inboard arm (outboard is the same)')
    ib = header(cv2.imread(os.path.join(OUT, '_fl_b.png')), 'Seen from outboard: the nut side')
    sep = np.full((ia.shape[0], 6, 3), 210, np.uint8)
    cv2.imwrite(os.path.join(OUT, 'finger_lift_exploded.png'), np.hstack([ia, sep, ib]))
    os.remove(os.path.join(OUT, '_fl_a.png')); os.remove(os.path.join(OUT, '_fl_b.png'))


def section():
    """Two half-sections: upper at the spring bore (x = 46.03), lower at the 4-40 insert (x = 48.45)."""
    hw, an = hardware(explode=False)
    items = []
    big = 400
    for name, m, rgb in [('arm_in', P['arm_in'], C['arm_in']), ('lift_in', P['lift_in'], C['lift_in'])] + hw:
        parts = []
        for z0, z1, xc in ((362, 418, 46.03), (326, 362, 48.45)):
            keep = box((xc, 163, z0), (xc + 60, 203, z1))
            try:
                piece = m.intersection(keep, engine='manifold') if m.is_watertight else None
            except Exception:
                piece = None
            if piece is None:
                c = m.triangles_center
                k = (c[:, 0] >= xc) & (c[:, 2] >= z0) & (c[:, 2] < z1)
                piece = trimesh.Trimesh(m.vertices, m.faces[k], process=False)
            if len(piece.faces):
                parts.append(piece)
        if parts:
            items.append((name, trimesh.util.concatenate(parts), rgb))
    labels = [(LABELS[k][0], an[k], 'r' if LABELS[k][1] == 'l' else 'l') for k in LABELS if k not in ('screw_up', 'nut')]
    labels += [('Spring sits on the spacer, pushes the lift down', BC + BA * (SPRING_LO - 0.3) + np.array([0, -3, 0]), 'l')]
    tmp = os.path.join(OUT, '_fl_s.png')
    render(items, az=0, el=0, size=(1400, 1420), margin=40, labels=labels, out=tmp, depth_jump=0.6, edge_deg=35)
    img = header(cv2.imread(tmp), 'Cut through the arm and lift, seen from inboard (forward is right)')
    cv2.imwrite(os.path.join(OUT, 'finger_lift_section.png'), img)
    os.remove(tmp)


if __name__ == '__main__':
    exploded()
    section()
    print('done')
