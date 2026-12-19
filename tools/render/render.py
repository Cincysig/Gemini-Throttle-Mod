"""CAD-style renders of the Gemini throttle mod from the print STLs.

World frame = OpenHornet left-console model, mm: x outboard, y aft, z up.
"""
import ctypes, math, os, sys
import numpy as np
import trimesh
import cv2
import cairocffi as cairo

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
PRINT = os.path.join(REPO, 'print')

lib = ctypes.CDLL(os.path.join(HERE, 'librast.so'))
F = np.ctypeslib.ndpointer(np.float32, flags='C')
I = np.ctypeslib.ndpointer(np.int32, flags='C')
lib.raster.argtypes = [ctypes.c_int, F, F, F, F, F, I, ctypes.c_int, ctypes.c_int, F, F, F, I]

PIVOT_Y, PIVOT_Z = 216.5, 220.0

# ---------------------------------------------------------------- geometry
QB_R = np.array([[0, 0, -1], [0, 1, 0], [1, 0, 0]], float)   # Fusion occurrence transform
QB_T = np.array([177.10, 215.97, 191.08])

FILES = {
    'cradle':   ('gemini_floor_cradle_v6_floor_screw_holes.stl', 'id'),
    'quadrant': ('quadrant_base_v7_csk_strip_screws.stl', 'qb'),
    'strip':    ('detent_wear_strip_v9_M3_csk_pilots.stl', 'qb'),
    'arm_in':   ('arm_inboard_Body107_v5_gemini_holes_fixed.stl', 'arm'),
    'arm_out':  ('arm_outboard_Body108_v7_voids_filled.stl', 'arm'),
    'lift_in':  ('finger_lift_inboard_Body88_v5_tip_gap.stl', 'arm'),
    'lift_out': ('finger_lift_outboard_Body84_v5_tip_gap.stl', 'arm'),
    'insert':   ('slot_insert_v6_black_PETG.stl', 'id'),
    'inlay':    ('slot_insert_v6_white_PETG_inlay.stl', 'id'),   # white PETG legend, flush in the insert
    'closeout': ('aft_closeout_v2_OH_travel.stl', 'id'),
    'rail':     ('OH4A1A1-20_sub_console_rail_MOD_v2_channel_to_y334.stl', 'id'),
}


def box(mn, mx):
    m = trimesh.creation.box(extents=np.subtract(mx, mn))
    m.apply_translation((np.array(mn) + np.array(mx)) / 2.0)
    return m


def load():
    parts = {}
    for k, (fn, xf) in FILES.items():
        m = trimesh.load(os.path.join(PRINT, fn))
        v = m.vertices.copy()
        if xf == 'qb':
            v = v @ QB_R.T + QB_T
        elif xf == 'arm':
            v[:, 1] += 32.0
        parts[k] = trimesh.Trimesh(v, m.faces, process=False)
    # WinWing Gemini, as modelled in the Fusion design (measured envelope boxes + axle)
    parts['gem_housing'] = box((8.7, 149.4, 165.5), (115.7, 293.6, 211.7))
    parts['gem_flange'] = box((8.7, 136.5, 162.5), (115.7, 306.5, 165.5))
    parts['gem_block_in'] = box((44.6, 198.6, 212.5), (52.9, 233.5, 257.5))
    parts['gem_block_out'] = box((68.5, 198.6, 212.5), (76.8, 233.5, 257.5))
    ax = trimesh.creation.cylinder(radius=6.5, height=32.2, sections=40)
    ax.apply_transform(trimesh.transformations.rotation_matrix(math.pi / 2, [0, 1, 0]))
    ax.apply_translation((60.7, PIVOT_Y, PIVOT_Z))
    parts['gem_axle'] = ax
    # OpenHornet console floor (OH4A1A1-33), cropped to the throttle bay
    parts['floor'] = box((-15, 70, 0), (175, 380, 19.05))
    return parts


GEMINI = ['gem_housing', 'gem_flange', 'gem_block_in', 'gem_block_out', 'gem_axle']
MOVING = ['arm_in', 'arm_out', 'lift_in', 'lift_out', 'gem_block_in', 'gem_block_out']


