import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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

if 'hero' in which:
    items = [full(k) for k in ALL]
    labels = [('Sub-console rail', 'rail', 'auto'), ('Slot insert', 'insert', 'auto'), ('Aft closeout', 'closeout', 'auto'),
              ('Arms', 'arm_in', 'auto'), ('Finger lifts', 'lift_out', 'auto'), ('Detent wear strip', 'strip', 'auto'),
              ('Quadrant base', 'quadrant', 'auto'), ('WinWing Gemini (bought)', 'gem_housing', 'auto'),
              ('Floor cradle', 'cradle', 'auto'), ('OpenHornet console floor', 'floor', 'auto')]
    render(items, az=-35, el=22, size=(1600, 1150), margin=70, labels=labels, out=OUT + '/assembly.png')

if 'exploded' in which:
    off = {'floor': (0, 0, 0), 'cradle': (0, 0, 0)}
    for g in GEMINI: off[g] = (0, 0, 70)
    off['quadrant'] = (0, 0, 160)
    off['strip'] = (0, 0, 230)
    for a in ('arm_in', 'lift_in'): off[a] = (-110, 0, 70)
    for a in ('arm_out', 'lift_out'): off[a] = (110, 0, 70)
    for a in ('rail', 'insert', 'closeout'): off[a] = (0, 0, 360)
    off['insert'] = (-60, 0, 450); off['closeout'] = (0, 0, 520)
    items = [(k, moved(P[k], off[k]), color_of(k)) for k in ALL]
    labels = [('Sub-console rail', 'rail', 'auto'), ('Slot insert', 'insert', 'auto'), ('Aft closeout', 'closeout', 'auto'),
              ('Inboard arm + finger lift', 'arm_in', 'l'), ('Outboard arm + finger lift', 'arm_out', 'r'),
              ('Detent wear strip', 'strip', 'auto'), ('Quadrant base', 'quadrant', 'auto'),
              ('WinWing Gemini', 'gem_housing', 'auto'), ('Floor cradle', 'cradle', 'auto'), ('Console floor', 'floor', 'auto')]
    render(items, az=-35, el=20, size=(1600, 1300), margin=60, labels=labels, out=OUT + '/exploded.png')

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
        render(items, az=-35, el=22, size=(1200, 900), margin=50, labels=labels, out=OUT + '/' + fn, title=title, fit_items=fit)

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
             'lift_in': (-15, 12), 'lift_out': (165, 12), 'insert': (-30, 35), 'closeout': (-30, 40), 'rail': (-35, 35)}
    for k, (az, el) in VIEWS.items():
        render([(k, P[k], C['part'])], az=az, el=el, size=(900, 650), margin=50, out=f'{OUT}/parts/{k}.png', title=NAMES[k])
    # contact sheet
    tiles = []
    for k in VIEWS:
        im = cv2.imread(f'{OUT}/parts/{k}.png')
        tiles.append(cv2.resize(im, (450, 325), interpolation=cv2.INTER_AREA))
    rows = [np.hstack(tiles[i:i + 5]) for i in (0, 5)]
    sheet = np.vstack(rows)
    cv2.imwrite(f'{OUT}/parts_overview.png', sheet)
