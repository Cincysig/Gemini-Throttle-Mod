import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairocffi as cairo
from render import *
OUT = os.path.join(REPO, 'docs', 'images')
os.makedirs(OUT + '/parts', exist_ok=True)
P = load()
NAMES = {
    'cradle': 'Floor cradle', 'quadrant': 'Quadrant base', 'strip': 'Detent wear strip',
    'arm_in': 'Inboard arm', 'arm_out': 'Outboard arm', 'lift_in': 'Inboard finger lift',
    'lift_out': 'Outboard finger lift', 'insert': 'Slot insert', 'closeout': 'Aft closeout',
    'rail': 'Sub-console rail (replaces OH4A1A1-20)',
}
ALL = ['floor', 'cradle'] + GEMINI + ['quadrant', 'strip', 'arm_in', 'arm_out', 'lift_in', 'lift_out', 'rail', 'insert', 'closeout']
which = sys.argv[1:] or ['hero', 'exploded', 'steps', 'travel', 'parts']

def full(k):
    return (k, P[k], color_of(k))


def with_inlay(items):
    """Add the white legend inlay wherever the slot insert is drawn, moved the same way."""
    out = list(items)
    for name, m, rgb in items:
        if name == 'insert':
            out.append(('inlay', moved(P['inlay'], m.vertices[0] - P['insert'].vertices[0]), C['inlay']))
    return out


def legend_closeup(scale_px_per_mm=14):
    """The four slot-insert words as seen from the seat (forward up, inboard right), stacked MAX..OFF,
    in the printed colours: black PETG body, white PETG letters."""
    ins = P['insert']          # letters drawn brighter than 1.0 so top-lit white stays white
    W, H = 3600, 420
    X0, X1, Y0, Y1 = 21.0, 40.0, 100.0, 350.0
    frame = box((X0, Y0, 300), (X1, Y1, 300.1))
    surf = render([('insert', ins, (0.18, 0.18, 0.20)), ('inlay', P['inlay'], (1.3, 1.3, 1.27))], az=0, el=89.9, size=(W, H), margin=0, ss=2,
                  edge_deg=10, depth_jump=0.05, fit_items=[('f', frame, (1, 1, 1))], out='/tmp/_legend_top.png')
    im = cv2.imread('/tmp/_legend_top.png')
    sc = min(W / (Y1 - Y0), H / (X1 - X0))
    rot = cv2.rotate(im, cv2.ROTATE_90_COUNTERCLOCKWISE)          # forward up, inboard right
    def to_rot(x, y): return H / 2 - (x - (X1 + X0) / 2) * sc, (W - 1) - (W / 2 + ((Y1 + Y0) / 2 - y) * sc)
    rows = []
    for y in (142.2, 182.9, 252.9, 287.8):                         # MAX, MIL, IDLE, OFF
        xr0, yp = to_rot(38.5, y); xr1, _ = to_rot(22.5, y)
        rows.append(rot[int(yp - 2.6 * sc):int(yp + 2.6 * sc), int(xr0):int(xr1)])
    pad = np.full((10, rows[0].shape[1], 3), 255, np.uint8)
    out = np.vstack(sum([[r, pad] for r in rows], [])[:-1])
    f = scale_px_per_mm / sc
    return cv2.resize(out, None, fx=f, fy=f, interpolation=cv2.INTER_AREA)