def rotate_x(mesh, deg):
    """Rotate about the Gemini lever axle; positive = forward (toward -y)."""
    a = math.radians(deg)
    v = mesh.vertices.copy()
    y = v[:, 1] - PIVOT_Y
    z = v[:, 2] - PIVOT_Z
    v[:, 1] = PIVOT_Y + y * math.cos(a) - z * math.sin(a)
    v[:, 2] = PIVOT_Z + y * math.sin(a) + z * math.cos(a)
    return trimesh.Trimesh(v, mesh.faces, process=False)


def moved(mesh, d):
    return trimesh.Trimesh(mesh.vertices + np.asarray(d, float), mesh.faces, process=False)


# ---------------------------------------------------------------- palette
C = {
    'cradle': (0.33, 0.52, 0.74), 'quadrant': (0.90, 0.58, 0.24), 'strip': (0.84, 0.30, 0.28),
    'arm_in': (0.38, 0.66, 0.44), 'arm_out': (0.38, 0.66, 0.44),
    'lift_in': (0.62, 0.48, 0.78), 'lift_out': (0.62, 0.48, 0.78),
    'insert': (0.92, 0.80, 0.33), 'inlay': (0.97, 0.97, 0.95), 'closeout': (0.42, 0.74, 0.80), 'rail': (0.74, 0.60, 0.48),
    'gemini': (0.26, 0.27, 0.30), 'floor': (0.86, 0.86, 0.84),
    'old': (0.80, 0.81, 0.83), 'new': (0.96, 0.55, 0.18), 'part': (0.44, 0.50, 0.58),
}


def color_of(name):
    if name.startswith('gem_'):
        return C['gemini']
    return C.get(name, C['part'])


# ---------------------------------------------------------------- camera / raster
def camera(az, el):
    """az: degrees around z from the inboard side (-x) toward aft (+y); el: degrees up."""
    a, e = math.radians(az), math.radians(el)
    to_cam = np.array([-math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)])
    f = -to_cam
    up = np.array([0, 0, 1.0])
    r = np.cross(f, up); r /= np.linalg.norm(r)
    u = np.cross(r, f)
    return r, u, f


