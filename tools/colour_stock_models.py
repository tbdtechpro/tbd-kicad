#!/usr/bin/env python3
"""Coloured-housing variants of KiCad's stock JST, IDC and pin-header models.

KiCad's JST XH and PH models have the natural ivory housing and its IDC box headers and pin headers a black one; plenty
of boards use other colours. For each variant this copies the stock STEP with the housing colour (KiCad's 'white body', 0.894 0.890
0.812, 'black body', 0.145 0.141 0.141, or the pin headers' 0.148 0.145 0.145) replaced and the pins left alone, then has KiCad write the matching VRML: `kicad-cli pcb export vrml --models-dir` writes every model to its own
file in the model's frame, in 0.1 inch units, which is the stock .wrl convention. Each variant is therefore a drop-in
for the stock model: keep the stock footprint and set its 3D model to ${TBD_KICAD_DIR}/lib/3d/<stock name>_<Colour>.wrl
(KiCad's STEP export picks up the .step beside it).

The models are KiCad library models (CC-BY-SA 4.0), recoloured; nothing else in them is changed.

    python3 tools/colour_stock_models.py

Needs KiCad 9 (the pcbnew Python module and kicad-cli). Stock files are read from $KICAD9_3DMODEL_DIR and
$KICAD9_FOOTPRINT_DIR, by default /usr/share/kicad/3dmodels and /usr/share/kicad/footprints.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

import pcbnew

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'lib', '3d')
MODELS = os.environ.get('KICAD9_3DMODEL_DIR', '/usr/share/kicad/3dmodels')
FOOTPRINTS = os.environ.get('KICAD9_FOOTPRINT_DIR', '/usr/share/kicad/footprints')

WHITE_BODY = (0.894, 0.890, 0.812)  # KiCad's 'white body' (JST housings)
BLACK_BODY = (0.145, 0.141, 0.141)  # 'black body' (IDC box headers)
HEADER_BLACK = (0.148, 0.145, 0.145)  # pin-header housings
COLOURS = {
    'Red':    (0.55, 0.09, 0.08),
    'Orange': (0.93, 0.42, 0.07),
    'Green':  (0.08, 0.33, 0.16),
    'Blue':   (0.10, 0.20, 0.62),
    'Black':  (0.05, 0.05, 0.05),
    'Yellow': (0.93, 0.78, 0.12),
    'Grey':   (0.58, 0.58, 0.56),
}

XH = ('Connector_JST', 'JST_XH_B{n}B-XH-A_1x{n:02d}_P2.50mm_Vertical', WHITE_BODY)
PH = ('Connector_JST', 'JST_PH_B{n}B-PH-K_1x{n:02d}_P2.00mm_Vertical', WHITE_BODY)
IDC = ('Connector_IDC', 'IDC-Header_2x{n:02d}_P2.54mm_Vertical', BLACK_BODY)                # n = pins per row
PH2 = ('Connector_PinHeader_2.00mm', 'PinHeader_2x{n:02d}_P2.00mm_Vertical', HEADER_BLACK)   # n = pins per row

# (family, pin count, colours): the housings on the Sega Super Prologue 21 harmony, DSP, 01-SE, 02-SE and main boards. Add rows
# as needed.
VARIANTS = [
    (XH, 3, ['Red', 'Orange', 'Green', 'Blue', 'Black', 'Yellow']),
    (XH, 4, ['Black', 'Yellow']),
    (XH, 6, ['Red']),
    (XH, 7, ['Red']),
    (PH, 4, ['Red']),
    (PH, 6, ['Red']),
    (PH, 8, ['Orange']),
    (PH, 9, ['Orange']),
    (IDC, 17, ['Grey']),
    (PH2, 19, ['Red']),
]

RGB = re.compile(r"COLOUR_RGB\('([^']*)',\s*([-0-9.eE+]+),\s*([-0-9.eE+]+),\s*([-0-9.eE+]+)\)")


def recolour_step(src, dst, rgb, housing):
    text = open(src).read()
    hits = 0

    def swap(m):
        nonlocal hits
        if all(abs(float(v) - h) < 0.002 for v, h in zip(m.groups()[1:], housing)):
            hits += 1
            return "COLOUR_RGB('%s',%.3f,%.3f,%.3f)" % ((m.group(1),) + rgb)
        return m.group(0)

    text = RGB.sub(swap, text)
    if not hits:
        sys.exit('%s: no housing colour %s found' % (src, housing))
    with open(dst, 'w') as f:
        f.write(text)


def main():
    jobs = []
    for (lib, pattern, housing), n, colours in VARIANTS:
        stock = pattern.format(n=n)
        for colour in colours:
            name = '%s_%s' % (stock, colour)
            recolour_step(os.path.join(MODELS, lib + '.3dshapes', stock + '.step'),
                          os.path.join(OUT, name + '.step'), COLOURS[colour], housing)
            jobs.append((lib, stock, name))

    # One footprint per variant on a scratch board; the VRML export then writes each model to <models-dir>/<name>.wrl.
    board = pcbnew.BOARD()
    for i, (lib, stock, name) in enumerate(jobs):
        fp = pcbnew.FootprintLoad(os.path.join(FOOTPRINTS, lib + '.pretty'), stock)
        fp.Models()[0].m_Filename = os.path.join(OUT, name + '.step')
        fp.SetReference('J%d' % (i + 1))
        fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(10), pcbnew.FromMM(10 + 15 * i)))
        board.Add(fp)
    h = 20 + 15 * len(jobs)
    for x0, y0, x1, y1 in [(0, 0, 40, 0), (40, 0, 40, h), (40, h, 0, h), (0, h, 0, 0)]:
        s = pcbnew.PCB_SHAPE(board)
        s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetLayer(pcbnew.Edge_Cuts)
        s.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(x0), pcbnew.FromMM(y0)))
        s.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
        board.Add(s)

    tmp = tempfile.mkdtemp(prefix='colour_models_')
    try:
        pcb = os.path.join(tmp, 'variants.kicad_pcb')
        board.Save(pcb)
        subprocess.run(['kicad-cli', 'pcb', 'export', 'vrml', '--units', 'tenths', '--models-dir', 'models',
                        '-f', '-o', 'variants.wrl', pcb], cwd=tmp, check=True, stdout=subprocess.DEVNULL)
        for _, _, name in jobs:
            shutil.copyfile(os.path.join(tmp, 'models', name + '.wrl'), os.path.join(OUT, name + '.wrl'))
            print('lib/3d/%s.{step,wrl}' % name)
    finally:
        shutil.rmtree(tmp)


if __name__ == '__main__':
    main()