def paste_inset(path, inset, corner='br', caption='Slot insert legend, seen from the seat', margin=24):
    probe = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 10, 10))
    probe.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    probe.set_font_size(15)
    tw = int(probe.text_extents(caption)[4]) + 4
    img = cv2.imread(path)
    h, w = inset.shape[:2]
    bw = max(w, tw) + 20                                  # box width
    H, W = img.shape[:2]
    bx = W - bw - margin if corner[1] == 'r' else margin   # box left
    by = H - h - 48 - margin if corner[0] == 'b' else margin + 40
    cv2.rectangle(img, (bx, by), (bx + bw, by + h + 48), (255, 255, 255), -1)
    cv2.rectangle(img, (bx, by), (bx + bw, by + h + 48), (90, 90, 90), 1, cv2.LINE_AA)
    x = bx + (bw - w) // 2
    img[by + 38:by + 38 + h, x:x + w] = inset
    cv2.imwrite(path, img)
    surf = cairo.ImageSurface.create_from_png(path); ctx = cairo.Context(surf)
    ctx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(15); ctx.set_source_rgb(0.15, 0.16, 0.2)
    ctx.move_to(bx + (bw - tw) // 2 + 2, by + 24); ctx.show_text(caption)
    surf.write_to_png(path)

if 'hero' in which:
    items = [full(k) for k in ALL]
    labels = [('Sub-console rail', 'rail', 'auto'), ('Slot insert', 'insert', 'auto'), ('Aft closeout', 'closeout', 'auto'),
              ('Arms', 'arm_in', 'auto'), ('Finger lifts', 'lift_out', 'auto'), ('Detent wear strip', 'strip', 'auto'),
              ('Quadrant base', 'quadrant', 'auto'), ('WinWing Gemini (bought)', 'gem_housing', 'auto'),
              ('Floor cradle', 'cradle', 'auto'), ('OpenHornet console floor', 'floor', 'auto')]
    render(with_inlay(items), az=35, el=24, size=(1600, 1150), margin=70, labels=labels, out=OUT + '/assembly.png')
    paste_inset(OUT + '/assembly.png', legend_closeup(13), corner='br')

if 'exploded' in which:
    off = {'floor': (0, 0, 0), 'cradle': (0, 0, 0)}
    for g in GEMINI: off[g] = (0, 0, 70)
    off['quadrant'] = (0, 0, 160)
    off['strip'] = (0, 0, 300)
    for a in ('arm_in', 'lift_in'): off[a] = (-110, 0, 70)
    for a in ('arm_out', 'lift_out'): off[a] = (110, 0, 70)
    for a in ('rail', 'insert', 'closeout'): off[a] = (0, 0, 360)
    off['insert'] = (-60, 0, 450); off['closeout'] = (0, 0, 520)
    items = [(k, moved(P[k], off[k]), color_of(k)) for k in ALL]
    labels = [('Sub-console rail', 'rail', 'auto'), ('Slot insert', 'insert', 'auto'), ('Aft closeout', 'closeout', 'auto'),
              ('Inboard arm + finger lift', 'arm_in', 'r'), ('Outboard arm + finger lift', 'arm_out', 'l'),
              ('Detent wear strip', 'strip', 'auto'), ('Quadrant base', 'quadrant', 'auto'),
              ('WinWing Gemini', 'gem_housing', 'auto'), ('Floor cradle', 'cradle', 'auto'), ('Console floor', 'floor', 'auto')]
    render(with_inlay(items), az=35, el=20, size=(1600, 1300), margin=60, labels=labels, out=OUT + '/exploded.png')

if 'steps' in which:
    STEPS = [
        ('step1_cradle.png', [], ['cradle'], 'Step 1: Floor cradle to the console floor'),
        ('step2_gemini.png', ['cradle'], GEMINI + ['quadrant'], 'Step 2: Gemini and quadrant base onto the cradle'),
        ('step3_strip.png', ['cradle', 'quadrant'] + GEMINI, ['strip'], 'Step 3: Detent wear strip'),
        ('step4_arms.png', ['cradle', 'quadrant', 'strip'] + GEMINI, ['arm_in', 'arm_out', 'lift_in', 'lift_out'], 'Step 4: Arms and finger lifts'),
        ('step5_top.png', ['cradle', 'quadrant', 'strip', 'arm_in', 'arm_out', 'lift_in', 'lift_out'] + GEMINI, ['rail', 'insert', 'closeout'], 'Step 5: Rail, slot insert and aft closeout'),
    ]
    fit = [full(k) for k in ALL]
    for fn, old, new, title in STEPS:
        items = [('floor', P['floor'], C['floor'])]
        for k in old:
            items.append((k, P[k], C['gemini'] if k.startswith('gem_') else C['old']))
        for k in new:
            items.append((k, P[k], color_of(k)))
        SHORT = dict(NAMES, rail='Sub-console rail')
        SIDE = {'rail': 'r', 'insert': 'l', 'closeout': 'l', 'arm_in': 'l', 'lift_in': 'l', 'arm_out': 'r', 'lift_out': 'r'}
        labels = [(SHORT.get(k, 'WinWing Gemini'), k, SIDE.get(k, 'auto')) for k in new if not k.startswith('gem_') or k == 'gem_housing']
        if fn == 'step4_arms.png':
            labels = [('Arms (inboard and outboard)', 'arm_in', 'l'), ('Finger lifts', 'lift_out', 'r')]
        render(with_inlay(items), az=35, el=24, size=(1200, 900), margin=50, labels=labels, out=OUT + '/' + fn, title=title, fit_items=fit)
        if fn == 'step5_top.png':
            paste_inset(OUT + '/' + fn, legend_closeup(10), corner='br')

if 'travel' in which:
    items = [('floor', P['floor'], C['floor']), ('cradle', P['cradle'], C['old']), ('quadrant', P['quadrant'], C['old']),
             ('strip', P['strip'], C['strip'])] + [(g, P[g], C['gemini']) for g in GEMINI if g not in ('gem_block_in', 'gem_block_out')]
    pos = [('OFF  -29.5°', -29.5, (0.62, 0.74, 0.88), 0.0), ('IDLE  -16.8°', -16.8, (0.38, 0.66, 0.44), 4.0), ('MAX AB  +19.7°', 19.73, (0.95, 0.62, 0.30), 2.0)]
    labels = []
    for name, ang, col, dx in pos:
        for k in ('arm_out', 'lift_out', 'gem_block_out'):
            m = moved(rotate_x(P[k], ang), (dx + (0.6 if k == 'lift_out' else 0), 0, 0))
            items.append((name + k, m, col if not k.startswith('gem') else C['gemini']))
        labels.append((name, name + 'arm_out', 'auto'))
    render(items, az=180, el=0, size=(1500, 1000), margin=60, labels=labels, out=OUT + '/travel.png',
           title='Arm travel, seen from the outboard side (forward is to the left)')

if 'parts' in which:
    VIEWS = {'cradle': (-35, 25), 'quadrant': (-40, 22), 'strip': (150, 20), 'arm_in': (-15, 12), 'arm_out': (165, 12),
             'lift_in': (-15, 12), 'lift_out': (165, 12), 'insert': (35, 35), 'closeout': (-30, 40), 'rail': (-35, 35)}
    for k, (az, el) in VIEWS.items():
        render(with_inlay([(k, P[k], C['part'])]), az=az, el=el, size=(900, 650), margin=50, out=f'{OUT}/parts/{k}.png', title=NAMES[k])
        if k == 'insert':
            paste_inset(f'{OUT}/parts/{k}.png', legend_closeup(12), corner='br', caption='Legend, seen from the seat')
    # contact sheet
    tiles = []
    for k in VIEWS:
        im = cv2.imread(f'{OUT}/parts/{k}.png')
        tiles.append(cv2.resize(im, (450, 325), interpolation=cv2.INTER_AREA))
    rows = [np.hstack(tiles[i:i + 5]) for i in (0, 5)]
    sheet = np.vstack(rows)
    cv2.imwrite(f'{OUT}/parts_overview.png', sheet)