def render(items, az=35, el=28, size=(1600, 1000), margin=60, ss=2, labels=None, out=None,
           title=None, fit_items=None, edge_deg=28, depth_jump=2.5):
    """items: list of (name, mesh, rgb). labels: list of (text, xyz, side) side in 'l','r','t','b'."""
    W, H = size[0] * ss, size[1] * ss
    r, u, f = camera(az, el)
    allv = np.vstack([m.vertices for _, m, _ in (fit_items or items)])
    px, py = allv @ r, allv @ u
    sx0, sx1, sy0, sy1 = px.min(), px.max(), py.min(), py.max()
    mrg = margin * ss
    scale = min((W - 2 * mrg) / (sx1 - sx0), (H - 2 * mrg) / (sy1 - sy0))
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2

    def proj(p):
        p = np.atleast_2d(p)
        return np.stack([W / 2 + (p @ r - cx) * scale, H / 2 - (p @ u - cy) * scale, p @ f], 1)

    L1 = np.array(-f * 0.55 + u * 0.65 - r * 0.45); L1 /= np.linalg.norm(L1)
    L2 = np.array(-f * 0.6 + r * 0.6 - u * 0.2); L2 /= np.linalg.norm(L2)
    SX, SY, SZ, COL, NRM, OID = [], [], [], [], [], []
    for i, (name, m, rgb) in enumerate(items):
        v = proj(m.vertices)
        tri = v[m.faces]
        n = m.face_normals
        shade = 0.42 + 0.48 * np.clip(n @ L1, 0, 1) + 0.18 * np.clip(n @ L2, 0, 1)
        col = np.clip(np.outer(shade, rgb), 0, 1)
        SX.append(tri[:, :, 0]); SY.append(tri[:, :, 1]); SZ.append(tri[:, :, 2])
        COL.append(col); NRM.append(n); OID.append(np.full(len(m.faces), i + 1))
    sx = np.ascontiguousarray(np.concatenate(SX).ravel(), np.float32)
    sy = np.ascontiguousarray(np.concatenate(SY).ravel(), np.float32)
    sz = np.ascontiguousarray(np.concatenate(SZ).ravel(), np.float32)
    col = np.ascontiguousarray(np.concatenate(COL).ravel(), np.float32)
    nrm = np.ascontiguousarray(np.concatenate(NRM).ravel(), np.float32)
    oid = np.ascontiguousarray(np.concatenate(OID), np.int32)
    zb = np.full(W * H, np.inf, np.float32)
    cb = np.ones(W * H * 3, np.float32)
    nb = np.zeros(W * H * 3, np.float32)
    ib = np.zeros(W * H, np.int32)
    lib.raster(len(oid), sx, sy, sz, col, nrm, oid, W, H, zb, cb, nb, ib)
    zb = zb.reshape(H, W); cb = cb.reshape(H, W, 3); nb = nb.reshape(H, W, 3); ib = ib.reshape(H, W)

    # outlines: object change, crease, or depth jump
    edge = np.zeros((H, W), bool)
    zf = np.where(np.isfinite(zb), zb, 1e6)
    cosd = math.cos(math.radians(edge_deg))
    for dy, dx in ((0, 1), (1, 0)):
        a = (slice(0, H - dy), slice(0, W - dx))
        b = (slice(dy, H), slice(dx, W))
        e = (ib[a] != ib[b])
        e |= (np.abs(zf[a] - zf[b]) > depth_jump)
        e |= ((nb[a] * nb[b]).sum(-1) < cosd) & (ib[a] > 0)
        edge[a] |= e
        edge[b] |= e
    img = (cb * 255).astype(np.uint8)
    img[edge] = (img[edge] * 0.25).astype(np.uint8) + 10
    img = cv2.resize(img, size, interpolation=cv2.INTER_AREA)

    # overlay labels with cairo
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, size[0], size[1])
    buf = np.ndarray((size[1], size[0], 4), np.uint8, surf.get_data())
    buf[:, :, 0] = img[:, :, 2]; buf[:, :, 1] = img[:, :, 1]; buf[:, :, 2] = img[:, :, 0]
    surf.mark_dirty()
    ctx = cairo.Context(surf)
    ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    if title:
        ctx.set_font_size(30)
        ctx.set_source_rgb(0.12, 0.13, 0.16)
        ctx.move_to(28, 48)
        ctx.show_text(title)
    if labels:
        names = [n for n, _, _ in items]
        anchors = []
        for text, key, side in labels:
            if isinstance(key, str):
                ids = [i + 1 for i, n in enumerate(names) if n == key]
                mask = np.isin(ib, ids)
                ys, xs = np.nonzero(mask)
                if len(xs) == 0:
                    continue
                dt = cv2.distanceTransform(mask.astype(np.uint8), cv2.DIST_L2, 5)
                j = np.argmax(dt)
                ys, xs = np.array([j // W]), np.array([j % W])
                j = 0
                pt = (xs[j] / ss, ys[j] / ss)
            else:
                pt = tuple(proj(np.array(key, float))[0][:2] / ss)
            if side == 'auto':
                side = 'l' if pt[0] < size[0] / 2 else 'r'
            anchors.append((text, pt, side))
        place_labels(ctx, anchors, size)
    if out:
        surf.write_to_png(out)
    return surf


def place_labels(ctx, labels, size):
    W, H = size
    ctx.set_font_size(21)
    groups = {'l': [], 'r': []}
    for text, (x, y), side in labels:
        groups[side].append([text, x, y, y])
    for side, g in groups.items():
        g.sort(key=lambda t: t[2])
        gap = 36
        for i in range(1, len(g)):                       # push down to avoid overlap
            g[i][3] = max(g[i][3], g[i - 1][3] + gap)
        over = (g[-1][3] - (H - 30)) if g else 0
        if over > 0:
            for t in g:
                t[3] -= over
        for i in range(len(g) - 2, -1, -1):
            g[i][3] = min(g[i][3], g[i + 1][3] - gap)
        for text, x, y, ly in g:
            ext_w = ctx.text_extents(text)[2]
            tx = 26 if side == 'l' else W - 26 - ext_w
            lx = tx + ext_w + 10 if side == 'l' else tx - 10
            ctx.set_source_rgb(0.15, 0.16, 0.2)
            ctx.set_line_width(1.6)
            ctx.move_to(lx, ly - 7)
            ctx.line_to(x, y)
            ctx.stroke()
            ctx.arc(x, y, 4.0, 0, 2 * math.pi)
            ctx.fill()
            # halo
            ctx.move_to(tx, ly)
            ctx.text_path(text)
            ctx.set_source_rgb(1, 1, 1)
            ctx.set_line_width(5)
            ctx.stroke_preserve()
            ctx.set_source_rgb(0.12, 0.13, 0.16)
            ctx.fill()


def center(m):
    return m.bounds.mean(0)
