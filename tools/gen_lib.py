#!/usr/bin/env python3
"""Build lib/tbd.kicad_sym and lib/tbd.pretty/.

Every dimension here is cited in docs/components.md. Re-run after editing:
    python3 tools/gen_lib.py
"""
import os, sys, uuid, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sexp import parse, find, find1, dump, Str

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, 'lib')
VENDOR = os.path.join(LIB, 'vendor')
LIBNAME = 'tbd'
PRETTY = os.path.join(LIB, LIBNAME + '.pretty')
MODEL = '${TBD_KICAD_DIR}/lib/3d/'          # set TBD_KICAD_DIR to the checkout in Preferences > Configure Paths


def f(x):
    s = ('%.4f' % x).rstrip('0').rstrip('.')
    return '0' if s in ('-0', '', '-') else s


def U():
    return str(uuid.uuid4())

# ----------------------------------------------------------------- symbols

def pin(num, name, etype, x, y, rot, length=2.54):
    return (f'(pin {etype} line (at {f(x)} {f(y)} {rot}) (length {f(length)})'
            f' (name "{name}" (effects (font (size 1.27 1.27))))'
            f' (number "{num}" (effects (font (size 1.27 1.27)))))')


def prop(name, value, x, y, hide=False, justify=None):
    eff = '(effects (font (size 1.27 1.27))'
    if justify:
        eff += f' (justify {justify})'
    if hide:
        eff += ' (hide yes)'
    eff += ')'
    return f'(property "{name}" "{value}" (at {f(x)} {f(y)} 0) {eff})'


def box_symbol(name, ref, left, right, footprint, datasheet, desc, keywords, fp_filters=''):
    """Rectangular symbol. left/right are lists of (number, name, electrical_type) or None for a gap."""
    nl, nr = len(left), len(right)
    rows = max(nl, nr)
    half = 2.54 * math.ceil((rows + 1) / 2)          # pins land on the 2.54 grid
    maxL = max([len(p[1]) for p in left if p] + [0])
    maxR = max([len(p[1]) for p in right if p] + [0])
    W = 5.08 * math.ceil(((maxL + maxR) * 1.27 + 7.62) / 5.08)
    W = max(W, 15.24)
    pins = []
    for i, p in enumerate(left):
        if p:
            pins.append(pin(p[0], p[1], p[2], -(W / 2 + 2.54), half - 2.54 * (i + 1), 0))
    for i, p in enumerate(right):
        if p:
            pins.append(pin(p[0], p[1], p[2], (W / 2 + 2.54), half - 2.54 * (i + 1), 180))
    body = (f'(rectangle (start {f(-W/2)} {f(half)}) (end {f(W/2)} {f(-half)})'
            ' (stroke (width 0.254) (type default)) (fill (type background)))')
    props = [
        prop('Reference', ref, -W / 2, half + 1.27, justify='left'),
        prop('Value', name, -W / 2, -half - 1.27, justify='left'),
        prop('Footprint', footprint, 0, -half - 3.81, hide=True),
        prop('Datasheet', datasheet, 0, -half - 6.35, hide=True),
        prop('Description', desc, 0, -half - 8.89, hide=True),
        prop('ki_keywords', keywords, 0, 0, hide=True),
    ]
    if fp_filters:
        props.append(prop('ki_fp_filters', fp_filters, 0, 0, hide=True))
    return ('(symbol "%s" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)\n\t%s\n'
            '\t(symbol "%s_0_1" %s)\n\t(symbol "%s_1_1"\n\t\t%s\n\t)\n\t(embedded_fonts no)\n)'
            % (name, '\n\t'.join(props), name, body, name, '\n\t\t'.join(pins)))


def set_prop(sym, key, value, hide=None):
    for p in find(sym, 'property'):
        if p[1] == key:
            p[2] = Str(value)
            return
    node = ['property', Str(key), Str(value), ['at', '0', '0', '0'],
            ['effects', ['font', ['size', '1.27', '1.27']], ['hide', 'yes']]]
    # insert after the last existing property
    idx = max(i for i, n in enumerate(sym) if isinstance(n, list) and n[0] == 'property')
    sym.insert(idx + 1, node)


KICAD10_ONLY = {'in_pos_files', 'duplicate_pin_numbers_are_jumpers', 'show_name', 'do_not_autoplace'}


def strip_v10(node):
    """Drop tokens that only KiCad 10 (format 20251024) understands."""
    if isinstance(node, list):
        node[:] = [n for n in node if not (isinstance(n, list) and n and n[0] in KICAD10_ONLY)]
        for n in node:
            strip_v10(n)
    return node


def vendored_symbol(path, oldname, newname, footprint, datasheet, desc, keywords, power_out_pins=()):
    root = strip_v10(parse(open(path).read())[0])
    sym = [s for s in find(root, 'symbol') if s[1] == oldname][0]
    sym[1] = Str(newname)
    for sub in find(sym, 'symbol'):
        sub[1] = Str(newname + sub[1][len(oldname):])
    set_prop(sym, 'Value', newname)
    set_prop(sym, 'Footprint', footprint)
    set_prop(sym, 'Datasheet', datasheet)
    set_prop(sym, 'Description', desc)
    set_prop(sym, 'ki_keywords', keywords)
    for sub in find(sym, 'symbol'):
        for p in find(sub, 'pin'):
            if find1(p, 'number')[1] in power_out_pins:
                p[1] = 'power_out'
    return dump(sym, 0)


def derived_symbol(parent_text, name, datasheet, desc, keywords):
    """A KiCad derived symbol ("extends"): the parent's body, pins and footprint under another part number."""
    parent = parse(parent_text)[0]
    sym = ['symbol', Str(name), ['extends', Str(parent[1])]] + find(parent, 'property') + [['embedded_fonts', 'no']]
    set_prop(sym, 'Value', name)
    set_prop(sym, 'Datasheet', datasheet)
    set_prop(sym, 'Description', desc)
    set_prop(sym, 'ki_keywords', keywords)
    return dump(sym, 0)

# ------------------------------------------------------------- footprints

def fp_prop(name, value, x, y, layer, hide=False):
    return (f'(property "{name}" "{value}" (at {f(x)} {f(y)} 0) (layer "{layer}")'
            + (' (hide yes)' if hide else '') + f' (uuid "{U()}")'
            ' (effects (font (size 1 1) (thickness 0.15))))')


def fp_line(x1, y1, x2, y2, layer, w=0.12):
    return (f'(fp_line (start {f(x1)} {f(y1)}) (end {f(x2)} {f(y2)})'
            f' (stroke (width {f(w)}) (type solid)) (layer "{layer}") (uuid "{U()}"))')


def fp_rect(x1, y1, x2, y2, layer, w=0.12):
    return (f'(fp_rect (start {f(x1)} {f(y1)}) (end {f(x2)} {f(y2)})'
            f' (stroke (width {f(w)}) (type solid)) (fill no) (layer "{layer}") (uuid "{U()}"))')


def fp_circle(cx, cy, r, layer, w=0.12):
    return (f'(fp_circle (center {f(cx)} {f(cy)}) (end {f(cx + r)} {f(cy)})'
            f' (stroke (width {f(w)}) (type solid)) (fill no) (layer "{layer}") (uuid "{U()}"))')


def fp_text(text, x, y, layer, size=1.0, thick=0.15, rot=0):
    return (f'(fp_text user "{text}" (at {f(x)} {f(y)} {rot}) (layer "{layer}") (uuid "{U()}")'
            f' (effects (font (size {f(size)} {f(size)}) (thickness {f(thick)}))))')


def pad_tht(num, x, y, size=1.7, drill=1.0, shape='circle', rot=0):
    return (f'(pad "{num}" thru_hole {shape} (at {f(x)} {f(y)} {rot}) (size {f(size)} {f(size)})'
            f' (drill {f(drill)}) (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')


def pad_npth(x, y, drill):
    return (f'(pad "" np_thru_hole circle (at {f(x)} {f(y)}) (size {f(drill)} {f(drill)})'
            f' (drill {f(drill)}) (layers "*.Cu" "*.Mask") (uuid "{U()}"))')


def pad_smd(num, x, y, sx, sy, layer='F.Cu'):
    mask = 'F.Mask' if layer == 'F.Cu' else 'B.Mask'
    paste = 'F.Paste' if layer == 'F.Cu' else 'B.Paste'
    return (f'(pad "{num}" smd rect (at {f(x)} {f(y)}) (size {f(sx)} {f(sy)})'
            f' (layers "{layer}" "{paste}" "{mask}") (uuid "{U()}"))')


def model(path, offset=(0, 0, 0), rotate=(0, 0, 0), scale=(1, 1, 1)):
    return (f'(model "{path}" (offset (xyz {f(offset[0])} {f(offset[1])} {f(offset[2])}))'
            f' (scale (xyz {f(scale[0])} {f(scale[1])} {f(scale[2])}))'
            f' (rotate (xyz {f(rotate[0])} {f(rotate[1])} {f(rotate[2])})))')


def footprint(name, descr, tags, attr, items, ref_y, val_y, jumpers=False):
    head = [
        f'(footprint "{name}" (version 20241229) (generator "pcbnew") (generator_version "9.0") (layer "F.Cu")',
        f'\t(descr "{descr}")', f'\t(tags "{tags}")',
        '\t' + fp_prop('Reference', 'REF**', 0, ref_y, 'F.SilkS'),
        '\t' + fp_prop('Value', name, 0, val_y, 'F.Fab'),
        '\t' + fp_prop('Datasheet', '', 0, 0, 'F.Fab', hide=True),
        '\t' + fp_prop('Description', '', 0, 0, 'F.Fab', hide=True),
        f'\t(attr {attr})',
    ]
    return '\n'.join(head + ['\t' + i for i in items] + ['\t(embedded_fonts no)', ')'])


def write_fp(name, text):
    os.makedirs(PRETTY, exist_ok=True)
    with open(os.path.join(PRETTY, name + '.kicad_mod'), 'w') as fh:
        fh.write(text + '\n')


def vendored_footprint(path, newname, descr, tags, model_path=None, model_offset=(0, 0, 0), model_rot=(0, 0, 0)):
    root = parse(open(path).read())[0]
    root[1] = Str(newname)
    for p in find(root, 'property'):
        if p[1] == 'Value':
            p[2] = Str(newname)
    for key, val in (('descr', descr), ('tags', tags)):
        n = find1(root, key)
        if n:
            n[1] = Str(val)
        else:
            root.insert(5, [key, Str(val)])
    if not find1(root, 'attr'):
        root.insert(6, ['attr', 'through_hole'])
    root[:] = [n for n in root if not (isinstance(n, list) and n[0] == 'model')]
    if model_path:
        root.append(parse(model(model_path, model_offset, model_rot))[0])
    write_fp(newname, dump(root))

# ================================================================ parts

symbols = []

# --- Teensy 4.1 (XenGi symbol + footprint, MIT) ---------------------------
symbols.append(vendored_symbol(
    os.path.join(VENDOR, 'teensy', 'teensy.kicad_sym'), 'Teensy4.1', 'Teensy_4.1',
    f'{LIBNAME}:Teensy41',
    'https://www.pjrc.com/store/teensy41.html',
    'PJRC Teensy 4.1, i.MX RT1062 Cortex-M7 600 MHz, 3.3 V logic (not 5 V tolerant). '
    'Through-hole pins 1-48 (two rows of 24, 0.6 in apart), SD/USB-host/Ethernet pads 49-67.',
    'teensy pjrc imxrt1062 cortex-m7', power_out_pins=('46', '47')))   # 3V3 regulator output and GND drive the power nets
vendored_footprint(os.path.join(VENDOR, 'teensy', 'Teensy41.kicad_mod'), 'Teensy41',
                   'Teensy 4.1, 2.4 x 0.7 in, 2x24 pins at 2.54 mm pitch, rows 15.24 mm apart; '
                   'pin 1 (GND) at the USB end. Footprint by XenGi/teensy.pretty (MIT).',
                   'teensy pjrc', MODEL + 'Teensy_4.1_Assembly.wrl')   # coloured VRML; KiCad swaps in the .step for STEP export

# --- DFRobot Beetle RP2350 (DFR1188) --------------------------------------
beetle_left = [('1', 'GND', 'power_in'), ('2', '3V3', 'power_out'), ('3', 'GPIO0', 'bidirectional'),
               ('4', 'GPIO1', 'bidirectional'), ('5', 'GPIO4', 'bidirectional'), ('6', 'GPIO5', 'bidirectional'),
               ('7', 'GPIO8', 'bidirectional'), ('8', 'GPIO9', 'bidirectional')]
beetle_right = [('16', 'BAT', 'passive'), ('15', 'GND', 'power_in'), ('14', 'VCC', 'passive'),
                ('13', 'GPIO27/ADC1', 'bidirectional'), ('12', 'GPIO26/ADC0', 'bidirectional'),
                ('11', 'GPIO19', 'bidirectional'), ('10', 'GPIO18', 'bidirectional'), ('9', 'GPIO16', 'bidirectional')]
symbols.append(box_symbol(
    'Beetle_RP2350_DFR1188', 'U', beetle_left, beetle_right,
    f'{LIBNAME}:Beetle_RP2350_DFR1188_THT',
    'https://wiki.dfrobot.com/SKU_DFR1188_Beetle_RP2350',
    'DFRobot Beetle RP2350 (DFR1188): RP2350A, USB-C, TP4057 LiPo charger (BAT), RT9080 3.3 V LDO, '
    '20.5 x 25 mm, 16 castellated pads. Pad order per DFRobot CAD; VCC is the USB 5 V rail.',
    'rp2350 dfrobot beetle', 'Beetle_RP2350*'))
# Pad geometry from DFRobot's DFR1188 CAD release (V1.0), redrawn here in a pad-centred frame: 2 x 8 pads at 2.54 mm,
# rows 17.78 mm apart (THT) or 19.28 mm apart (castellation pads), board 20.5 x 25 mm with the USB-C 1.65 mm proud of the top edge.
for kind, pad in (('THT', lambda n, x, y: pad_tht(n, x, y, 1.5, 0.9, 'rect' if n == 1 else 'circle')),
                  ('SMD', lambda n, x, y: pad_smd(n, x, y, 3.0, 1.6))):
    items = []
    px = 8.89 if kind == 'THT' else 9.64
    for i in range(8):
        items.append(pad(i + 1, -px, -8.89 + 2.54 * i))
        items.append(pad(16 - i, px, -8.89 + 2.54 * i))
    for layer in ('F.Fab', 'F.SilkS'):
        w = 0.1 if layer == 'F.Fab' else 0.12
        items.append(fp_rect(-10.25, -11.42, 10.25, 13.58, layer, w))
        items.append(fp_rect(-4.5, -13.07, 4.5, -11.42, layer, w))                     # USB-C
    items.append(fp_rect(-11.4, -13.3, 11.4, 13.85, 'F.CrtYd', 0.05))
    items.append(fp_text('1=GND 3V3 0 1 4 5 8 9 | 16=BAT GND VCC 27 26 19 18 9=16', 0, 10.5, 'F.Fab', 0.6, 0.1))
    items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab'))
    if kind == 'THT':
        items.append(model(MODEL + 'Beetle_RP2350_DFR1188.wrl'))             # built by tools/build_models.py
    write_fp('Beetle_RP2350_DFR1188_' + kind, footprint(
        'Beetle_RP2350_DFR1188_' + kind,
        'DFRobot Beetle RP2350 (DFR1188), ' + ('through-hole pads for header mounting' if kind == 'THT' else
        'SMD pads for soldering the castellations flat') + '; pad 1 = GND at top-left with USB-C at top. '
        'Pad pitch and row spacing from DFRobot DFR1188 CAD V1.0; outline from the dimension drawing.',
        'rp2350 dfrobot beetle', 'through_hole' if kind == 'THT' else 'smd', items, -15, 15.5))

# --- 2.8" ILI9341 SPI TFT module, lcdwiki MSP2806/MSP2807 ------------------
tft_left = [('1', 'VCC', 'power_in'), ('2', 'GND', 'power_in'), ('3', 'CS', 'input'), ('4', 'RESET', 'input'),
            ('5', 'DC', 'input'), ('6', 'SDI(MOSI)', 'input'), ('7', 'SCK', 'input'), ('8', 'LED', 'input'),
            ('9', 'SDO(MISO)', 'output')]
tft_right = [('10', 'T_CLK', 'input'), ('11', 'T_CS', 'input'), ('12', 'T_DIN', 'input'), ('13', 'T_DO', 'output'),
             ('14', 'T_IRQ', 'output'), None, ('15', 'SD_CS', 'input'), ('16', 'SD_MOSI', 'input'),
             ('17', 'SD_MISO', 'output'), ('18', 'SD_SCK', 'input')]
symbols.append(box_symbol(
    'TFT_2.8in_ILI9341_SPI_MSP2806', 'DS', tft_left, tft_right,
    f'{LIBNAME}:TFT_2.8in_ILI9341_SPI_MSP2806',
    'http://www.lcdwiki.com/2.8inch_SPI_Module_ILI9341_SKU:MSP2807',
    '2.8 inch 240x320 TFT, ILI9341, 4-wire SPI, 14-pin header J2 (1-14) and 4-pin micro SD header J4 (15-18). '
    'Touch pins 10-14 are present on the header; the no-touch variant (MSP2806) leaves the XPT2046 unpopulated. '
    'VCC 3.3-5 V (onboard LDO), logic 3.3 V.', 'tft lcd ili9341 spi 2.8', 'TFT_2.8in*'))

items = []
# outline, front view, header J2 along the bottom edge (lcdwiki MSP2806_Size.pdf)
for layer in ('F.Fab', 'F.SilkS'):
    items.append(fp_rect(-25, -43, 25, 43, layer, 0.1 if layer == 'F.Fab' else 0.12))
items.append(fp_rect(-25.25, -43.25, 25.25, 43.25, 'F.CrtYd', 0.05))
items.append(fp_rect(-25, -33.7, 25, 35.5, 'F.Fab', 0.1))          # LCD glass 50 x 69.2
items.append(fp_rect(-21.6, -30.3, 21.6, 27.3, 'F.Fab', 0.1))      # active area 43.2 x 57.6 (vertical position approx.)
items.append(fp_text('2.8in TFT 240x320 active area', 0, 0, 'F.Fab', 1.5, 0.2))
for i in range(14):
    items.append(pad_tht(i + 1, -16.51 + 2.54 * i, 41.0, shape='rect' if i == 0 else 'circle'))
for i in range(4):
    items.append(pad_tht(15 + i, -3.81 + 2.54 * i, -36.6, shape='rect' if i == 0 else 'circle'))
for x in (-22, 22):
    for y in (-40.0, 36.08):
        items.append(pad_npth(x, y, 3.2))
        items.append(fp_circle(x, y, 2.35, 'F.Fab', 0.1))
items.append(fp_text('J2: 1=VCC 2=GND 3=CS 4=RESET 5=DC 6=MOSI 7=SCK 8=LED 9=MISO 10-14=touch', 0, 38.5, 'F.Fab', 0.8, 0.12))
items.append(fp_text('J4: 15=SD_CS 16=SD_MOSI 17=SD_MISO 18=SD_SCK', 0, -38.8, 'F.Fab', 0.8, 0.12))
items.append(fp_text('${REFERENCE}', 0, -10, 'F.Fab'))
items.append(model(MODEL + 'TFT_2.8in_ILI9341_SPI_MSP2806.wrl'))        # built by tools/build_models.py
write_fp('TFT_2.8in_ILI9341_SPI_MSP2806', footprint(
    'TFT_2.8in_ILI9341_SPI_MSP2806',
    '2.8 inch ILI9341 SPI TFT module, 50 x 86 mm PCB, 14-pin header 2.00 mm from the bottom edge starting 8.49 mm from '
    'the left, 4-pin SD header 6.40 mm from the top centred, four 3.2 mm holes on a 44 x 76.08 mm pattern 3 mm from '
    'the top/side edges. Dimensions from lcdwiki MSP2806_Size.pdf V1.0 (2024-04-11).',
    'tft lcd ili9341 2.8', 'through_hole', items, -45, 45))

# --- 2.42" 128x64 SSD1309 OLED, I2C 5-pin (lcdwiki / QDtech MC242GX): all from the lcdwiki size drawing V1.0 (2023-08-11)
OLED24_W, OLED24_H = 72.0, 43.0
OLED24_PINS = ['GND', 'VCC', 'SCL', 'SDA', 'RES']        # pin 1 = GND at the bottom of the left-edge header (front view)
symbols.append(box_symbol(
    'OLED_2.42in_SSD1309_128x64_I2C', 'DS', [('1', 'GND', 'power_in'), ('2', 'VCC', 'power_in')],
    [('3', 'SCL', 'input'), ('4', 'SDA', 'bidirectional'), ('5', 'RES', 'input')],
    f'{LIBNAME}:OLED_2.42in_SSD1309_128x64_I2C', 'http://www.lcdwiki.com/2.42inch_IIC_OLED_Module_SKU:MC242GX',
    '2.42 inch 128x64 OLED module, SSD1309, I2C (address 0x78/0x7A by resistor), 3.3-5 V, 5-pin header GND VCC SCL SDA RES '
    '(RES pin not fitted by default). lcdwiki MC242GX, 72 x 43 mm; active area 55.01 x 27.49 mm.',
    'oled ssd1309 128x64 2.42 i2c iic display lcdwiki', 'OLED_2.42in*'))
items = []
hw, hh = OLED24_W / 2, OLED24_H / 2
for layer in ('F.Fab', 'F.SilkS'):
    items.append(fp_rect(-hw, -hh, hw, hh, layer, 0.1 if layer == 'F.Fab' else 0.12))
items.append(fp_rect(-hw - 0.25, -hh - 0.25, hw + 0.25, hh + 0.25, 'F.CrtYd', 0.05))
items.append(fp_rect(-31.05, -19.4, 31.05, 19.4, 'F.Fab', 0.1))                                  # iron frame 62.1 x 38.8
items.append(fp_rect(-30.25, -18.5, 30.25, 18.5, 'F.Fab', 0.1))                                  # OLED panel 60.5 x 37.0
items.append(fp_rect(-27.5, -16.43, 27.51, 11.06, 'F.Fab', 0.1))                                 # active area 55.01 x 27.49
items.append(fp_text('2.42in OLED 128x64 active area', 0, -2.7, 'F.Fab', 1.5, 0.2))
for i, name in enumerate(OLED24_PINS):
    items.append(pad_tht(i + 1, -33.5, 3.81 - 2.54 * i, shape='rect' if i == 0 else 'circle'))
    items.append(fp_text(name, -30.5, 3.81 - 2.54 * i, 'F.Fab', 0.6, 0.1))
for sx in (-1, 1):
    for sy in (-1, 1):
        items.append(pad_npth(sx * 34.0, sy * 19.5, 3.0))
        items.append(fp_circle(sx * 34.0, sy * 19.5, 2.2, 'F.Fab', 0.1))
items.append(fp_text('${REFERENCE}', 0, hh - 2.0, 'F.Fab'))
items.append(model(MODEL + 'OLED_2.42in_SSD1309_I2C.wrl'))                                     # built by tools/build_models.py
write_fp('OLED_2.42in_SSD1309_128x64_I2C', footprint(
    'OLED_2.42in_SSD1309_128x64_I2C',
    '2.42 inch SSD1309 128x64 OLED module with a 5-pin I2C header (lcdwiki MC242GX V1.0), front view: 72 x 43 mm PCB '
    'with 2.5 mm corners, 5-pin header 2.5 mm inside the left edge (GND at the bottom, RES at the top, 15.15 mm below '
    'the top edge), four 3 mm holes on 68 x 39 mm, iron frame 62.1 x 38.8 and panel 60.5 x 37 centred, active area '
    '55.01 x 27.49 from 5.07 mm below the top edge. All dimensions from the lcdwiki size drawing.',
    'oled ssd1309 2.42 i2c', 'through_hole', items, -hh - 2, hh + 2))

# --- 1.5" 128x128 SH1107 OLED, I2C 4-pin (HiLetgo, Golden Morning GME128128-01-IIC VER:2.0) --------------------
OLED_W, OLED_H = 34.0, 47.0                 # PCB by calipers (the glass overhangs to 34.2)
OLED_PIN_Y = -OLED_H / 2 + 1.42             # header body sits 0.15 mm below the top edge, so pins at 1.27 + 0.15 (calipers)
OLED_HOLE = (OLED_W / 2 - 2.7, OLED_H / 2 - 3.0)   # 3 mm holes: 1.2 mm from the side edge, 1.5 mm from the end edge (calipers)
OLED_PINS = ['VCC', 'GND', 'SCL', 'SDA']    # pin 1 = VCC at the right in the front view (back silk: VCC GND SCL SDA)
symbols.append(box_symbol(
    'OLED_1.5in_SH1107_128x128_I2C', 'DS', [('1', 'VCC', 'power_in'), ('2', 'GND', 'power_in')],
    [('3', 'SCL', 'input'), ('4', 'SDA', 'bidirectional')],
    f'{LIBNAME}:OLED_1.5in_SH1107_128x128_I2C',
    'https://goldenmorninglcd.com/oled-display-module/1.5-inch-128x128-sh1107-gme128128-01/',
    '1.5 inch 128x128 white OLED module, SH1107, I2C (4-pin header VCC GND SCL SDA, address 0x3C/0x3D), 3-5 V. '
    'Golden Morning GME128128-01-IIC VER:2.0 as sold by HiLetgo, 34 x 47 mm; active area 26.86 x 26.86 mm.',
    'oled sh1107 128x128 1.5 i2c iic display', 'OLED_1.5in*'))
items = []
hw, hh = OLED_W / 2, OLED_H / 2
for layer in ('F.Fab', 'F.SilkS'):
    items.append(fp_rect(-hw, -hh, hw, hh, layer, 0.1 if layer == 'F.Fab' else 0.12))
items.append(fp_rect(-hw - 0.35, -hh - 0.25, hw + 0.35, hh + 0.25, 'F.CrtYd', 0.05))
items.append(fp_rect(-17.1, -hh + 4.1, 17.1, -hh + 4.1 + 37.2, 'F.Fab', 0.1))            # glass 34.2 x 37.2 (calipers), overhangs the PCB 0.1 each side
items.append(fp_rect(-13.43, -hh + 20.5 - 13.43, 13.43, -hh + 20.5 + 13.43, 'F.Fab', 0.1))   # active area 26.86 square
items.append(fp_text('1.5in OLED 128x128 active area', 0, -hh + 20.5, 'F.Fab', 1.2, 0.15))
for i, name in enumerate(OLED_PINS):
    items.append(pad_tht(i + 1, 3.81 - 2.54 * i, OLED_PIN_Y, shape='rect' if i == 0 else 'circle'))
for sx in (-1, 1):
    for sy in (-1, 1):
        items.append(pad_npth(sx * OLED_HOLE[0], sy * OLED_HOLE[1], 3.0))
        items.append(fp_circle(sx * OLED_HOLE[0], sy * OLED_HOLE[1], 2.2, 'F.Fab', 0.1))
items.append(fp_text('1=VCC 2=GND 3=SCL 4=SDA (pin 1 at the right, front view)', 0, -hh + 2.9, 'F.Fab', 0.7, 0.1))
items.append(fp_text('${REFERENCE}', 0, hh - 3.0, 'F.Fab'))
items.append(model(MODEL + 'OLED_1.5in_SH1107_I2C.wrl'))                      # built by tools/build_models.py
write_fp('OLED_1.5in_SH1107_128x128_I2C', footprint(
    'OLED_1.5in_SH1107_128x128_I2C',
    '1.5 inch SH1107 128x128 OLED module with a 4-pin I2C header (GME128128-01-IIC VER:2.0 / HiLetgo), front view: '
    '34 x 47 mm PCB, header 1.42 mm from the top edge centred (VCC at the right), four 3 mm holes 2.7 mm from the side '
    'and 3.0 mm from the end edges, glass 34.2 x 37.2 (0.1 mm overhang each side) from 4.1 mm below the top edge. PCB, '
    'holes, header and glass by calipers; the glass offset from photos. The vendor drawing on the product page is the '
    '9-pin SPI variant.',
    'oled sh1107 1.5 i2c', 'through_hole', items, -hh - 2, hh + 2))

# --- 1.28" round GC9A01, 7-pin header -------------------------------------
gc_left = [('1', 'VCC', 'power_in'), ('3', 'SCL', 'input'), ('4', 'SDA', 'input'), ('5', 'DC', 'input'),
           ('6', 'CS', 'input'), ('7', 'RST', 'input'), ('2', 'GND', 'power_in')]
symbols.append(box_symbol(
    'GC9A01_Round_1.28in_7pin', 'DS', gc_left, [],
    f'{LIBNAME}:GC9A01_Round_1.28in_7pin', '',
    '1.28 inch round 240x240 IPS TFT, GC9A01, 4-wire SPI, 7-pin 2.54 mm header (VCC GND SCL SDA DC CS RST). '
    '3.3 V logic. CS may be tied low on the module (R8), RST can float.', 'gc9a01 round tft spi 1.28', 'GC9A01*'))
items = []
R = 18.75
yt = -math.sqrt(R * R - 13.5 * 13.5)
for layer in ('F.Fab', 'F.SilkS'):
    w = 0.1 if layer == 'F.Fab' else 0.12
    items.append(fp_circle(0, 0, R, layer, w))
    items.append(fp_line(-13.5, -26.25, 13.5, -26.25, layer, w))
    items.append(fp_line(-13.5, -26.25, -13.5, yt, layer, w))
    items.append(fp_line(13.5, -26.25, 13.5, yt, layer, w))
items.append(fp_rect(-19, -26.5, 19, 19, 'F.CrtYd', 0.05))
items.append(fp_circle(0, 0, 16.2, 'F.Fab', 0.1))                   # 32.4 mm active area
for i in range(7):
    items.append(pad_tht(i + 1, -7.62 + 2.54 * i, -23.75, shape='rect' if i == 0 else 'circle'))
for x in (-11.5, 11.5):
    items.append(pad_npth(x, -23.75, 2.2))
items.append(fp_text('1=VCC GND SCL SDA DC CS 7=RST', 0, -20.5, 'F.Fab', 0.8, 0.12))
items.append(fp_text('outline approx: verify with calipers', 0, 5, 'F.Fab', 0.8, 0.12))
items.append(fp_text('${REFERENCE}', 0, -5, 'F.Fab'))
items.append(model(MODEL + 'GC9A01_Round_1.28in_7pin.wrl'))       # built by tools/build_models.py in this frame
write_fp('GC9A01_Round_1.28in_7pin', footprint(
    'GC9A01_Round_1.28in_7pin',
    '1.28 inch round GC9A01 module with 7-pin 2.54 mm header on a rectangular tab. Header geometry exact; '
    'round outline (dia 37.5), tab (27 x 7.5) and M2 holes at +/-11.5 mm are estimates from photos and seller '
    'listings (38 x 45.5 mm overall). Verify before cutting a panel.',
    'gc9a01 round tft 1.28', 'through_hole', items, -28.5, 21))

# --- KY-040 rotary encoder module (right-angle 5-pin header) ---------------
ky_left = [('2', '+', 'power_in'), ('5', 'CLK', 'output'), ('4', 'DT', 'output'), ('3', 'SW', 'output'),
           ('1', 'GND', 'power_in')]
symbols.append(box_symbol(
    'KY-040_Rotary_Encoder_Module', 'SW', ky_left, [],
    f'{LIBNAME}:KY-040_Module_RA_Header', '',
    'KY-040 rotary encoder module: EC11-style encoder with push switch, 10 k pull-ups on CLK and DT to +, '
    'SW pulls to GND when pressed (no pull-up on most boards). 5-pin right-angle 2.54 mm header.',
    'ky-040 rotary encoder module', 'KY-040*'))
items = []
for i in range(5):
    items.append(pad_tht(i + 1, -5.08 + 2.54 * i, 0, shape='rect' if i == 0 else 'circle'))
items.append(fp_rect(-6.35, -1.27, 6.35, 1.27, 'F.SilkS'))
items.append(fp_rect(-9.5, -5.0, 9.5, -3.4, 'F.Fab', 0.1))          # module PCB edge-on (19 wide, 1.6 thick), same header as TK103
items.append(fp_rect(-9.75, -8.0, 9.75, 1.5, 'F.CrtYd', 0.05))
items.append(fp_text('KY-040 stands vertical, board toward -Y', 0, -3.5, 'F.Fab', 0.7, 0.1))
items.append(fp_text('1=GND 2=+ 3=SW 4=DT 5=CLK', 0, 2.8, 'F.Fab', 0.7, 0.1))
items.append(fp_text('${REFERENCE}', 0, -9.5, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'KY-040_Module.wrl'))                  # built by tools/build_models.py in this frame
write_fp('KY-040_Module_RA_Header', footprint(
    'KY-040_Module_RA_Header',
    'Carrier footprint for a KY-040 encoder module with its 5-pin right-angle header: 1x5 2.54 mm through-holes. '
    'The module PCB (approx. 26 x 19 mm) stands perpendicular to this board on the -Y side.',
    'ky-040 encoder module', 'through_hole', items, -11, 4.5))

# --- Waveshare-style RP2040-Zero -------------------------------------------
rpz_edge_left = ['5V', 'GND', '3V3', 'GP29/ADC3', 'GP28/ADC2', 'GP27/ADC1', 'GP26/ADC0', 'GP15', 'GP14']
rpz_bottom = ['GP13', 'GP12', 'GP11', 'GP10', 'GP9']
rpz_edge_right = ['GP8', 'GP7', 'GP6', 'GP5', 'GP4', 'GP3', 'GP2', 'GP1', 'GP0']   # bottom to top
rpz_back = ['GND', 'GP25', 'GP24', 'GP23', 'GP22', 'GP21', 'GP20', 'GP19', 'GP18', 'GP17']
def rpz_type(n):
    return {'5V': 'passive', 'GND': 'power_in', '3V3': 'power_out'}.get(n, 'bidirectional')
nums = {}
k = 1
for n in rpz_edge_left + rpz_bottom + rpz_edge_right + rpz_back:
    nums.setdefault(n, []).append(k); k += 1
sym_left = [(str(nums[n][0]), n, rpz_type(n)) for n in rpz_edge_left] + [None] + \
           [(str(nums[n][0]), n, rpz_type(n)) for n in rpz_bottom]
right_names = ['GP0', 'GP1', 'GP2', 'GP3', 'GP4', 'GP5', 'GP6', 'GP7', 'GP8'] + [None] + \
              ['GP17', 'GP18', 'GP19', 'GP20', 'GP21', 'GP22', 'GP23', 'GP24', 'GP25', 'GND']
sym_right = []
for n in right_names:
    if n is None:
        sym_right.append(None)
    elif n == 'GND':
        sym_right.append(('24', 'GND (back)', 'power_in'))
    else:
        sym_right.append((str(nums[n][0]), n + (' (back)' if n in rpz_back else ''), rpz_type(n)))
symbols.append(box_symbol(
    'RP2040-Zero', 'U', sym_left, sym_right,
    f'{LIBNAME}:RP2040-Zero', 'https://www.waveshare.com/wiki/RP2040-Zero',
    'RP2040-Zero form factor (Waveshare and clones such as QIQIAZI): RP2040, 4 MB flash, USB-C, WS2812 on GP16, '
    '18 x 23.5 mm. Pins 1-23 on the castellated edge (left column 1-9 top-down, bottom row 10-14 left-right, '
    'right column 15-23 bottom-up); pins 24-33 are the back-side solder pads (GND, GP25..GP17).',
    'rp2040 zero waveshare', 'RP2040-Zero*'))
items = []
for layer in ('F.Fab', 'F.SilkS'):
    items.append(fp_rect(-9, -11.75, 9, 11.75, layer, 0.1 if layer == 'F.Fab' else 0.12))
items.append(fp_rect(-9.25, -12.75, 9.25, 12.0, 'F.CrtYd', 0.05))
items.append(fp_rect(-4.5, -12.5, 4.5, -5.0, 'F.Fab', 0.1))         # USB-C
k = 1
for i, n in enumerate(rpz_edge_left):
    items.append(pad_tht(k, -7.62, -10.16 + 2.54 * i, 1.7, 1.0, 'rect' if k == 1 else 'oval')); k += 1
for i, n in enumerate(rpz_bottom):
    items.append(pad_tht(k, -5.08 + 2.54 * i, 10.16, 1.7, 1.0, 'oval')); k += 1
for i, n in enumerate(rpz_edge_right):
    items.append(pad_tht(k, 7.62, 10.16 - 2.54 * i, 1.7, 1.0, 'oval')); k += 1
for i, n in enumerate(rpz_back):
    items.append(pad_smd(k, -5.08, -9.0 + 2.0 * i, 1.6, 1.2, 'B.Cu')); k += 1
items.append(fp_text('1=5V', -7.62, -12.4, 'F.Fab', 0.6, 0.1))
items.append(fp_text('back pads 24-33 approx.', 0, 0, 'F.Fab', 0.7, 0.1))
items.append(fp_text('${REFERENCE}', 0, 3, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'RP2040-Zero.wrl'))                          # built by tools/build_models.py
write_fp('RP2040-Zero', footprint(
    'RP2040-Zero',
    'Waveshare RP2040-Zero outline 18 x 23.5 mm (R1 corners), 23 castellated edge pins at 2.54 mm pitch, side '
    'columns 15.24 mm apart starting 1.59 mm below the top edge, bottom row ending 3.92 mm from the right edge '
    '(Waveshare dimension drawing). Back-side pads 24-33 (GND, GP25..GP17) are placed from a photo: approximate.',
    'rp2040 zero waveshare', 'through_hole', items, -14, 14))

# --- ESP32-S3-DevKitC-1 (Espressif library, CC-BY-SA 4.0) ------------------
symbols.append(vendored_symbol(
    os.path.join(VENDOR, 'espressif', 'ESP32-S3-DevKitC.kicad_sym'), 'ESP32-S3-DevKitC', 'ESP32-S3-DevKitC-1',
    f'{LIBNAME}:ESP32-S3-DevKitC-1',
    'https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s3/esp32-s3-devkitc-1/user_guide.html',
    'ESP32-S3-DevKitC-1 and pin-compatible clones (e.g. "Gold Edition" N16R8: 16 MB flash, 8 MB octal PSRAM, '
    'CH340K + native USB-C, WS2812 on GPIO48). 2 x 22 pins, rows 22.86 mm apart. Symbol/footprint from '
    'espressif/kicad-libraries (CC-BY-SA 4.0).', 'esp32-s3 devkitc espressif'))
vendored_footprint(os.path.join(VENDOR, 'espressif', 'ESP32-S3-DevKitC.kicad_mod'), 'ESP32-S3-DevKitC-1',
                   'ESP32-S3-DevKitC-1: 2 x 22 through-holes at 2.54 mm, rows 22.86 mm apart; pad 1 (3V3) at origin, '
                   'pad 44 (GND) at the top of the other row. From espressif/kicad-libraries (CC-BY-SA 4.0).',
                   'esp32-s3 devkitc',
                   model_path=MODEL + 'ESP32-S3-DevKitC-1.wrl')

# --- Lonely Binary TK103 PCM5102A I2S DAC ----------------------------------
tk_left = [('2', '3V3', 'power_in'), ('3', 'BCK', 'input'), ('4', 'DIN', 'input'), ('5', 'LRCK', 'input'),
           ('1', 'GND', 'power_in')]
tk_right = [('6', 'XSMT', 'input')]
symbols.append(box_symbol(
    'TK103_PCM5102A_I2S_DAC', 'U', tk_left, tk_right,
    f'{LIBNAME}:TK103_Module_RA_Header', 'https://www.ti.com/lit/ds/symlink/pcm5102a.pdf',
    'Lonely Binary TK103: TI PCM5102A stereo DAC, I2S in (BCK, DIN, LRCK; PLL from BCK, no MCLK needed), '
    '3.5 mm line-level jack (2.1 V RMS), 3.3 V supply only, XSMT pulled high by 10 k on board (drive low to mute). '
    '22.4 x 30.4 mm, 6-pin right-angle header.', 'pcm5102a i2s dac audio', 'TK103*'))
items = []
for i in range(6):
    items.append(pad_tht(i + 1, -6.35 + 2.54 * i, 0, shape='rect' if i == 0 else 'circle'))
items.append(fp_rect(-7.62, -1.27, 7.62, 1.27, 'F.SilkS'))
items.append(fp_rect(-11.2, -5.0, 11.2, -3.4, 'F.Fab', 0.1))       # module PCB edge-on (22.4 wide), from the STEP
items.append(fp_rect(-11.5, -8.0, 11.5, 1.5, 'F.CrtYd', 0.05))
items.append(fp_text('TK103 stands vertical, board toward -Y', 0, -3.5, 'F.Fab', 0.7, 0.1))
items.append(fp_text('1=GND 2=3V3 3=BCK 4=DIN 5=LRCK 6=XSMT', 0, 2.8, 'F.Fab', 0.7, 0.1))
items.append(fp_text('${REFERENCE}', 0, -9.5, 'F.Fab', 0.8, 0.12))
# STEP: board centre (45.14, -16.52), header holes at y=-26.32, pins extend to y=-33.57 along -Y, board z 0..1.6.
# Stand it up (verified with kicad-cli pcb render): pins point into the carrier, board 3.4-5 mm on the -Y side.
items.append(model(MODEL + 'TK103_PCM5102A.step', offset=(-45.14, 5.0, 31.71), rotate=(-90, 0, 0)))
write_fp('TK103_Module_RA_Header', footprint(
    'TK103_Module_RA_Header',
    'Carrier footprint for the Lonely Binary TK103 PCM5102A DAC with its 6-pin right-angle header: 1x6 2.54 mm '
    'through-holes, pin 1 = GND. Module pins at 2.54 mm pitch centred on the 22.4 mm board, 5.39 mm above its bottom '
    'edge (from the vendor STEP). The module stands perpendicular to this board on the -Y side.',
    'pcm5102a tk103 dac', 'through_hole', items, -11, 4.5))

# --- MIDI shield (Arduino UNO form factor, marking K194725ASJH) -------------
# Pin numbers follow the stock KiCad Arduino_UNO_R3 symbol/footprint so the shield mates with Module:Arduino_UNO_R3.
midi_left = [('15', 'D0/RX<-MIDI_IN', 'output'), ('16', 'D1/TX->MIDI_OUT', 'input'),
             ('17', 'D2', 'passive'), ('18', 'D3', 'passive'), ('19', 'D4', 'passive'), ('20', 'D5', 'passive'),
             ('21', 'D6', 'passive'), ('22', 'D7', 'passive'), ('23', 'D8', 'passive'), ('24', 'D9', 'passive'),
             ('25', 'D10', 'passive'), ('26', 'D11', 'passive'), ('27', 'D12', 'passive'), ('28', 'D13', 'passive'),
             None, ('5', '+5V', 'power_in'), ('4', '3V3', 'passive'), ('8', 'VIN', 'passive'),
             ('6', 'GND', 'power_in'), ('7', 'GND', 'power_in'), ('29', 'GND', 'power_in')]
midi_right = [('3', '~{RESET}', 'passive'), ('30', 'AREF', 'passive'),
              ('9', 'A0', 'passive'), ('10', 'A1', 'passive'), ('11', 'A2', 'passive'), ('12', 'A3', 'passive'),
              ('13', 'SDA/A4', 'passive'), ('14', 'SCL/A5', 'passive')]
symbols.append(box_symbol(
    'MIDI_Shield_DIN5x3_6N138', 'A', midi_left, midi_right,
    'tbd:MIDI_Shield_K194725ASJH', '',
    'Arduino UNO shield with MIDI IN (6N138 optocoupler to D0/RX, ON/OFF switch disconnects it for uploads), '
    'MIDI OUT (D1/TX) and MIDI THRU, three 5-pin DIN jacks, reset button, prototyping rows. Board marking '
    'K194725ASJH, older 6+6 / 8+8 header pattern (no NC, IOREF, SDA, SCL pins); D2-D13 and A0-A5 are also broken out to '
    'the P4/P5/P6 proto rows. Pin numbers match the KiCad Arduino_UNO_R3 footprint. 31250 baud.',
    'midi shield arduino uno din 6n138', 'MIDI_Shield*'))

# --- ElectroCookie full-size solderable breadboard PCB ---------------------
items = []
BW, BH = 172.72, 52.07
items.append(fp_rect(-BW / 2, -BH / 2, BW / 2, BH / 2, 'F.Fab', 0.1))
items.append(fp_rect(-BW / 2 - 0.25, -BH / 2 - 0.25, BW / 2 + 0.25, BH / 2 + 0.25, 'F.CrtYd', 0.05))
rows_top = {'J': -13.97, 'I': -11.43, 'H': -8.89, 'G': -6.35, 'F': -3.81}
rows_bot = {'E': 3.81, 'D': 6.35, 'C': 8.89, 'B': 11.43, 'A': 13.97}
x0 = -78.74
RAILS = (('T-', -22.86), ('T+', -20.32), ('B+', 20.32), ('B-', 22.86))
TW = 1.3                                                      # back-side strip trace width (nearly pad width, as on the board)
for col in range(1, 64):
    x = x0 + 2.54 * (col - 1)
    for letter, y in list(rows_top.items()) + list(rows_bot.items()):
        strip = ('R' if letter in rows_top else 'L') + str(col)      # holes A-E of a row are one strip (L), F-J another (R)
        items.append(pad_tht(strip, x, y, 1.6, 1.0, 'rect' if letter in 'AJ' and col == 1 else 'circle'))
    for layer in ('B.Cu', 'B.Mask'):                                  # strip traces on the back, exposed/tinned as on the real board
        items.append(fp_line(x, -13.97, x, -3.81, layer, TW))
        items.append(fp_line(x, 3.81, x, 13.97, layer, TW))
    if col == 1 or col % 5 == 0:
        for y in (-16.51, 16.51):
            items.append(fp_text(str(col), x, y, 'F.SilkS', 0.8, 0.12))
for letter, y in list(rows_top.items()) + list(rows_bot.items()):
    for x in (x0 - 2.54, -x0 + 2.54):
        items.append(fp_text(letter, x, y, 'F.SilkS', 0.8, 0.12))
for x, lbl in ((x0 - 3.5, '-'), (-x0 + 3.5, '-')):
    items.append(fp_text(lbl, x, -22.86, 'F.SilkS', 1.0, 0.15))
    items.append(fp_text(lbl, x, 22.86, 'F.SilkS', 1.0, 0.15))
    items.append(fp_text('+', x, -20.32, 'F.SilkS', 1.0, 0.15))
    items.append(fp_text('+', x, 20.32, 'F.SilkS', 1.0, 0.15))
xr0, xr1 = x0 - 2.54, x0 + 2.54 * 63                          # rails run from column 0 to column 64
for col in range(0, 65):
    x = x0 + 2.54 * (col - 1)
    for num, y in RAILS:
        items.append(pad_tht(num, x, y, 1.6, 1.0, 'circle'))
for num, y in RAILS:
    for layer in ('B.Cu', 'B.Mask'):
        items.append(fp_line(xr0, y, xr1, y, layer, TW))
# End jumpers (two pads bridged with solder): the left end joins the outer (-) rails, the right end the inner (+) rails.
for sx, y_rail, num_t, num_b in ((-1, -22.86, 'T-', 'B-'), (1, -20.32, 'T+', 'B+')):
    xe, xj = sx * 84.5, sx * 83.82
    items.append(pad_tht(num_t, xj, -1.27, 1.8, 1.0, 'circle'))
    items.append(pad_tht(num_b, xj, 1.27, 1.8, 1.0, 'circle'))
    for sgn, num in ((-1, num_t), (1, num_b)):
        xr = xr0 if sx < 0 else xr1
        for layer in ('B.Cu', 'B.Mask'):
            items.append(fp_line(xr, sgn * abs(y_rail), xe, sgn * abs(y_rail), layer, TW))
            items.append(fp_line(xe, sgn * abs(y_rail), xe, sgn * 3.0, layer, TW))
            items.append(fp_line(xe, sgn * 3.0, xj, sgn * 1.27, layer, TW))
    items.append(fp_text('rail jumper', sx * 83.82, -3.6 if False else 4.2, 'F.SilkS', 0.6, 0.1))
for x in (-78.74, 0, 78.74):
    items.append(pad_npth(x, 0, 3.2))
    items.append(fp_circle(x, 0, 2.8, 'F.Fab', 0.1))
for x in (-81.28, 81.28):
    for y in (-17.78, 17.78):
        items.append(pad_npth(x, y, 2.2))
items.append(fp_text('ElectroCookie full-size breadboard PCB 172.7 x 52.1 (rows A-E / F-J, 1-63; rails T/B)', 0, 0 - 1.5, 'F.Fab', 1.2, 0.15))
items.append(fp_text('${REFERENCE}', 0, 1.5, 'F.Fab'))
write_fp('ElectroCookie_Breadboard_Full', footprint(
    'ElectroCookie_Breadboard_Full',
    'ElectroCookie full-size solderable breadboard PCB (172.7 x 52.1 mm). 2 x 5 x 63 strip holes at 2.54 mm, '
    'strip rows 7.62 mm across the centre gap, two power rails per side, M3 centre holes at 0 and +/-78.74, M2 '
    'corner holes at (+/-81.28, +/-17.78). Each 5-hole strip is one pad number: L<row> for holes A-E, R<row> for F-J; '
    'rail pads share the names T-/T+/B+/B-. Back-side copper reproduces the strip and rail traces; the two-pad solder '
    'jumpers at each end join the outer (-) rails (left end) and inner (+) rails (right end). '
    'Outline and holes from the ElectroCookie dimension drawing; rail length and jumper positions from photos.',
    'electrocookie breadboard protoboard', 'through_hole', items, -25.5, 25.5, jumpers=True))

# --- Adafruit PCM5102 / PCM5100 I2S DAC breakout (products 6250 / 6251) -----
# Geometry from Adafruit's EagleCAD board (github.com/adafruit/Adafruit-PCM510x-I2S-DAC-PCB, CC-BY-SA):
# board 30.48 x 20.32 mm, R2.54 corners; 8-pin header 2.54 mm above the bottom edge, 6-pin header 2.54 mm below the
# top edge; four plated 2.5 mm holes 2.54 mm in from each corner; PJ-332A 3.5 mm jack on the right edge.
# Pin numbers: 1-8 = bottom header left to right (VIN GND WSEL DIN BCK Lout G Rout), 9-14 = top header
# left to right (DE FIL MCK MU FM 3V).
dac_left = [('1', 'VIN', 'power_in'), ('14', '3V', 'power_out'), ('2', 'GND', 'power_in'), None,
            ('5', 'BCK', 'input'), ('3', 'WSEL', 'input'), ('4', 'DIN', 'input'), ('11', 'MCK', 'input')]
dac_right = [('6', 'Lout', 'output'), ('8', 'Rout', 'output'), ('7', 'AGND', 'passive'), None,
             ('9', 'DE', 'input'), ('10', 'FIL', 'input'), ('12', 'MU', 'input'), ('13', 'FM', 'input')]
symbols.append(box_symbol(
    'Adafruit_PCM510x_I2S_DAC', 'U', dac_left, dac_right,
    f'{LIBNAME}:Adafruit_PCM510x_I2S_DAC', 'https://learn.adafruit.com/adafruit-pcm510x-i2s-dac',
    'Adafruit PCM5102 (6250, 112 dB) / PCM5100 (6251, 100 dB) I2S stereo DAC breakout: VIN 3.3-5 V with onboard '
    '3.3 V regulator (3V out), 3.3 V logic, I2S BCK/WSEL/DIN (MCK optional, PLL from BCK), line-level Lout/Rout '
    'and 3.5 mm jack (1 k load min, not AC-coupled), control pins DE/FIL/MU/FM with onboard pull resistors. '
    '30.5 x 20.3 mm, two headers.', 'pcm5102 pcm5100 i2s dac audio adafruit', 'Adafruit_PCM510x*'))
items = []
for i, n in enumerate(range(1, 9)):
    items.append(pad_tht(n, -8.89 + 2.54 * i, 7.62, 1.7, 1.0, 'rect' if n == 1 else 'circle'))
for i, n in enumerate(range(9, 15)):
    items.append(pad_tht(n, -6.35 + 2.54 * i, -7.62, 1.7, 1.0, 'circle'))
for x in (-12.7, 12.7):
    for y in (-7.62, 7.62):
        items.append(pad_tht('', x, y, 4.4, 2.5, 'circle'))                      # plated mounting holes
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-15.24, -10.16, 15.24, 10.16, layer, w))
    items.append(fp_rect(4.0, -3.0, 15.24, 3.0, layer, w))                        # PJ-332A jack body
    items.append(fp_rect(15.24, -2.4, 16.8, 2.4, layer, w))                       # jack barrel past the board edge
items.append(fp_rect(-15.5, -10.4, 17.1, 10.4, 'F.CrtYd', 0.05))
items.append(fp_text('1=VIN GND WSEL DIN BCK Lout G Rout=8', 0, 5.3, 'F.Fab', 0.7, 0.1))
items.append(fp_text('9=DE FIL MCK MU FM 3V=14', -2.0, -5.3, 'F.Fab', 0.7, 0.1))
items.append(fp_text('${REFERENCE}', -4, 0, 'F.Fab'))
items.append(model(MODEL + 'Adafruit_PCM510x_I2S_DAC.wrl'))                      # built by tools/build_models.py
write_fp('Adafruit_PCM510x_I2S_DAC', footprint(
    'Adafruit_PCM510x_I2S_DAC',
    'Adafruit PCM5102/PCM5100 I2S DAC breakout (6250/6251): 30.48 x 20.32 mm, 1x8 header (pin 1 = VIN, square) '
    '2.54 mm from the bottom edge and 1x6 header 2.54 mm from the top edge, both 2.54 mm pitch, 1.0 mm drills; '
    'four plated 2.5 mm mounting holes at (+/-12.7, +/-7.62); 3.5 mm jack on the right edge, barrel 1.6 mm proud. '
    'From the Adafruit EagleCAD board file (CC-BY-SA).',
    'adafruit pcm5102 pcm5100 i2s dac', 'through_hole', items, -11.5, 11.5))

# --- Adafruit TXB0104 bi-directional level shifter breakout (product 1875) -----
# From Adafruit's EagleCAD board (CC-BY-SA): 12.7 x 17.78 mm, R2.54 corners, two 1x6 headers 10.16 mm apart,
# 2.54 mm from each side edge, pins 2.54 mm from the top and bottom edges. No mounting hole.
# Pin numbers: 1-6 left header top to bottom (LV A1 A2 A3 A4 OE), 7-12 right header top to bottom (HV B1 B2 B3 B4 GND).
txb_left = [('1', 'LV', 'power_in'), ('2', 'A1', 'bidirectional'), ('3', 'A2', 'bidirectional'),
            ('4', 'A3', 'bidirectional'), ('5', 'A4', 'bidirectional'), ('6', 'OE', 'input')]
txb_right = [('7', 'HV', 'power_in'), ('8', 'B1', 'bidirectional'), ('9', 'B2', 'bidirectional'),
             ('10', 'B3', 'bidirectional'), ('11', 'B4', 'bidirectional'), ('12', 'GND', 'power_in')]
symbols.append(box_symbol(
    'Adafruit_TXB0104_Level_Shifter', 'U', txb_left, txb_right,
    f'{LIBNAME}:Adafruit_TXB0104_Breakout', 'https://www.ti.com/lit/ds/symlink/txb0104.pdf',
    'Adafruit TXB0104 4-channel bi-directional auto-direction level shifter breakout (1875): LV side 1.2-3.6 V, '
    'HV side 1.7-5.5 V, OE pulled up on board (tie low to tri-state). Not for I2C or strong pull-ups (>= 50 k only). '
    '12.7 x 17.8 mm, two 1x6 headers.', 'txb0104 level shifter adafruit', 'Adafruit_TXB0104*'))
items = []
for i in range(6):
    items.append(pad_tht(i + 1, -5.08, -6.35 + 2.54 * i, 1.75, 1.0, 'rect' if i == 0 else 'circle'))
    items.append(pad_tht(i + 7, 5.08, -6.35 + 2.54 * i, 1.75, 1.0, 'circle'))
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-6.35, -8.89, 6.35, 8.89, layer, w))
items.append(fp_rect(-6.6, -9.15, 6.6, 9.15, 'F.CrtYd', 0.05))
items.append(fp_text('1=LV A1-A4 OE=6', 0, -7.6, 'F.Fab', 0.6, 0.1))
items.append(fp_text('7=HV B1-B4 GND=12', 0, 7.6, 'F.Fab', 0.6, 0.1))
items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'Adafruit_TXB0104_Breakout.wrl'))                      # built by tools/build_models.py
write_fp('Adafruit_TXB0104_Breakout', footprint(
    'Adafruit_TXB0104_Breakout',
    'Adafruit TXB0104 level shifter breakout (1875): 12.7 x 17.78 mm, two 1x6 2.54 mm headers 10.16 mm apart, '
    '1.0 mm drills, pin 1 = LV (square) at top-left, OE bottom-left; HV top-right, GND bottom-right. '
    'From the Adafruit EagleCAD board file (CC-BY-SA).',
    'adafruit txb0104 level shifter', 'through_hole', items, -10.5, 10.5))

# --- Adafruit 4-channel BSS138 I2C-safe level shifter (product 757) ----------
# From Adafruit's EagleCAD board (CC-BY-SA): 15.24 x 20.45 mm, R2.54 corners, two 1x6 headers 10.16 mm apart,
# 2.54 mm from each side edge; pin row centre 10.16 mm above the bottom edge (board 20.447 tall, so 10.29 below the top).
# Pin numbers: 1-6 left top to bottom (LV A1 A2 A3 A4 GND), 7-12 right top to bottom (HV B1 B2 B3 B4 GND).
bss_left = [('1', 'LV', 'power_in'), ('2', 'A1', 'bidirectional'), ('3', 'A2', 'bidirectional'),
            ('4', 'A3', 'bidirectional'), ('5', 'A4', 'bidirectional'), ('6', 'GND', 'power_in')]
bss_right = [('7', 'HV', 'power_in'), ('8', 'B1', 'bidirectional'), ('9', 'B2', 'bidirectional'),
             ('10', 'B3', 'bidirectional'), ('11', 'B4', 'bidirectional'), ('12', 'GND', 'power_in')]
symbols.append(box_symbol(
    'Adafruit_BSS138_4ch_Level_Shifter', 'U', bss_left, bss_right,
    f'{LIBNAME}:Adafruit_BSS138_Level_Shifter', 'https://www.adafruit.com/product/757',
    'Adafruit 4-channel bi-directional logic level converter (757): four BSS138 FETs with 10 k pull-ups to LV and HV '
    '(NXP AN10441 style), I2C-safe, LV down to 1.8 V, HV up to 10 V; slow (< 2 MHz SPI). Both GND pins are joined. '
    '15.2 x 20.4 mm, two 1x6 headers.', 'bss138 level shifter i2c adafruit', 'Adafruit_BSS138*'))
items = []
for i in range(6):
    items.append(pad_tht(i + 1, -5.08, -6.35 + 2.54 * i, 1.75, 1.0, 'rect' if i == 0 else 'circle'))
    items.append(pad_tht(i + 7, 5.08, -6.35 + 2.54 * i, 1.75, 1.0, 'circle'))
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-7.62, -10.287, 7.62, 10.16, layer, w))
items.append(fp_rect(-7.9, -10.55, 7.9, 10.4, 'F.CrtYd', 0.05))
items.append(fp_text('1=LV A1-A4 GND=6', 0, -8.5, 'F.Fab', 0.6, 0.1))
items.append(fp_text('7=HV B1-B4 GND=12', 0, 8.5, 'F.Fab', 0.6, 0.1))
items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'Adafruit_BSS138_Level_Shifter.wrl'))                  # built by tools/build_models.py
write_fp('Adafruit_BSS138_Level_Shifter', footprint(
    'Adafruit_BSS138_Level_Shifter',
    'Adafruit 4-channel BSS138 level shifter (757): 15.24 x 20.45 mm, two 1x6 2.54 mm headers 10.16 mm apart, '
    '1.0 mm drills, pin 1 = LV (square) top-left, GND bottom-left; HV top-right, GND bottom-right. '
    'From the Adafruit EagleCAD board file (CC-BY-SA).',
    'adafruit bss138 level shifter', 'through_hole', items, -11.8, 11.5))

# --- Adafruit PAM8302 2.5 W class-D mono amplifier breakout (product 2130) ----
# From Adafruit's EagleCAD board (CC-BY-SA): 24.13 x 15.24 mm, R2.54 corners. 1x5 header 3.048 mm in from the left edge,
# pins 2.54 mm apart with pin 1 (GND, square) 2.54 mm above the bottom edge; 3.5 mm 2-pole screw terminal flush with the
# right edge (pads at x = 20.447, y = 5.793 / 9.293 in Eagle, wires enter from the board edge); plated 2.2 mm holes at
# (21.59, 2.286) and (21.59, 12.954); Bourns 3 mm trimmer (volume) top-left, PAM8302A MSOP-8 centre.
# Pin numbers: 1-5 = header bottom to top (GND Vin SD A- A+), 6 = terminal "+", 7 = terminal "-" (bridge-tied speaker).
pam_left = [('5', 'A+', 'input'), ('4', 'A-', 'input'), None, ('3', 'SD', 'input'), None,
            ('2', 'VIN', 'power_in'), ('1', 'GND', 'power_in')]
pam_right = [None, None, ('6', 'OUT+', 'output'), None, ('7', 'OUT-', 'output')]
symbols.append(box_symbol(
    'Adafruit_PAM8302_Mono_Amplifier', 'U', pam_left, pam_right,
    f'{LIBNAME}:Adafruit_PAM8302_Mono_Amplifier', 'https://learn.adafruit.com/adafruit-pam8302-mono-2-5w-class-d-audio-amplifier',
    'Adafruit PAM8302A 2.5 W class-D mono amplifier breakout (2130): VIN 2.0-5.5 V, differential A+/A- in through 1 uF '
    '(tie A- to GND for single-ended), 24 dB gain max with onboard volume trimmer, SD shutdown pulled up on board (low = '
    'off), bridge-tied 250 kHz PWM output for a 4-8 ohm speaker only (never ground OUT-, not for line or headphone use). '
    '24.1 x 15.2 mm, 1x5 header, 3.5 mm screw terminal.', 'pam8302 class d amplifier speaker audio adafruit',
    'Adafruit_PAM8302*'))
items = []
for i in range(5):
    items.append(pad_tht(i + 1, -9.017, 5.08 - 2.54 * i, 1.75, 1.0, 'rect' if i == 0 else 'circle'))
items.append(pad_tht(6, 8.382, -1.673, 2.2, 1.0, 'circle'))                       # screw terminal "+"
items.append(pad_tht(7, 8.382, 1.827, 2.2, 1.0, 'circle'))                        # screw terminal "-"
for y in (-5.334, 5.334):
    items.append(pad_tht('', 9.525, y, 3.0, 2.2, 'circle'))                       # plated mounting holes
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-12.065, -7.62, 12.065, 7.62, layer, w))
    items.append(fp_rect(4.98, -3.47, 11.98, 3.53, layer, w))                     # 3.5 mm terminal block body
items.append(fp_rect(-5.995, -6.63, -2.895, -3.53, 'F.Fab', 0.1))                 # volume trimmer
items.append(fp_circle(-4.445, -5.08, 1.0, 'F.Fab', 0.1))
items.append(fp_rect(-2.77, 1.04, 0.23, 4.04, 'F.Fab', 0.1))                      # PAM8302A MSOP-8
items.append(fp_rect(-12.3, -7.9, 12.3, 7.9, 'F.CrtYd', 0.05))
items.append(fp_text('1=GND VIN SD A- A+=5', -7.0, 0, 'F.Fab', 0.6, 0.1, 90))
items.append(fp_text('6=+ 7=-', 5.9, -4.7, 'F.Fab', 0.6, 0.1))
items.append(fp_text('${REFERENCE}', 1.5, -4.0, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'Adafruit_PAM8302_Mono_Amplifier.wrl'))                 # built by tools/build_models.py
write_fp('Adafruit_PAM8302_Mono_Amplifier', footprint(
    'Adafruit_PAM8302_Mono_Amplifier',
    'Adafruit PAM8302 2.5 W class-D mono amplifier breakout (2130): 24.13 x 15.24 mm, 1x5 2.54 mm header at x = -9.017 '
    '(pin 1 = GND, square, at the bottom; VIN SD A- A+ above it), 1.0 mm drills; 3.5 mm 2-pole screw terminal flush '
    'with the right edge, pads 6 (+) and 7 (-) at x = 8.382, y = -1.673 / +1.827; plated 2.2 mm mounting holes at '
    '(9.525, +/-5.334). From the Adafruit EagleCAD board file (CC-BY-SA).',
    'adafruit pam8302 class d amplifier speaker', 'through_hole', items, -9.5, 9.5))

# --- Adam Tech BHR-xx-VUA shrouded box headers (BHR-12-VUA = 2x06, BHR-20-VUA = 2x10) -----
# From the Adam Tech BHR-XX-VUA drawing (11/16/04): shroud length A = 2.54 * N/2 + 7.60, cavity B = 2.54 * N/2 + 5.08,
# shroud 8.80 wide and 9.10 tall, 0.64 mm square pins 3.30 mm below the board, Ø1.02 holes, 4.50 mm key notch centred on
# the odd-pin side. Same pin field as KiCad's Connector_IDC:IDC-Header_2xNN_P2.54mm_Vertical (pin 1 at the origin, odd pins
# at x = 0, even at x = 2.54, rows along +y), whose 3M-based outline is within 0.1 mm of this; symbol Conn_02xNN_Odd_Even.
def bhr_header(n):
    rows = n // 2
    A = 2.54 * rows + 7.60; B = 2.54 * rows + 5.08
    yc = 2.54 * (rows - 1) / 2
    x0, x1 = 1.27 - 4.40, 1.27 + 4.40
    y0, y1 = yc - A / 2, yc + A / 2
    items = []
    for i in range(rows):
        items.append(pad_tht(2 * i + 1, 0, 2.54 * i, 1.7, 1.0, 'rect' if i == 0 else 'circle'))
        items.append(pad_tht(2 * i + 2, 2.54, 2.54 * i, 1.7, 1.0, 'circle'))
    for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
        items.append(fp_rect(x0, y0, x1, y1, layer, w))
        items.append(fp_rect(x0, yc - 2.25, x0 + 1.2, yc + 2.25, layer, w))             # key notch, odd-pin side
    items.append(fp_rect(x0 + 1.2, y0 + 1.26, x1 - 1.2, y1 - 1.26, 'F.Fab', 0.1))       # cavity B x 6.4
    items.append(fp_line(x0, y0 + 1.0, x0 + 1.0, y0, 'F.Fab', 0.1))                     # pin 1 corner
    items.append(fp_line(x0 - 0.3, y0 - 0.3, x0 - 0.3, y0 + 1.3, 'F.SilkS', 0.12))     # pin 1 mark
    items.append(fp_line(x0 - 0.3, y0 - 0.3, x0 + 1.3, y0 - 0.3, 'F.SilkS', 0.12))
    items.append(fp_rect(x0 - 0.5, y0 - 0.5, x1 + 0.5, y1 + 0.5, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 1.27, yc, 'F.Fab', 0.8, 0.12, 90))
    items.append(model(MODEL + 'IDC-Header_2x%02d_AdamTech_BHR-VUA.wrl' % rows))        # built by tools/build_models.py
    write_fp('IDC-Header_2x%02d_P2.54mm_Vertical_AdamTech_BHR-%d-VUA' % (rows, n), footprint(
        'IDC-Header_2x%02d_P2.54mm_Vertical_AdamTech_BHR-%d-VUA' % (rows, n),
        'Adam Tech BHR-%d-VUA 2x%02d shrouded box header, vertical, 2.54 mm pitch: shroud %.2f x 8.80 mm, 9.10 mm tall, '
        'key notch on the odd-pin side, 1.0 mm drills, pin 1 square at the origin. Same pin field as '
        'Connector_IDC:IDC-Header_2x%02d_P2.54mm_Vertical. From the Adam Tech BHR-XX-VUA drawing.' % (n, rows, A, rows),
        'adam tech bhr box header idc shrouded 2x%02d' % rows, 'through_hole', items, y0 - 1.5, y1 + 1.5))
for n in (12, 20):
    bhr_header(n)

# --- Neutrik NMJ6HCD2 1/4" switched stereo jack, horizontal PCB mount ---------
# From Neutrik drawing ST-NMJ6HCD2 (04.02.03): T R S pads 6.35 mm apart with S 4.0 mm from the flange face (R 10.35,
# T 16.7), the TN RN SN switch row 16.23 mm across, Ø1.4 holes; body 20.61 long x 18.2 wide x 15.67 tall with the axis
# 9.1 mm above the board, 3 mm flange then a 5.79 mm bushing (Ø11.4 panel hole, A/F 11 nut), 8.7 mm wide rear housing.
# Same pad letters and placement as KiCad's Connector_Audio:Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal (T at the origin,
# bushing toward +x), which this check confirms; symbol Connector_Audio:AudioJack3_Switch (or AudioJack3 leaving the N pads open).
items = []
for x, n in ((0, 'T'), (6.35, 'R'), (12.7, 'S')):
    items.append(pad_tht(n, x, 0, 3.0, 1.4))
    items.append(pad_tht(n + 'N', x, 16.23, 3.0, 1.4))
    items.append(fp_text(n, x, -2.0, 'F.Fab', 0.7, 0.1))
    items.append(fp_text(n + 'N', x, 18.2, 'F.Fab', 0.7, 0.1))
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-3.91, -0.985, 16.7, 17.215, layer, w))                         # body 20.61 x 18.2
    items.append(fp_rect(-6.83, 3.765, -3.91, 12.465, layer, w))                         # rear housing
    items.append(fp_rect(16.7, 2.415, 19.7, 13.815, layer, w))                           # flange, panel face at x = 19.7
items.append(fp_rect(19.7, 2.615, 25.49, 13.615, 'F.Fab', 0.1))                          # bushing through the panel
items.append(fp_rect(-7.33, -2.0, 20.2, 18.23, 'F.CrtYd', 0.05))
items.append(fp_text('${REFERENCE}', 6.35, 8.115, 'F.Fab', 1.0, 0.15))
items.append(model(MODEL + 'Jack_6.35mm_Neutrik_NMJ6HCD2.wrl'))                          # built by tools/build_models.py
write_fp('Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal', footprint(
    'Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal',
    'Neutrik NMJ6HCD2 6.35 mm switched stereo jack, horizontal, chrome ferrule: pads T R S at x = 0 / 6.35 / 12.7 '
    '(S nearest the panel, 4.0 mm from the flange face at x = 19.7), switch contacts TN RN SN 16.23 mm across, 1.4 mm '
    'drills; body 20.61 x 18.2 mm, axis 9.1 mm above the board, bushing 5.79 mm past the flange. Same placement as '
    'Connector_Audio:Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal. From Neutrik drawing ST-NMJ6HCD2.',
    'neutrik nmj6hcd2 6.35mm 1/4 jack trs switched', 'through_hole', items, -3.5, 19.8))

# --- Same Sky (CUI) PJ-102AH 2.0 mm DC barrel jack, right angle -------------------
# From the Same Sky PJ-102AH drawing (rev 1.05, 09/12/2024): body 9.0 wide x 14.4 long x 11.0 tall, Ø6.5 opening with
# the Ø2.0 centre pin 6.5 mm above the board; terminal 1 (centre pin) 0.7 mm from the rear face, 2 (sleeve) 6.0 mm in
# front of it, 3 (switch, closed to 2 with no plug) 4.7 mm beside their midpoint; Ø1.0 pins 3.5 mm long, 1.6 mm holes.
# Same pad numbers and placement as KiCad's Connector_BarrelJack:BarrelJack_CUI_PJ-102AH_Horizontal (pad 1 at the origin,
# plug enters from +y), which this check confirms; symbol Connector:Barrel_Jack_Switch (1 centre, 2 sleeve, 3 switch).
items = [pad_tht(1, 0, 0, 2.6, 1.6, 'rect'), pad_tht(2, 0, 6.0, 2.6, 1.6), pad_tht(3, 4.7, 3.0, 2.6, 1.6)]
items.append(fp_rect(-4.5, -0.7, 4.5, 13.7, 'F.Fab', 0.1))
items.append(fp_line(-4.5, -0.7, -4.5, 13.7, 'F.SilkS'))
items.append(fp_line(-4.5, 13.7, 4.5, 13.7, 'F.SilkS'))
items.append(fp_line(-4.5, -0.7, -1.8, -0.7, 'F.SilkS'))
items.append(fp_line(1.8, -0.7, 4.5, -0.7, 'F.SilkS'))
items.append(fp_line(4.5, -0.7, 4.5, 1.2, 'F.SilkS'))
items.append(fp_line(4.5, 4.8, 4.5, 13.7, 'F.SilkS'))
items.append(fp_line(-4.5, 10.2, 4.5, 10.2, 'F.Fab', 0.1))                                # 3.5 mm top step at the opening
items.append(fp_rect(-5.0, -1.8, 6.5, 14.2, 'F.CrtYd', 0.05))
items.append(fp_text('1 centre 2 sleeve 3 switch', 0, 9.0, 'F.Fab', 0.45, 0.08))
items.append(fp_text('${REFERENCE}', -1.8, 6.5, 'F.Fab', 0.8, 0.12, 90))
items.append(model(MODEL + 'BarrelJack_SameSky_PJ-102AH.wrl'))                          # built by tools/build_models.py
write_fp('BarrelJack_SameSky_PJ-102AH_Horizontal', footprint(
    'BarrelJack_SameSky_PJ-102AH_Horizontal',
    'Same Sky (CUI) PJ-102AH 2.0 mm centre pin DC barrel jack, right angle, 5 A: pad 1 = centre pin (square, 0.7 mm from '
    'the rear face), pad 2 = sleeve 6.0 mm toward the opening, pad 3 = switch (closed to the sleeve with no plug) 4.7 mm '
    'to the side; 1.6 mm drills; body 9.0 x 14.4 mm, 11.0 mm tall, plug enters from +y. Same placement as '
    'Connector_BarrelJack:BarrelJack_CUI_PJ-102AH_Horizontal. From the Same Sky drawing.',
    'same sky cui pj-102ah dc barrel jack power', 'through_hole', items, -2.8, 15.2))

# --- WIMA MKS2 1.0 uF 63 V (MKS2C041001F00KO) PET film capacitor, PCM 5 ----------
# From the WIMA MKS 2 datasheet (03.26): the 1.0 uF / 63 VDC size is 7.2 long x 5.0 wide x 10.0 high, 5.0 mm pin
# spacing, Ø0.5 pins. Same pad placement as KiCad's Capacitor_THT:C_Rect_L7.2mm_W5.0mm_P5.00mm (pin 1 at the origin)
# but with the real height in the model; symbol Device:C.
items = [pad_tht(1, 0, 0, 1.6, 0.8, 'rect'), pad_tht(2, 5.0, 0, 1.6, 0.8)]
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-1.1, -2.5, 6.1, 2.5, layer, w))
items.append(fp_rect(-1.35, -2.75, 6.35, 2.75, 'F.CrtYd', 0.05))
items.append(fp_text('${REFERENCE}', 2.5, 0, 'F.Fab', 0.7, 0.1))
items.append(model(MODEL + 'C_Rect_L7.2mm_W5.0mm_H10.0mm_WIMA_MKS2.wrl'))                # built by tools/build_models.py
write_fp('C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2', footprint(
    'C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2',
    'WIMA MKS2 PET film capacitor, 7.2 x 5.0 mm body 10.0 mm high (the 1.0 uF 63 V MKS2C041001F00 size), 5.0 mm pitch, '
    '0.8 mm drills for the 0.5 mm pins. Same pads as Capacitor_THT:C_Rect_L7.2mm_W5.0mm_P5.00mm. From the WIMA MKS 2 '
    'datasheet.', 'wima mks2 film capacitor pet 5mm', 'through_hole', items, -3.5, 3.5))

# ======================================================= Sega Super Prologue 21 harmony board (Roland 01-HR-SE) parts
# Sources: our own best-effort packs for the two Roland custom chips (no maker datasheet exists; pin tables compiled
# from the Roland VS-880EX service notes by the HarmonyBoard research session, whose make_custom_ds.py writes the
# symbol, footprint and PDF kept under lib/best-effort/ and docs/datasheets/; regenerate there, do not edit here), the
# Hitachi H8/3040 hardware manual, and the maker datasheets of the other ICs (see docs/components.md).

DS_LOCAL = '${TBD_KICAD_DIR}/docs/datasheets/'
BEST_EFFORT = os.path.join(LIB, 'best-effort')

# --- Roland RSP2 = Ricoh RF5C332, 100-pin QFP (our best-effort pack; unit A signals, unit B power) --------------------------------
symbols.append(vendored_symbol(
    os.path.join(BEST_EFFORT, 'RF5C332', 'RF5C332.kicad_sym'), 'RF5C332', 'RF5C332',
    f'{LIBNAME}:QFP-100_14x20mm_P0.65mm_RF5C332', DS_LOCAL + 'RF5C332_best-effort-datasheet_public.pdf',
    'Roland RSP2 (R00785101) custom audio signal processor, made by Ricoh as RF5C332; 100-pin QFP. BEST-EFFORT, '
    'unofficial: pin numbers and names KNOWN from the Roland VS-880EX service notes, electrical types INFERRED from '
    'the names, supply probably 5 V. Unit A signals, unit B power. Used in the Roland VS-880/VS-880EX and on the Sega '
    'Super Prologue 21 harmony board (IC12).', 'Roland RSP2 RF5C332 Ricoh custom DSP VS-880 harmony best-effort'))
vendored_footprint(os.path.join(BEST_EFFORT, 'RF5C332', 'QFP-100_14x20mm_P0.65mm_RF5C332.kicad_mod'),
                   'QFP-100_14x20mm_P0.65mm_RF5C332',
                   'Roland RSP2 / Ricoh RF5C332 100-pin QFP, BEST-EFFORT: KiCad standard PQFP-100_14x20mm_P0.65mm pads '
                   '(30/20/30/20); body 14 x 20 mm and 0.65 mm pitch inferred from photos, lead length and outline not '
                   'measured. 3D: KiCad generic PQFP body.', 'QFP Roland RSP2 RF5C332 best-effort',
                   '${KICAD9_3DMODEL_DIR}/Package_QFP.3dshapes/PQFP-100_14x20mm_P0.65mm.step')

# --- Roland ESP2 = Toshiba TC170C140AF-003, 144-pin QFP (our best-effort pack; unit A signals, unit B power) ---------------------
symbols.append(vendored_symbol(
    os.path.join(BEST_EFFORT, 'TC170C140AF-003', 'TC170C140AF-003.kicad_sym'), 'TC170C140AF-003', 'TC170C140AF-003',
    f'{LIBNAME}:QFP-144_28x28mm_P0.65mm_TC170C140AF-003', DS_LOCAL + 'TC170C140AF-003_best-effort-datasheet_public.pdf',
    'Roland ESP2 (R00892556) custom effects / pitch-shift DSP, Toshiba gate array TC170C140AF-003; 144-pin QFP. '
    'BEST-EFFORT, unofficial: pin numbers and names KNOWN from two drawings in the Roland VS-880EX service notes, '
    'electrical types INFERRED from the names, supply probably 5 V. Unit A signals, unit B power. Used in the Roland '
    'VS-880/VS-880EX and on the Sega Super Prologue 21 harmony board (IC4).',
    'Roland ESP2 TC170C140AF-003 Toshiba custom DSP effects VS-880 harmony best-effort'))
vendored_footprint(os.path.join(BEST_EFFORT, 'TC170C140AF-003', 'QFP-144_28x28mm_P0.65mm_TC170C140AF-003.kicad_mod'),
                   'QFP-144_28x28mm_P0.65mm_TC170C140AF-003',
                   'Roland ESP2 / Toshiba TC170C140AF-003 144-pin QFP, BEST-EFFORT: KiCad standard PQFP-144_28x28mm_P0.65mm '
                   'pads; body 28 x 28 mm and 0.65 mm pitch inferred from photos, lead length and outline not measured. '
                   '3D: KiCad generic PQFP body.', 'QFP Roland ESP2 TC170C140AF-003 best-effort',
                   '${KICAD9_3DMODEL_DIR}/Package_QFP.3dshapes/PQFP-144_28x28mm_P0.65mm.step')


# --- gull-wing / J-lead small-outline footprints ---------------------------------------------------------------------
def so_footprint(name, n, body_w, body_l, pad_x, pad_l, pad_w, pitch, descr, tags, model_name, j_lead=False, gaps=(),
                 model_path=None):
    """Dual-row small-outline package, pins 1..n/2 down the -X side (pin 1 top-left), n/2+1..n up the +X side.
    body_w x body_l (x by y), pad centres at +/-pad_x, pad_l x pad_w. gaps: list of (after_pin_index, extra_mm) for
    SOJ bodies with missing positions. model_path: a full model path in place of tbd's model_name."""
    rows = n // 2
    ys, y = [], 0.0
    for i in range(rows):
        ys.append(y)
        y += pitch + sum(e for a, e in gaps if a == i + 1)
    yc = (ys[0] + ys[-1]) / 2
    ys = [v - yc for v in ys]
    items = []
    for i in range(rows):
        items.append(pad_smd(i + 1, -pad_x, ys[i], pad_l, pad_w))
        items.append(pad_smd(n - i, pad_x, ys[i], pad_l, pad_w))
    hw, hl = body_w / 2, body_l / 2
    ch = min(1.0, body_w / 4)                                          # pin-1 chamfer on F.Fab
    items.append(f'(fp_poly (pts (xy {f(-hw + ch)} {f(-hl)}) (xy {f(hw)} {f(-hl)}) (xy {f(hw)} {f(hl)}) (xy {f(-hw)} {f(hl)})'
                 f' (xy {f(-hw)} {f(-hl + ch)})) (stroke (width 0.1) (type default)) (fill no) (layer "F.Fab") (uuid "{U()}"))')
    # silk: the two short ends of the body, continued down the long sides until just before the pad rows
    sx = hw + 0.11
    ye = -ys[0] - pad_w / 2 - 0.3                                       # where the pad row begins (abs y)
    for sy in (-1, 1):
        items.append(fp_line(-sx, sy * hl, sx, sy * hl, 'F.SilkS'))
        if hl > ye + 0.2:
            items.append(fp_line(-sx, sy * hl, -sx, sy * ye, 'F.SilkS'))
            items.append(fp_line(sx, sy * hl, sx, sy * ye, 'F.SilkS'))
    items.append(fp_line(-(pad_x + pad_l / 2 + 0.3), ys[0] - pad_w / 2, -(pad_x + pad_l / 2 + 0.3), ys[0] + pad_w / 2, 'F.SilkS', 0.3))
    cx, cy = pad_x + pad_l / 2 + 0.25, max(hl, -ys[0] + pad_w / 2) + 0.25
    items.append(fp_rect(-cx, -cy, cx, cy, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab', min(1.0, body_w / 5), 0.15))
    items.append(model(model_path or MODEL + model_name + '.wrl'))
    write_fp(name, footprint(name, descr, tags, 'smd', items, -(cy + 0.8), cy + 0.8))

# Toshiba SOP14-P-300-1.27A (TC74HC00AF, IC23): body 10.3 x 5.3 mm, lead span 7.8 +/-0.3, pitch 1.27, lead 0.43 wide,
# foot 0.8 +/-0.2, 1.9 mm max tall (Toshiba TC74HC00AP/AF datasheet 2026-04-21, outline page). No stock KiCad
# footprint has this 5.3 mm body with 14 leads at 1.27 mm (SOIC-14 is 3.9 mm, SOIC-14W 7.5 mm).
so_footprint('SOP-14_5.3x10.3mm_P1.27mm', 14, 5.3, 10.3, 3.5, 1.9, 0.6, 1.27,
             'SOP-14, 5.3 x 10.3 mm body, 7.8 mm lead span, 1.27 mm pitch, 1.9 mm tall (EIAJ 300 mil SOP; Toshiba '
             'SOP14-P-300-1.27A as on the TC74HC00AF). From the Toshiba outline drawing.',
             'SOP SOP14 EIAJ Toshiba TC74HC00AF 74HC', 'SOP-14_5.3x10.3mm')
# Renesas/Mitsubishi 8P2S-A = P-SOP8-4.4x5-1.27 (M51953AFP IC7, M5218AFP IC20/22) and NEC P-LSOP8-4.4x5.2-1.27 = G2
# "225 mil" (uPC4570G2, IC16-18/21/24): body 4.4 wide x 5.0/5.2 long, lead span HE 5.9-6.5 mm, pitch 1.27, lead 0.4,
# foot 0.2-0.6, 1.9 mm max tall (M51953A/B datasheet REJ03D0776-0200 page 10; uPC4570 R03DS0135EJ0200 page 10).
so_footprint('SOP-8_4.4x5.0mm_P1.27mm', 8, 4.4, 5.0, 2.95, 1.7, 0.6, 1.27,
             'SOP-8, 4.4 x 5.0 mm body, 6.2 mm lead span, 1.27 mm pitch (Mitsubishi/Renesas 8P2S-A, P-SOP8-4.4x5-1.27; '
             'also NEC P-LSOP8-4.4x5.2-1.27, the 225 mil G2). From the M51953A and uPC4570 datasheet drawings.',
             'SOP SOP8 8P2S-A M51953AFP M5218AFP uPC4570G2 225mil', 'SOP-8_4.4x5.0mm')
# Toshiba SOP8-P-1.27 (TC7WU04F, IC11): body 5.0 x 3.1 mm, lead span 4.5 +0.3/-0.2, pitch 1.27, lead 0.35, 1.5 mm tall
# (TC7WU04F/FU/FK datasheet 2009-09-30 page 5).
so_footprint('SOP-8_3.1x5.0mm_P1.27mm', 8, 3.1, 5.0, 2.2, 1.5, 0.6, 1.27,
             'SOP-8, 3.1 x 5.0 mm body, 4.5 mm lead span, 1.27 mm pitch, 1.5 mm tall (Toshiba SOP8-P-1.27 as on the '
             'TC7WU04F). From the Toshiba package drawing.', 'SOP SOP8 Toshiba TC7WU04F 7W', 'SOP-8_3.1x5.0mm')
# Panasonic SOJ026-P-0300A (MN41C4256ASJ-07, IC9): 20 J-leads in 26 positions, 300 mil: body 17.15 x 7.62 mm (8.4 over
# the leads), pitch 1.27 with a 5.08 mm gap (1.27 x 4, 5.08, 1.27 x 4), 3.5 mm tall, lead 0.45 wide, 6.8 mm between the
# J-bends (datasheet MN41C4256A/AL/ASJ page 22). Pads as KiCad's SOJ-24_7.62x15.875mm (+/-3.6, 2.1 x 0.6).
so_footprint('SOJ-20-26_7.62x17.15mm_P1.27mm', 20, 7.62, 17.15, 3.6, 2.1, 0.6, 1.27,
             'SOJ-20 in a 26-position 300 mil body, 17.15 x 7.62 mm (8.4 mm over the J-leads), 1.27 mm pitch with a 5.08 mm '
             'centre gap (Panasonic SOJ026-P-0300A, MN41C4256ASJ 256K x 4 DRAM). From the Panasonic drawing.',
             'SOJ SOJ-20 SOJ-26 DRAM MN41C4256ASJ', 'SOJ-20-26_7.62x17.15mm', j_lead=True, gaps=((5, 5.08),))

# --- Seiko Epson SG-531P half-size DIP oscillator with its leads formed outward for surface mounting (X2, X4) ---------
# SG-51/531 datasheet: body 13.7 max x 6.6 x 5.3 mm max, four 0.51 mm leads on a 7.62 x 7.62 mm square (DIP-8 corner
# positions 1, 4, 5, 8); pin 1 OE, 4 GND, 5 OUT, 8 VDD. On the harmony board the leads are bent outward at the body base
# (photo IMG_1397): pads 2.4 mm long on the 7.62 mm pitch, starting just outside the 6.6 mm body. Pad reach from the photo.
sg_items = []
for num, sx, sy in (('1', -1, 1), ('4', 1, 1), ('5', 1, -1), ('8', -1, -1)):
    sg_items.append(pad_smd(num, sx * 3.81, sy * 4.6, 1.2, 2.4))
sg_items += [fp_rect(-6.85, -3.3, 6.85, 3.3, 'F.Fab'),
             fp_line(-6.85, -2.3, -5.85, -3.3, 'F.Fab'),
             fp_rect(-6.96, -3.41, 6.96, 3.41, 'F.SilkS'),
             fp_line(-4.7, 3.9, -4.7, 5.9, 'F.SilkS', 0.3),                     # pin-1 mark beside pad 1
             fp_rect(-7.1, -6.05, 7.1, 6.05, 'F.CrtYd', 0.05),
             fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15),
             fp_text('1 OE 4 GND 5 OUT 8 VDD', 0, 1.8, 'F.Fab', 0.6, 0.1),
             model(MODEL + 'Oscillator_SG-531P_SMD.wrl')]
write_fp('Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads',
         footprint('Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads',
                   'Seiko Epson SG-531P / SG-531PH half-size DIP crystal oscillator (13.7 x 6.6 x 5.3 mm) surface-mounted with '
                   'its four leads bent outward, as Roland fits it: pads on the 7.62 x 7.62 mm DIP-8 corner positions 1, 4, 5, 8. '
                   'Body from the Epson SG-51/531 datasheet, lead reach from a board photo. Symbol: stock Oscillator:SG-531.',
                   'oscillator SG-531 SG-531PH Epson SMD formed leads Roland', 'smd', sg_items, -7.0, 7.0))


# --- Hitachi H8/3040 (HD6433040F16, IC1): 100-pin QFP FP-100B ----------------------------------------------------------
# Pin assignment from the H8/3040 Series Hardware Manual, Figure 1-2 and Table 1-2 (FP-100B/TFP-100B). Names give the
# port first and the bus/peripheral alternates after it (mode 5 style); the mode pins MD2-0 select which function the
# address and data pins have. Active-low names carry the manual's overlines.
def _h8(num, name, t='bidirectional'):
    return (str(num), name, t)
h8_left = [_h8(62, '~{RES}', 'input'), _h8(61, '~{STBY}', 'input'), _h8(63, '~{NMI}', 'input'), _h8(9, '~{RESO}', 'open_collector'),
           None, _h8(72, 'MD0', 'input'), _h8(73, 'MD1', 'input'), _h8(74, 'MD2', 'input'),
           None, _h8(65, 'EXTAL', 'input'), _h8(66, 'XTAL', 'passive'), _h8(60, 'ø', 'output'),
           None, _h8(17, 'P40/D0'), _h8(18, 'P41/D1'), _h8(19, 'P42/D2'), _h8(20, 'P43/D3'), _h8(22, 'P44/D4'), _h8(23, 'P45/D5'),
           _h8(24, 'P46/D6'), _h8(25, 'P47/D7'), _h8(26, 'P30/D8'), _h8(27, 'P31/D9'), _h8(28, 'P32/D10'), _h8(29, 'P33/D11'),
           _h8(30, 'P34/D12'), _h8(31, 'P35/D13'), _h8(32, 'P36/D14'), _h8(33, 'P37/D15'),
           None, _h8(35, 'P10/A0'), _h8(36, 'P11/A1'), _h8(37, 'P12/A2'), _h8(38, 'P13/A3'), _h8(39, 'P14/A4'), _h8(40, 'P15/A5'),
           _h8(41, 'P16/A6'), _h8(42, 'P17/A7'), _h8(44, 'P20/A8'), _h8(45, 'P21/A9'), _h8(46, 'P22/A10'), _h8(47, 'P23/A11'),
           _h8(48, 'P24/A12'), _h8(49, 'P25/A13'), _h8(50, 'P26/A14'), _h8(51, 'P27/A15'), _h8(52, 'P50/A16'), _h8(53, 'P51/A17'),
           _h8(54, 'P52/A18'), _h8(55, 'P53/A19'),
           None, _h8(68, 'P63/~{AS}'), _h8(69, 'P64/~{RD}'), _h8(70, 'P65/~{HWR}'), _h8(71, 'P66/~{LWR}'), _h8(57, 'P60/~{WAIT}'),
           _h8(58, 'P61/~{BREQ}'), _h8(59, 'P62/~{BACK}')]
h8_right = [_h8(34, 'VCC', 'power_in'), _h8(67, 'VCC', 'power_in'), _h8(100, 'VCC', 'power_in'), _h8(75, 'AVCC', 'power_in'),
            _h8(76, 'VREF', 'input'), None,
            _h8(10, 'VSS', 'power_in'), _h8(21, 'VSS', 'power_in'), _h8(43, 'VSS', 'power_in'), _h8(56, 'VSS', 'power_in'),
            _h8(64, 'VSS', 'power_in'), _h8(91, 'VSS', 'power_in'), _h8(85, 'AVSS', 'power_in'), None,
            _h8(90, 'P84/~{CS0}'), _h8(89, 'P83/~{CS1}/~{IRQ3}'), _h8(88, 'P82/~{CS2}/~{IRQ2}'), _h8(87, 'P81/~{CS3}/~{IRQ1}'),
            _h8(86, 'P80/~{RFSH}/~{IRQ0}'), None,
            _h8(11, 'P90/TxD0'), _h8(12, 'P91/TxD1'), _h8(13, 'P92/RxD0'), _h8(14, 'P93/RxD1'), _h8(15, 'P94/SCK0/~{IRQ4}'),
            _h8(16, 'P95/SCK1/~{IRQ5}'), None,
            _h8(77, 'P70/AN0', 'input'), _h8(78, 'P71/AN1', 'input'), _h8(79, 'P72/AN2', 'input'), _h8(80, 'P73/AN3', 'input'),
            _h8(81, 'P74/AN4', 'input'), _h8(82, 'P75/AN5', 'input'), _h8(83, 'P76/AN6/DA0'), _h8(84, 'P77/AN7/DA1'), None,
            _h8(92, 'PA0/TP0/~{TEND0}/TCLKA'), _h8(93, 'PA1/TP1/~{TEND1}/TCLKB'), _h8(94, 'PA2/TP2/TIOCA0/TCLKC'),
            _h8(95, 'PA3/TP3/TIOCB0/TCLKD'), _h8(96, 'PA4/TP4/TIOCA1/A23'), _h8(97, 'PA5/TP5/TIOCB1/A22'),
            _h8(98, 'PA6/TP6/TIOCA2/A21'), _h8(99, 'PA7/TP7/TIOCB2/A20'), None,
            _h8(1, 'PB0/TP8/TIOCA3'), _h8(2, 'PB1/TP9/TIOCB3'), _h8(3, 'PB2/TP10/TIOCA4'), _h8(4, 'PB3/TP11/TIOCB4'),
            _h8(5, 'PB4/TP12/TOCXA4'), _h8(6, 'PB5/TP13/TOCXB4'), _h8(7, 'PB6/TP14/~{DREQ0}'), _h8(8, 'PB7/TP15/~{DREQ1}/~{ADTRG}')]
assert sorted(int(p[0]) for p in h8_left + h8_right if p) == list(range(1, 101))
symbols.append(box_symbol(
    'HD6433040F', 'U', h8_left, h8_right, 'Package_QFP:LQFP-100_14x14mm_P0.5mm',
    'https://www.renesas.com/en/document/mah/h83040-series-hardware-manual',
    'Hitachi H8/3040 16-bit microcontroller (HD6433040F: 64 KB mask ROM, 2 KB RAM, 16 MHz), 100-pin QFP FP-100B '
    '(14 x 14 mm body, 0.5 mm pitch, 16 mm lead span, 2.7 mm thick; the LQFP-100_14x14mm land pattern fits). Pin names '
    'give the port and its bus or peripheral alternate; MD2-0 select the operating mode. Also covers the HD6433041/42 '
    'and the HD6473042 PROM part in the same package. Control CPU (IC1) of the Sega Super Prologue 21 harmony board.',
    'H8 H8/3040 HD6433040 Hitachi microcontroller QFP-100 harmony', 'LQFP*14x14mm*P0.5mm* QFP*14x14mm*P0.5mm*'))

# --- Mitsubishi M51953AFP (IC7): voltage-detecting reset IC, 8-pin SOP ------------------------------------------------
# Pin arrangement from the M51953A/B, M51954A/B datasheet (Renesas REJ03D0776-0200): 4 GND, 5 delay capacitor,
# 6 output, 7 power supply, 1/2/3/8 NC. "A" = output with constant-current load (internal pull-up), "L" reset type:
# the output is low while VCC is below the 4.2 V (typ.) threshold and for the delay set by Cd (td = 0.34 us per pF).
symbols.append(box_symbol(
    'M51953AFP', 'U', [('7', 'VCC', 'power_in'), None, ('5', 'Cd', 'passive'), None, ('4', 'GND', 'power_in')],
    [None, ('6', '~{RESET}', 'output'), None, ('1', 'NC', 'no_connect'), ('2', 'NC', 'no_connect'), ('3', 'NC', 'no_connect'),
     ('8', 'NC', 'no_connect')],
    f'{LIBNAME}:SOP-8_4.4x5.0mm_P1.27mm', 'https://www.renesas.com/en/document/dst/m51953ab-m51954ab-datasheet',
    'Mitsubishi (Renesas) M51953AFP voltage-detecting / system-reset IC: active-low reset output with constant-current '
    'pull-up, 4.2 V typ. threshold, power-on delay set by the capacitor on Cd (td = 0.34 us x Cd[pF]), VCC 2-17 V. '
    '8-pin SOP 8P2S-A (4.4 x 5.0 mm); pins 1, 2, 3, 8 NC. Power-on reset (IC7) on the Sega Super Prologue 21 harmony board.',
    'reset supervisor voltage detector M51953 Mitsubishi Renesas', 'SOP*4.4x5*'))

# --- Panasonic MN41C4256ASJ-07 (IC9): 256K x 4 fast-page DRAM, SOJ-26/20 --------------------------------------------
# Pin assignment (SOJ, top view) from the MN41C4256A/AL/ASJ datasheet page 1: 1 DQ1, 2 DQ2, 3 WE, 4 RAS, 5 NC, 6-9 A0-A3,
# 10 VCC, 11-15 A4-A8, 16 OE, 17 CAS, 18 DQ3, 19 DQ4, 20 VSS.
symbols.append(box_symbol(
    'MN41C4256ASJ', 'U',
    [('6', 'A0', 'input'), ('7', 'A1', 'input'), ('8', 'A2', 'input'), ('9', 'A3', 'input'), ('11', 'A4', 'input'),
     ('12', 'A5', 'input'), ('13', 'A6', 'input'), ('14', 'A7', 'input'), ('15', 'A8', 'input'), None,
     ('4', '~{RAS}', 'input'), ('17', '~{CAS}', 'input'), ('3', '~{WE}', 'input'), ('16', '~{OE}', 'input')],
    [('10', 'VCC', 'power_in'), None, ('1', 'DQ1', 'bidirectional'), ('2', 'DQ2', 'bidirectional'), ('18', 'DQ3', 'bidirectional'),
     ('19', 'DQ4', 'bidirectional'), None, None, None, None, None, ('5', 'NC', 'no_connect'), None, ('20', 'VSS', 'power_in')],
    f'{LIBNAME}:SOJ-20-26_7.62x17.15mm_P1.27mm', 'https://www.datasheetarchive.com/?q=MN41C4256ASJ',
    'Panasonic MN41C4256ASJ-07 CMOS DRAM, 262,144 x 4 bit, 70 ns, fast page mode, 512 refresh cycles / 8 ms, 5 V; '
    '20-pin SOJ in a 26-position 300 mil body. Pins 1 DQ1, 2 DQ2, 3 WE, 4 RAS, 5 NC, 6-9 A0-A3, 10 VCC, 11-15 A4-A8, '
    '16 OE, 17 CAS, 18 DQ3, 19 DQ4, 20 VSS. Delay memory (IC9) on the Sega Super Prologue 21 harmony board.',
    'DRAM 256Kx4 1Mbit fast page MN41C4256 Panasonic SOJ', 'SOJ*20*'))

# --- NEC uPD63200GS (IC14): 18-bit 2-channel audio DAC, 16-pin SOP 300 mil -------------------------------------------
# Pin connection (top view) from the Japanese datasheet S10300JJ2V0DS00 (1995-07) page 2; package P16GM-50-300B-1
# page 17: body 10.46 max x 5.6 mm, lead span 7.7 +/-0.3, pitch 1.27, 1.8 mm tall: KiCad SOIC-16W_5.3x10.2mm_P1.27mm fits.
symbols.append(box_symbol(
    'uPD63200GS', 'U',
    [('4', 'DVDD', 'power_in'), ('7', 'AVDD', 'power_in'), ('8', 'AVDD', 'power_in'), None,
     ('16', 'CLK', 'input'), ('15', 'SI/LSI', 'input'), ('14', 'LRSEL/RSI', 'input'), ('13', 'LRCK/WDCK', 'input'), None,
     ('1', '4/8FS_SEL', 'input'), ('3', '16/18BIT_SEL', 'input'), None,
     ('2', 'DGND', 'power_in'), ('5', 'AGND', 'power_in'), ('12', 'AGND', 'power_in')],
    [None, None, None, None, ('11', 'L.OUT', 'output'), ('10', 'L.REF', 'passive'), None, ('6', 'R.OUT', 'output'),
     ('9', 'R.REF', 'passive')],
    'Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm', 'https://www.datasheetarchive.com/?q=uPD63200GS',
    'NEC uPD63200GS 18-bit 2-channel audio D/A converter, 8x oversampling digital filter, serial (MSB first) or 16/18-bit '
    'parallel-word input, 5 V, 16-pin SOP 300 mil (P16GM-50-300B-1: 10.46 x 5.6 mm, 7.7 mm span, SOIC-16W_5.3x10.2mm fits). '
    'Pins 1 4/8fs select, 2 DGND, 3 16/18-bit select, 4 DVDD, 5/12 AGND, 6 R out, 7/8 AVDD, 9 R ref, 10 L ref, 11 L out, '
    '13 LRCK/WDCK, 14 LRSEL/RSI, 15 SI/LSI, 16 CLK. Audio DAC (IC14) on the Sega Super Prologue 21 harmony board.',
    'DAC audio 18-bit uPD63200 NEC', 'SOIC*16W*5.3x10.2mm*'))

# --- AKM AK5345-VS (IC13): 16-bit 2-channel delta-sigma ADC, 28-pin SOP. BEST-EFFORT pin map --------------------------
# No AK5345 datasheet could be found (2026-12-03: not on AKM's site, alldatasheet, datasheetarchive, digchip; the AK5343,
# AK5344 and AK5350 named beside it in the AKM catalogue are missing too, and the AKD5350 board belongs to the AK5350, a
# 28-pin VSOP with a different pin order). The map below is the AK5340-VS, the 18-bit member of the same 28-pin SOP
# family (alldatasheet.com document 128449, "C-MOS 18-BIT 2 CHANNEL A/D CONVERTER", pin-reference page): INFERRED for the
# AK5345, whose 16-bit output matches the AK5340 with SEL18 (pin 9) low. Verify against the board before trusting it.
symbols.append(box_symbol(
    'AK5345-VS', 'U',
    [('4', 'AVDD', 'power_in'), ('18', 'DVDD', 'power_in'), ('24', 'DVDD', 'power_in'), None,
     ('1', 'AINL+', 'input'), ('2', 'AINL-', 'input'), ('28', 'AINR+', 'input'), ('27', 'AINR-', 'input'), None,
     ('3', 'VREF_IN', 'input'), ('26', 'VREF_OUT', 'output'), None,
     ('20', 'CLK', 'input'), ('12', 'CMODE', 'input'), ('13', 'SMODE', 'input'), ('9', 'SEL18', 'input'), ('10', '~{PD}', 'input'),
     None, ('5', 'AGND', 'power_in'), ('19', 'DGND', 'power_in')],
    [None, None, None, None, ('16', 'SDATA', 'output'), ('15', 'SCLK', 'bidirectional'), ('14', 'L/R', 'bidirectional'),
     ('17', 'FSYNC', 'bidirectional'), None, ('8', 'TST1', 'bidirectional'), ('11', 'TST2', 'input'), ('21', 'TST3', 'bidirectional'),
     ('22', 'TST4', 'input'), None, ('6', 'NC', 'no_connect'), ('7', 'NC', 'no_connect'), ('23', 'NC', 'no_connect'),
     ('25', 'NC', 'no_connect')],
    'Package_SO:SOIC-28W_7.5x18.7mm_P1.27mm', 'https://www.alldatasheet.com/datasheet-pdf/pdf/128449/ETC1/AK5340-VS.html',
    'AKM AK5345-VS 16-bit 2-channel 64x delta-sigma audio ADC, 5 V, serial output, 28-pin SOP 7.5 x 18.7 x 2.2 mm '
    '(stock SOIC-28W_7.5x18.7mm fits). BEST-EFFORT: no AK5345 datasheet found; pin names and numbers are those of the '
    'AK5340-VS, the 18-bit member of the same family (alldatasheet document 128449), INFERRED for the AK5345. Pins 1/2 '
    'AINL+/-, 27/28 AINR-/+, 3 VREF in, 26 VREF out, 4 AVDD, 5 AGND, 18/24 DVDD, 19 DGND, 20 CLK, 9 SEL18, 10 PD, 12 CMODE, '
    '13 SMODE, 14 L/R, 15 SCLK, 16 SDATA, 17 FSYNC, 8/11/21/22 TST1-4, 6/7/23/25 NC. Mic-path ADC (IC13) on the Sega Super '
    'Prologue 21 harmony board.', 'ADC audio 16-bit delta-sigma AK5345 AK5340 AKM best-effort', 'SOIC*28W*7.5x18.7mm*'))

# --- Toshiba TC7WU04F (IC11): triple unbuffered inverter, SOP-8 ------------------------------------------------------
# Pin configuration from the TC7WU04F/FU/FK datasheet (2009-09-30) page 2: 1 1A, 2 3Y, 3 2A, 4 GND, 5 2Y, 6 3A, 7 1Y,
# 8 VCC. Unbuffered (single-stage) inverters, meant for crystal oscillators; VCC 2-6 V.
symbols.append(box_symbol(
    'TC7WU04F', 'U',
    [('8', 'VCC', 'power_in'), None, ('1', '1A', 'input'), ('3', '2A', 'input'), ('6', '3A', 'input'), None, ('4', 'GND', 'power_in')],
    [None, None, ('7', '1Y', 'output'), ('5', '2Y', 'output'), ('2', '3Y', 'output')],
    f'{LIBNAME}:SOP-8_3.1x5.0mm_P1.27mm', 'https://toshiba.semicon-storage.com/info/TC7WU04F_datasheet_en_20090930.pdf',
    'Toshiba TC7WU04F triple unbuffered CMOS inverter (crystal-oscillator inverter), VCC 2-6 V, 8-pin SOP8-P-1.27 '
    '(3.1 x 5.0 mm). Pins 1 1A, 2 3Y, 3 2A, 4 GND, 5 2Y, 6 3A, 7 1Y, 8 VCC. Drives the 22.5792 MHz crystal (IC11/X6) on '
    'the Sega Super Prologue 21 harmony board.', 'inverter unbuffered oscillator 7WU04 TC7WU04 Toshiba', 'SOP*3.1x5*'))


# ======================================================= Sega Super Prologue 21 DSP board (two Roland/BOSS LSP channels)
# Sources: our best-effort packs for the two BOSS-numbered chips (written by make_mb87837_ds.py and make_r00671467_ds.py
# in the TechDocs DSP-board research tools; regenerate there, do not edit lib/best-effort/), the Hitachi H8/338 series
# manual for the H8/336, and the maker datasheets of the others (see docs/components.md). The 3D bodies of the two QFPs
# are built by tools/build_models.py with the markings read on the board.

# --- Roland/BOSS LSP = Fujitsu MB87837 (R15239206), 80-pin QFP 14 x 20 (our best-effort pack; unit A signals, B power) -
symbols.append(vendored_symbol(
    os.path.join(BEST_EFFORT, 'MB87837', 'MB87837.kicad_sym'), 'MB87837', 'MB87837',
    f'{LIBNAME}:QFP-80_14x20mm_P0.8mm_MB87837', DS_LOCAL + 'MB87837_best-effort-datasheet_public.pdf',
    'Roland/BOSS LSP (R15239206) effects DSP, Fujitsu MB87837PF-G-BND; 80-pin QFP 14 x 20 mm, 0.8 mm pitch. BEST-EFFORT, '
    'unofficial: pin names KNOWN from the Roland SC-8820 and SC-88Pro service notes, electrical types INFERRED; one '
    '256K x 4 DRAM on ED0-3/EA0-8, host port CD0-7/CA0-3, clock 768 fs (33.8688 MHz at 44.1 kHz). Unit A signals, '
    'unit B power. Used in the BOSS ME-X, Roland SC-88Pro/SC-8820/SC-8850 and on the Sega Super Prologue 21 DSP board '
    '(IC4, IC12).', 'Roland BOSS LSP MB87837 Fujitsu effects DSP SC-88Pro ME-X best-effort'))
vendored_footprint(os.path.join(BEST_EFFORT, 'MB87837', 'QFP-80_14x20mm_P0.8mm_MB87837.kicad_mod'),
                   'QFP-80_14x20mm_P0.8mm_MB87837',
                   'Roland/BOSS LSP MB87837 80-pin QFP, BEST-EFFORT: KiCad standard PQFP-80_14x20mm_P0.8mm pads (24/16 leads); '
                   'body 14 x 20 mm and 0.8 mm pitch measured on a board photo, height not measured (2.7 mm assumed, EIAJ). '
                   '3D: our body printed BOSS / R15239206 / MB87837 / 9447 K00 as on the SP21 DSP board.',
                   'QFP Roland BOSS LSP MB87837 best-effort', MODEL + 'QFP-80_14x20mm_MB87837.wrl')

# --- BOSS R00671467 = Hitachi HD6433368L07F (H8/336 with BOSS mask ROM), 80-pin QFP FP-80A (our best-effort pack) ---------
symbols.append(vendored_symbol(
    os.path.join(BEST_EFFORT, 'R00671467', 'R00671467.kicad_sym'), 'R00671467', 'R00671467',
    f'{LIBNAME}:QFP-80_14x14mm_P0.65mm_FP-80A_R00671467', DS_LOCAL + 'R00671467_best-effort-datasheet_public.pdf',
    'BOSS R00671467 = Hitachi HD6433368L07F, an H8/336 (H8/300 core, 24 KB mask ROM with BOSS code L07, 1 KB RAM) in the '
    '80-pin QFP FP-80A (14 x 14 mm, 0.65 mm pitch, 17.2 mm span, 2.7 mm body). Pin names KNOWN from the Hitachi H8/338 '
    'series manual (single-chip mode 3 names); the board wiring in the best-effort datasheet is INFERRED. Unit A signals, '
    'unit B power. Controller (IC18) of the Sega Super Prologue 21 DSP board.',
    'BOSS Roland H8/336 HD6433368 H8/338 Hitachi mask ROM microcontroller FP-80A best-effort'))
vendored_footprint(os.path.join(BEST_EFFORT, 'R00671467', 'QFP-80_14x14mm_P0.65mm_FP-80A_R00671467.kicad_mod'),
                   'QFP-80_14x14mm_P0.65mm_FP-80A_R00671467',
                   'Hitachi FP-80A 80-pin QFP (14 x 14 mm body, 0.65 mm pitch, 17.2 mm lead span, 2.7 mm body, 3.05 mm max), '
                   'H8/336 as BOSS R00671467: KiCad standard PQFP-80_14x14mm_P0.65mm pads, which fit FP-80A (H8/338 series '
                   'manual, Figure E.3). 3D: our 2.7 mm body printed BOSS / R00671467 / 6433368L07F / 5A1 JAPAN.',
                   'QFP FP-80A Hitachi H8/336 HD6433368 BOSS R00671467', MODEL + 'QFP-80_14x14mm_FP-80A_R00671467.wrl')

# --- Sanyo LC7886M (IC3, IC11): 18/16-bit 2-channel audio A/D converter, 24-pin MFP -----------------------------------
# Pin assignment and functions from the Sanyo data sheet EN 3510A pages 3-4. Package 3155M24VL (MFP-24) page 1: body
# 15.8 x 8.4 mm, 12.0 mm over the lead tips with 0.9 mm feet (10.2 mm between the heels), 1.27 mm pitch, 0.4 mm leads,
# 2.2 mm body on a 0.1 mm standoff, 2.5 mm max. No stock KiCad footprint has this 8.4 mm body.
so_footprint('SOP-24_8.4x15.8mm_P1.27mm', 24, 8.4, 15.8, 5.55, 1.9, 0.6, 1.27,
             'SOP-24, 8.4 x 15.8 mm body, 12.0 mm lead span, 1.27 mm pitch, 2.5 mm max (Sanyo MFP-24 3155M24VL as on the '
             'LC7886M). From the Sanyo package drawing.', 'SOP SOP24 MFP24 Sanyo LC7886M', 'SOP-24_8.4x15.8mm')
symbols.append(box_symbol(
    'LC7886M', 'U',
    [('3', 'AVDD', 'power_in'), ('6', 'AVDD', 'power_in'), ('12', 'DVDD', 'power_in'), None,
     ('1', 'ADIN1', 'input'), ('23', 'ADIN2', 'input'), None, ('2', 'VH', 'input'), ('22', 'VL', 'input'), None,
     ('7', 'FORM', 'input'), ('8', 'IFDA', 'input'), ('9', 'LRCK', 'input'), ('10', 'BCLK', 'input'), None,
     ('19', 'AGND', 'power_in'), ('24', 'AGND', 'power_in'), ('13', 'DGND', 'power_in')],
    [None, None, None, None, ('11', 'ADDATA', 'output'), None, ('4', 'VR1', 'output'), ('21', 'VR2', 'output'), None,
     ('15', 'TEST1', 'input'), ('16', 'TEST2', 'input'), ('5', 'TEST3', 'passive'), ('17', 'TEST4', 'passive'),
     ('20', 'TEST5', 'passive'), ('18', 'TEST6', 'input'), ('14', 'TSTOUT', 'bidirectional')],
    f'{LIBNAME}:SOP-24_8.4x15.8mm_P1.27mm', 'https://www.datasheetarchive.com/?q=LC7886M',
    'Sanyo LC7886M 18/16-bit 2-channel audio A/D converter: two charge-redistribution successive-approximation converters '
    'with on-chip sample-and-hold and self-calibration, in-phase sampling, up to 96 kHz, single 5 V; serial MSB-first two\'s '
    'complement output on ADDATA, BCLK = 64 x LRCK. FORM picks the LRCK level for channel 1, IFDA high = 18-bit, low = '
    '16-bit; VR1/VR2 = (VH + VL)/2 reference outputs. TEST3 and TEST5 go to AGND, TEST1/2/4/6 and TSTOUT to DGND. 24-pin '
    'MFP (3155M24VL, 15.8 x 8.4 mm). A/D converter (IC3, IC11) of the Sega Super Prologue 21 DSP board.',
    'ADC audio 18-bit 16-bit LC7886 Sanyo', 'SOP*8.4x15.8mm*'))

# --- NEC uPD6376GS (IC6, IC14, inferred; IC37/IC44 on the Roland 02-SE): 16-bit 2-channel audio DAC, 16-pin SOP 300 mil --
# Pin configuration and functions from the NEC data sheet S12799EJ6V0DS00 (6th edition, 2002) pages 3-4; package
# P16GM-50-300B-6 page 15: 10.2 x 5.6 mm, 7.7 mm span, 1.27 pitch, the same body as the uPD63200GS (stock SOIC-16W fits).
symbols.append(box_symbol(
    'uPD6376GS', 'U',
    [('4', 'D.VDD', 'power_in'), ('7', 'A.VDD', 'power_in'), ('8', 'A.VDD', 'power_in'), None,
     ('16', 'CLK', 'input'), ('15', 'SI/LSI', 'input'), ('14', 'LRSEL/RSI', 'input'), ('13', 'LRCK/WDCK', 'input'), None,
     ('1', '4/8fs_SEL', 'input'), None, ('2', 'D.GND', 'power_in'), ('5', 'A.GND', 'power_in'), ('12', 'A.GND', 'power_in')],
    [None, None, None, None, ('11', 'L.OUT', 'output'), ('10', 'L.REF', 'passive'), None, ('6', 'R.OUT', 'output'),
     ('9', 'R.REF', 'passive'), None, None, ('3', 'NC', 'no_connect')],
    'Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm', 'https://www.datasheetarchive.com/?q=uPD6376',
    'NEC uPD6376GS 16-bit 2-channel audio D/A converter: resistor-string DACs with zero-point offset and on-chip output '
    'op-amps, L-R in-phase output, up to 8 fs (2 ch x 400 kHz), single 5 V; pin-compatible with the uPD6372 when pin 1 is '
    'low. Pin 1 low/open (100k pull-down): time-division L/R data on SI with LRCK and LRSEL; high: L on LSI, R on RSI, '
    'WDCK word clock. 16-pin SOP 300 mil (P16GM-50-300B-6: 10.2 x 5.6 mm, 7.7 mm span, SOIC-16W_5.3x10.2mm fits). Probable '
    'D/A (IC6, IC14) of the Sega Super Prologue 21 DSP board; uPD6376 read on the Roland 02-SE board.',
    'DAC audio 16-bit uPD6376 NEC', 'SOIC*16W*5.3x10.2mm*'))

# --- Sharp LH64256BK-70 (IC5, IC13): 256K x 4 DRAM, the same part as the MN41C4256ASJ in the same 26/20 SOJ ------------
# Sharp data sheet (LH64256B, SOJ026-P-0300, Figure 2) numbers the SOJ by its 26 positions: 1-5, 9-13, 14-18, 22-26.
# The leads carry the MN41C4256ASJ's functions in the same places, so this is a derived symbol on the 20-numbered footprint.
symbols.append(derived_symbol(
    next(s for s in symbols if s.startswith('(symbol "MN41C4256ASJ"')), 'LH64256BK-70',
    'https://www.datasheetarchive.com/?q=LH64256BK-70',
    'Sharp LH64256BK-70 CMOS DRAM, 262,144 x 4 bit, 70 ns, fast page mode, 512 refresh cycles / 8 ms, 5 V; 26-pin '
    '300 mil SOJ (SOJ026-P-0300) with 20 leads, the same part and package as the Panasonic MN41C4256ASJ. Pin numbers '
    'here count the 20 leads (1-20, as the footprint); Sharp counts all 26 positions: Sharp 1-5 = 1-5, 9-13 = 6-10, '
    '14-18 = 11-15, 22-26 = 16-20. DRAM (IC5, IC13) of the Sega Super Prologue 21 DSP board, one per MB87837.',
    'DRAM 256Kx4 1Mbit fast page LH64256 Sharp SOJ'))


# ======================================================= Sega Super Prologue 21 sound module board (Roland 01-SE, SC-88 core)
# Sources: our best-effort packs for the two Roland custom chips (written by make_01se_custom_ds.py in the TechDocs
# 01-SE research tools from the Roland SC-88 service notes; regenerate there, do not edit lib/best-effort/). 3D bodies
# built by tools/build_models.py with the markings read on the board photo.

# --- EIAJ 300 mil SOP-20, 5.3 mm body (01-SE IC12, the audio D/A: an unmarked brown SOP-20) ----------------------------
# Photo survey of the 01-SE board: lead tips about 8.3 mm apart, 1.27 mm pitch, so the 5.3 mm EIAJ body rather than the
# 7.5 mm JEDEC SOIC (10.3 mm span). Body 5.3 x 12.6 x 1.8 mm are typical EIAJ values, not measured. The pads are those
# of SOP-14_5.3x10.3mm (centres +/-3.5, 1.9 long), which take lead spans from about 7.6 to 8.4 mm.
so_footprint('SOP-20_5.3x12.6mm_P1.27mm', 20, 5.3, 12.6, 3.5, 1.9, 0.6, 1.27,
             'SOP-20, 5.3 x 12.6 mm body (EIAJ 300 mil), 1.27 mm pitch; pads for 7.6-8.4 mm lead spans. Pitch and span '
             'from a board photo (the Sega Super Prologue 21 01-SE audio D/A, IC12), body typical EIAJ, not measured.',
             'SOP SOP20 EIAJ 300mil', 'SOP-20_5.3x12.6mm')

# --- 4-resistor gull-wing chip network, 8 leads (01-SE RA1-RA6) ---------------------------------------------------------
# Photo survey of the 01-SE board (rectified photo, about +/-0.7 %): body about 1.9 x 6.1 mm, 4 convex gull-wing leads a
# side at about 1.3 mm (1.27 taken), about 5.0 mm tip to tip, lands centred 4.0-4.1 mm apart. Maker not identified, so
# ESTIMATED throughout. Pads centred +/-2.05 mm, 1.4 x 0.7 mm (1.35-2.75 mm: the lead feet with margin both ways).
# Symbol: stock Device:R_Pack04 (isolated elements 1-8, 2-7, 3-6, 4-5).
so_footprint('R_Array_GullWing_4x_1.9x6.1mm_P1.27mm', 8, 1.9, 6.1, 2.05, 1.4, 0.7, 1.27,
             'Chip resistor network, 4 elements, 8 convex gull-wing leads at 1.27 mm, body 1.9 x 6.1 mm, 5.0 mm lead span. '
             'ESTIMATED from a board photo (Sega Super Prologue 21 01-SE RA1-RA6); maker not identified. Use with '
             'Device:R_Pack04.', 'resistor network array gull-wing SOP-8 estimated', 'R_Array_GullWing_4x_1.9x6.1mm')

# --- quad flat footprints ----------------------------------------------------------------------------------------------
def qfp_footprint(name, n_lr, n_tb, pitch, body_x, body_y, pad_cx, pad_cy, pad_l, pad_w, descr, tags, model_name):
    """Quad flat package in KiCad's numbering: pins 1..n_lr down the left side (pin 1 at the top), then along the bottom
    left to right, up the right side and back along the top. Pad centres at +/-pad_cx (left/right rows) and +/-pad_cy
    (top/bottom rows), pad_l x pad_w across the rows."""
    run = lambda n: [(i - (n - 1) / 2) * pitch for i in range(n)]
    items, num = [], 1
    for side in ('L', 'B', 'R', 'T'):
        if side in 'LR':
            for y in (run(n_lr) if side == 'L' else run(n_lr)[::-1]):
                items.append(pad_smd(num, -pad_cx if side == 'L' else pad_cx, y, pad_l, pad_w)); num += 1
        else:
            for x in (run(n_tb) if side == 'B' else run(n_tb)[::-1]):
                items.append(pad_smd(num, x, pad_cy if side == 'B' else -pad_cy, pad_w, pad_l)); num += 1
    hx, hy, ch = body_x / 2, body_y / 2, 1.0
    items.append(f'(fp_poly (pts (xy {f(-hx + ch)} {f(-hy)}) (xy {f(hx)} {f(-hy)}) (xy {f(hx)} {f(hy)}) (xy {f(-hx)} {f(hy)})'
                 f' (xy {f(-hx)} {f(-hy + ch)})) (stroke (width 0.1) (type default)) (fill no) (layer "F.Fab") (uuid "{U()}"))')
    sx, sy = hx + 0.11, hy + 0.11
    ex, ey = run(n_tb)[-1] + pad_w / 2 + 0.3, run(n_lr)[-1] + pad_w / 2 + 0.3      # where the pad rows begin
    for cx in (-1, 1):
        for cy in (-1, 1):
            items.append(fp_line(cx * sx, cy * sy, cx * ex, cy * sy, 'F.SilkS'))
            items.append(fp_line(cx * sx, cy * sy, cx * sx, cy * ey, 'F.SilkS'))
    items.append(fp_line(-(pad_cx + pad_l / 2 + 0.3), run(n_lr)[0] - pad_w / 2, -(pad_cx + pad_l / 2 + 0.3),
                         run(n_lr)[0] + pad_w / 2, 'F.SilkS', 0.3))                  # pin 1
    cx, cy = pad_cx + pad_l / 2 + 0.25, pad_cy + pad_l / 2 + 0.25
    items.append(fp_rect(-cx, -cy, cx, cy, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + model_name + '.wrl'))
    write_fp(name, footprint(name, descr, tags, 'smd', items, -(cy + 0.8), cy + 0.8))


# --- Hitachi H8/510 (HD6415108F10, 01-SE IC15; SC-88 main CPU): 112-pin QFP FP-112 ------------------------------------
# Pin arrangement from the Hitachi H8/510 Hardware Manual, Figure 1-2 and Table 1-2 (datasheetarchive copy); VCC 55, 88,
# 108 and VSS 3, 20, 37, 46, 64, 81, 97, 100 agree with the Roland SC-88 service notes. Names give the port first, as for
# the H8/3040; pins 4-11 are D0-D7 in modes 2/4 and P10-P17 in modes 1/3, pins 38-45 A16-A23 in modes 3/4 and P20-P27 in
# modes 1/2. NMI is not overlined (its edge is programmable). The H8/510 has no on-chip ROM (expanded modes only).
# FP-112 (Figure F-1): 20 x 20 mm body, 23.2 +/-0.3 mm over the leads, 0.65 mm pitch, 0.30 mm leads, 0.8 +/-0.3 mm foot,
# 2.70 mm body on 0.1 mm, 3.05 mm max. KiCad's PQFP-112_20x20mm pads end at 11.5 mm, inside the 11.6 mm lead tips, so the
# footprint uses the EIAJ land of KiCad's PQFP-80_14x14mm (FP-80A, the same lead form) moved out for the 20 mm body:
# pads 1.75 x 0.4 centred +/-11.125 mm.
qfp_footprint('QFP-112_20x20mm_P0.65mm_Hitachi_FP-112', 28, 28, 0.65, 20.0, 20.0, 11.125, 11.125, 1.75, 0.4,
              'Hitachi FP-112 112-pin QFP: 20 x 20 mm body, 0.65 mm pitch, 23.2 mm lead span, 2.70 mm body, 3.05 mm max '
              '(H8/510 hardware manual, Figure F-1). EIAJ land as KiCad PQFP-80_14x14mm, centred +/-11.125 mm. 3D: the '
              'H8/510 as marked on the Sega Super Prologue 21 01-SE board.',
              'QFP QFP-112 FP-112 Hitachi H8/510 H8/500', 'QFP-112_20x20mm_Hitachi_FP-112_H8-510')
_h5 = lambda num, name, t='bidirectional': (str(num), name, t)
h5_left = ([_h5(1, '~{RES}'), _h5(2, 'NMI', 'input'), _h5(112, '~{STBY}', 'input'), None,
            _h5(109, 'MD0', 'input'), _h5(110, 'MD1', 'input'), _h5(111, 'MD2', 'input'), None,
            _h5(98, 'EXTAL', 'input'), _h5(99, 'XTAL', 'passive'), _h5(101, 'ø', 'output'), _h5(102, 'E', 'output'), None]
           + [_h5(4 + i, f'P1{i}/D{i}') for i in range(8)] + [_h5(12 + i, f'D{8 + i}') for i in range(8)] + [None]
           + [_h5(21 + i, f'A{i}', 'output') for i in range(16)] + [_h5(38 + i, f'P2{i}/A{16 + i}') for i in range(8)] + [None]
           + [_h5(103, '~{AS}', 'output'), _h5(104, '~{RD}', 'output'), _h5(105, '~{HWR}', 'output'),
              _h5(106, '~{LWR}', 'output'), _h5(107, '~{RFSH}', 'output'),
              _h5(47, 'P30/~{WAIT}'), _h5(48, 'P31/~{BACK}'), _h5(49, 'P32/~{BREQ}')])
h5_right = ([_h5(55, 'VCC', 'power_in'), _h5(88, 'VCC', 'power_in'), _h5(108, 'VCC', 'power_in'), _h5(87, 'AVCC', 'power_in'), None]
            + [_h5(n, 'VSS', 'power_in') for n in (3, 20, 37, 46, 64, 81, 97, 100)] + [_h5(82, 'AVSS', 'power_in'), None]
            + [_h5(50 + i, f'P3{3 + i}') for i in range(5)] + [None]
            + [_h5(56 + i, n) for i, n in enumerate(['P40/~{ADTRG}', 'P41/TMCI', 'P42/TMRI', 'P43/TMO', 'P44/FTI1',
                                                     'P45/FTCI1', 'P46/FTI2', 'P47/FTCI2'])] + [None]
            + [_h5(65 + i, n) for i, n in enumerate(['P50/FTOA1', 'P51/FTOB1', 'P52/FTOA2', 'P53/FTOB2', 'P54', 'P55',
                                                     'P56', 'P57'])] + [None]
            + [_h5(73 + i, f'P6{i}') for i in range(8)] + [None]
            + [_h5(83 + i, f'P7{i}/AN{i}', 'input') for i in range(4)] + [None]
            + [_h5(89 + i, n) for i, n in enumerate(['P80/~{IRQ0}', 'P81/~{IRQ1}', 'P82/SCK1/~{IRQ2}', 'P83/SCK2/~{IRQ3}',
                                                     'P84/RXD1', 'P85/TXD1', 'P86/RXD2', 'P87/TXD2'])])
assert sorted(int(p[0]) for p in h5_left + h5_right if p) == list(range(1, 113))
symbols.append(box_symbol(
    'HD6415108F', 'U', h5_left, h5_right, f'{LIBNAME}:QFP-112_20x20mm_P0.65mm_Hitachi_FP-112',
    'https://www.datasheetarchive.com/datasheet/746c000145c9fffd',
    'Hitachi H8/510 16-bit microcontroller (HD6415108F: H8/500 CPU, 1 KB RAM, no on-chip ROM, expanded modes 1-4, '
    '10 MHz for -10), 112-pin QFP FP-112 (20 x 20 mm, 0.65 mm pitch). Pin names give the port and its bus or peripheral '
    'function; MD2-0 select the mode (8- or 16-bit data bus, 64 KB or 16 MB address space). Host CPU (IC15) of the Sega '
    'Super Prologue 21 sound module board 01-SE and of the Roland SC-88.',
    'H8 H8/510 H8/500 HD6415108 Hitachi microcontroller QFP-112 SC-88', 'QFP*20x20mm*P0.65mm*'))

# --- NEC uPD23C16000 16 Mbit mask ROM in the 44-pin SOP (01-SE IC4, IC6, IC7, IC8, marked D23C16000JGX) ------------------
# Pin configuration from the NEC uPD23C16000W data sheet M10447EJ3V1DS00 (5 V, 120 ns) page 2, identical in the
# uPD23C16000L data sheet M12525EJ3V0DS00 page 3; no data sheet for the J version on the boards was found, so its
# pin-out is taken to be the same (every SOP-44 sheet in the family agrees). Package P44GX-50-600A-3: body 27.83 x 13.24
# mm, 16.04 mm over the leads, 1.27 pitch, 0.42 leads, 0.8 mm foot, 2.7 mm body on 0.15 mm, 3.0 mm max. KiCad's
# SOP-44_13.3x28.2mm pads (+/-7.575, 1.85 x 0.6) fit it; that stock footprint names a 3D model KiCad does not ship, so
# this one carries ours.
so_footprint('SOP-44_13.2x27.8mm_P1.27mm', 44, 13.24, 27.83, 7.575, 1.85, 0.6, 1.27,
             'SOP-44, 600 mil: 13.24 x 27.83 mm body, 16.04 mm lead span, 1.27 mm pitch, 3.0 mm max (NEC P44GX-50-600A-3, '
             'uPD23C16000 mask ROMs). Pads as KiCad SOP-44_13.3x28.2mm. From the NEC package drawing.',
             'SOP SOP44 600mil NEC P44GX mask ROM uPD23C16000', 'SOP-44_13.2x27.8mm')
symbols.append(box_symbol(
    'uPD23C16000GX', 'U',
    [_h5(n, f'A{i}', 'input') for i, n in enumerate((11, 10, 9, 8, 7, 6, 5, 4, 42, 41, 40, 39, 38, 37, 36, 35, 34, 3, 2, 43))]
    + [None, _h5(12, '~{CE}', 'input'), _h5(14, '~{OE}/OE/DC', 'input'), _h5(33, 'WORD/~{BYTE}', 'input')],
    [_h5(23, 'VCC', 'power_in'), None]
    + [_h5(n, f'O{i}', 'tri_state') for i, n in enumerate((15, 17, 19, 21, 24, 26, 28, 30, 16, 18, 20, 22, 25, 27, 29))]
    + [_h5(31, 'O15/A-1'), None, _h5(1, 'NC', 'no_connect'), _h5(44, 'NC', 'no_connect'), None,
       _h5(13, 'GND', 'power_in'), _h5(32, 'GND', 'power_in')],
    f'{LIBNAME}:SOP-44_13.2x27.8mm_P1.27mm', 'https://www.datasheetarchive.com/datasheet/af7f800da8403fe4',
    'NEC uPD23C16000 16 Mbit mask ROM, 2M x 8 or 1M x 16 (WORD/~BYTE high = word mode; in byte mode pin 31 is the '
    'lowest address A-1 and O8-O14 float), 44-pin SOP 600 mil (P44GX-50-600A-3, GX suffix). Pin 14 is a mask option: '
    '~OE, OE or don\'t care, set per ROM code. Pin-out from the uPD23C16000W (5 V, 120 ns) and uPD23C16000L data '
    'sheets; the D23C16000JGX parts on Roland boards are taken to be the same. Wave ROMs (IC4, IC6, IC7, IC8) of the '
    'Sega Super Prologue 21 01-SE board; -235 to -238 in the Roland SC-88.',
    'mask ROM 16Mbit uPD23C16000 NEC SOP-44 wave ROM SC-88', 'SOP*44*'))

# --- SOP-32, 525 mil (SP21 GU-2902 I/O unit SRAMs: Samsung KM681000BLG IC453/454, Toshiba TC518129CFWL IC456/457) ---------
# KiCad's SOP-32_11.305x20.495mm_P1.27mm pads (+/-6.55, 2.05 x 0.6; ISSI 525 mil SOP), whose stock 3D model is not
# shipped; this one carries ours. Body 11.3 x 20.5 mm, about 14.1 mm over the leads, 2.6 mm on 0.1 mm: typical 525 mil
# SOP values (no maker drawing of these two parts was used). Marked variants after the board photo.
so_footprint('SOP-32_11.3x20.5mm_P1.27mm', 32, 11.305, 20.495, 6.55, 2.05, 0.6, 1.27,
             'SOP-32, 525 mil: 11.3 x 20.5 mm body, about 14.1 mm lead span, 1.27 mm pitch (128K x 8 SRAMs such as Samsung '
             'KM681000BLG, Toshiba TC518129CFWL). Pads as KiCad SOP-32_11.305x20.495mm; body typical, not from a drawing.',
             'SOP SOP32 525mil SRAM KM681000 TC518129', 'SOP-32_11.3x20.5mm')

# --- Fujitsu MB89371A(H) dual USART, 48-pin QFP (SP21 GU-2902 I/O unit IC423) -------------------------------------------
# Pin table from the "MB89371APF" IC sheet (an equipment maker's sheet, IL00D, pp.1-2; datasheetarchive DSAZSAA000951);
# its I/O column marks pin 23 DSR2 as an output and 37 DTR1 as an input, contradicting its own signal list (DSRn inputs,
# DTRn outputs), which is used here. Active levels are not given (the 8251 equivalents of W, R, CSn, DTRn, RTSn, DSRn,
# CTSn are active low). Package: no source names it; Fujitsu FPT-48P-M16 (12 x 12 mm, 0.8 mm, 17.2 mm span, 1.8 mm feet,
# drawing F48026S-1C-1) matches the board (12 x 12 mm body, feet reaching about 2.5 mm past it) and is used. Pads for those
# long feet (6.8-8.6 mm from the centre): 3.0 x 0.5 mm centred 7.9 mm out.
qfp_footprint('QFP-48_12x12mm_P0.8mm_MB89371A', 12, 12, 0.8, 12.0, 12.0, 7.9, 7.9, 3.0, 0.5,
              '48-pin QFP, 12 x 12 mm body, 0.8 mm pitch, 17.2 mm lead span with 1.8 mm feet (Fujitsu FPT-48P-M16, drawing '
              'F48026S-1C-1, taken as the MB89371A(H) package: it matches the board, no source names it). 3D: the MB89371AH '
              'as marked on the Sega Super Prologue 21 I/O unit.', 'QFP QFP-48 Fujitsu FPT-48P-M16 MB89371', 'QFP-48_12x12mm_MB89371AH')
_m = lambda num, name, t: (str(num), name, t)
symbols.append(box_symbol(
    'MB89371A', 'U',
    [_m(40, 'VDD', 'power_in'), None] + [_m(n, f'DB{i}', 'bidirectional') for i, n in enumerate((41, 42, 44, 45, 1, 2, 3, 4))]
    + [None, _m(7, 'CS1', 'input'), _m(12, 'CS2', 'input'), _m(9, 'R', 'input'), _m(6, 'W', 'input'), _m(8, 'RSLCT0', 'input'),
       _m(11, 'RSLCT1', 'input'), _m(34, 'RST', 'input'), _m(33, 'CLOCK', 'input'), None,
       _m(14, 'NC', 'no_connect'), _m(24, 'NC', 'no_connect'), _m(38, 'NC', 'no_connect'), _m(48, 'NC', 'no_connect'),
       _m(19, 'OPEN', 'no_connect'), _m(43, 'OPEN', 'no_connect'), None, _m(47, 'GND', 'power_in')],
    [_m(46, 'RCVDT1', 'input'), _m(32, 'TRNDT1', 'output'), _m(39, 'RCVCLK1', 'input'), _m(5, 'TRNCLK1', 'input'),
     _m(10, 'RCVRDY1', 'output'), _m(28, 'TRNRDY1', 'output'), _m(31, 'TRNEMP1/ST1-1', 'output'), _m(29, 'SYNC/BRK1', 'bidirectional'),
     _m(36, 'RTS1', 'output'), _m(30, 'CTS1', 'input'), _m(37, 'DTR1', 'output'), _m(35, 'DSR1', 'input'), None,
     _m(13, 'RCVDT2', 'input'), _m(22, 'TRNDT2', 'output'), _m(27, 'RCVCLK2', 'input'), _m(15, 'TRNCLK2', 'input'),
     _m(16, 'RCVRDY2', 'output'), _m(17, 'TRNRDY2', 'output'), _m(21, 'TRNEMP2/ST1-2', 'output'), _m(18, 'SYNC/BRK2', 'bidirectional'),
     _m(25, 'RTS2', 'output'), _m(20, 'CTS2', 'input'), _m(26, 'DTR2', 'output'), _m(23, 'DSR2', 'input')],
    f'{LIBNAME}:QFP-48_12x12mm_P0.8mm_MB89371A',
    'https://datasheet.datasheetarchive.com/originals/library/Datasheets-ZSAA1/DSAZSAA000951.pdf',
    'Fujitsu MB89371A / MB89371AH CMOS dual serial transmitter/receiver: two 8251A-compatible USART channels, each with '
    'its own baud-rate generator (CLOCK 4.9152 MHz reference), up to 240 kbaud, 5 V; 48-pin QFP (also a 42-pin DIP). Pin '
    'names as the MB89371APF IC sheet prints them; active levels not given there (the 8251 equivalents of W, R, CSn, '
    'RTSn, DTRn, CTSn, DSRn are active low). NC pins are free; OPEN pins must never be connected. Serial controller '
    '(IC423) of the Sega Super Prologue 21 I/O unit GU-2902.',
    'USART dual serial 8251 MB89371 Fujitsu', 'QFP*12x12mm*P0.8mm*'))

# --- Roland XP tone generator (15239239), Fujitsu MBCS30109B, 160-pin QFP 28 x 28 (our best-effort pack) ----------------
symbols.append(vendored_symbol(
    os.path.join(BEST_EFFORT, 'MBCS30109', 'MBCS30109.kicad_sym'), 'MBCS30109', 'MBCS30109',
    f'{LIBNAME}:QFP-160_28x28mm_P0.65mm_MBCS30109', DS_LOCAL + 'MBCS30109_best-effort-datasheet_public.pdf',
    'Roland XP (15239239) PCM tone generator with reverb/chorus, Fujitsu MBCS30109(B); 160-pin QFP, 0.65 mm pitch. '
    'BEST-EFFORT, unofficial: pin names from the Roland SC-88 service notes (p13), with the wave-address and CD1/CD7 '
    'pins settled by the Roland G-800 service notes (Jul 1995, p15); all 160 KNOWN. Host bus CA0-13/CD0-15, wave ROM bus '
    'WA0-23/WD0-15 with /WCS0-7, effect DRAM EA0-8/ED0-7, serial audio ports A-D, CK 24.576 MHz. Unit A signals, unit B '
    'power. Fujitsu MB87B105PF (Roland R00677245) is the Roland-listed alternative with the same pins. Roland SC-88 '
    '(IC15), G-800 (IC11) and the Sega Super Prologue 21 sound module board 01-SE (IC3).',
    'Roland XP MBCS30109 Fujitsu tone generator Sound Canvas SC-88 custom best-effort'))
vendored_footprint(os.path.join(BEST_EFFORT, 'MBCS30109', 'QFP_MBCS30109.kicad_mod'),
                   'QFP-160_28x28mm_P0.65mm_MBCS30109',
                   'Roland XP / Fujitsu MBCS30109 160-pin QFP, BEST-EFFORT: KiCad standard PQFP-160_28x28mm_P0.65mm pads; '
                   '28 x 28 mm body INFERRED (about 26 mm on a perspective photo), 0.65 mm pitch and 40 leads a side from the '
                   'photo. 3D: our body printed Roland / R15239239 / MBCS30109B / 9443 E50, 3.2 mm thick (assumed).',
                   'QFP Roland XP MBCS30109 SC-88 best-effort', MODEL + 'QFP-160_28x28mm_MBCS30109.wrl')

# --- Roland XP R00677245 'RHR-2342' = Fujitsu MB87B105PF (Roland 02-SE IC5), 160-pin QFP -----------------------------
# Our best-effort pack from make_02se_custom_ds.py (02-SE research). The Roland G-800 service notes (Jul 1995) draw IC11
# as one 'XP-CHIP' symbol labelled MBCS30109B R15239239 / MB87B105PF R00677245 (p15) and list '00677245 I.C. MB87B105PF
# (or MBCS30109B)' (p26): a pin-compatible second source of the XP, so the XP's pin map, same land and package.
symbols.append(vendored_symbol(
    os.path.join(BEST_EFFORT, 'R00677245', 'R00677245.kicad_sym'), 'R00677245', 'R00677245',
    f'{LIBNAME}:QFP-160_28x28mm_P0.65mm_R00677245', DS_LOCAL + 'R00677245_best-effort-datasheet_public.pdf',
    'Roland R00677245 "RHR-2342" = Fujitsu MB87B105PF, the Roland-listed alternative to the XP MBCS30109B (Roland G-800 '
    'service notes, Jul 1995: one XP-CHIP symbol for both, parts list "MB87B105PF (or MBCS30109B)"); XP pinout, all 160 '
    'pins KNOWN. 160-pin QFP, 0.65 mm pitch. Unit A signals, unit B power. Tone generator (IC5) of the Roland 02-SE sound '
    'module board in the Sega Super Prologue 21 SKC-1000C; also in the Roland SC-88VL. "RHR-2342" is a fixed device code '
    '(the same on both), meaning undocumented.',
    'Roland R00677245 RHR-2342 MB87B105PF Fujitsu XP tone generator Sound Canvas 02-SE best-effort'))
vendored_footprint(os.path.join(BEST_EFFORT, 'R00677245', 'QFP_R00677245.kicad_mod'),
                   'QFP-160_28x28mm_P0.65mm_R00677245',
                   'Roland R00677245 (RHR-2342) 160-pin QFP, BEST-EFFORT: KiCad standard PQFP-160_28x28mm_P0.65mm pads, the '
                   'same land as the XP (MBCS30109); 28 x 28 mm body INFERRED, lead tips about 31.2 mm apart on the board '
                   'photo. 3D: our body printed Roland / R00677245 / RHR-2342 / 9531 Z54, 3.2 mm thick (assumed).',
                   'QFP Roland R00677245 RHR-2342 02-SE best-effort', MODEL + 'QFP-160_28x28mm_R00677245.wrl')

# --- Roland gate array (00349690), NEC uPD65622GF-138-3B9, 80-pin QFP 14 x 20 (our best-effort pack) --------------------
symbols.append(vendored_symbol(
    os.path.join(BEST_EFFORT, 'uPD65622GF-138', 'uPD65622GF-138.kicad_sym'), 'uPD65622GF-138', 'uPD65622GF-138',
    f'{LIBNAME}:QFP-80_14x20mm_P0.8mm_uPD65622GF-138', DS_LOCAL + 'uPD65622GF-138_best-effort-datasheet_public.pdf',
    'Roland custom gate array (00349690), NEC uPD65622GF-138-3B9: SC-88 bus glue (chip selects /CS0-7, interrupt merge, '
    'LCD/LED/switch scan); 80-pin QFP 14 x 20 mm, 0.8 mm pitch (NEC P80GF-80-3B9). BEST-EFFORT, unofficial: pin names from '
    'the Roland SC-88 service notes (p13), types INFERRED. Unit A signals, unit B power. Roland SC-88 (IC27), SC-88Pro (IC2) '
    'and the Sega Super Prologue 21 sound module board 01-SE (IC9, INFERRED from a faint marking).',
    'Roland gate array uPD65622 NEC Sound Canvas SC-88 custom best-effort'))
vendored_footprint(os.path.join(BEST_EFFORT, 'uPD65622GF-138', 'QFP_uPD65622GF-138.kicad_mod'),
                   'QFP-80_14x20mm_P0.8mm_uPD65622GF-138',
                   'Roland gate array / NEC uPD65622GF-138-3B9 80-pin QFP: KiCad standard PQFP-80_14x20mm_P0.8mm pads, which '
                   'fit NEC P80GF-80-3B9 (14 x 20 mm body, 23.6 x 17.6 mm over the leads, 0.8 mm foot, 2.7 mm body, 3.0 mm max; '
                   'NEC uPD75P308 manual). 3D: our body printed Roland / R00349690 / D65622GF138.',
                   'QFP NEC GF-3B9 uPD65622 Roland gate array SC-88 best-effort', MODEL + 'QFP-80_14x20mm_uPD65622GF-138.wrl')


# --- Kycon STX-3120-3B 3.5 mm stereo jack (Adafruit 1699 "breadboard-friendly") -----
# Kycon STX-3120 drawing: body 12.0 wide x 10.0 tall, 14.1 deep including a 3.5 mm bezel (dia 6.8, hole 3.6 at 6.5
# above the PCB); pins 1.0 x 0.5 mm: pin 1 (sleeve) centred, 3.0 mm behind the bezel; pins 2 (tip) and 5 (ring)
# 5.0 mm further back at +/-5.0 mm. The 3B variant omits the switch pins 3/4 of the 5B.
jack_left = [('1', 'S', 'passive'), ('2', 'T', 'passive'), ('5', 'R', 'passive')]
symbols.append(box_symbol(
    'AudioJack_3.5mm_STX-3120-3B', 'J', jack_left, [],
    f'{LIBNAME}:Jack_3.5mm_Kycon_STX-3120-3B_Horizontal', 'https://cdn-shop.adafruit.com/product-files/1699/STX3120.pdf',
    'Kycon STX-3120-3B 3.5 mm stereo jack, all-plastic PCB mount, right-angle (Adafruit 1699): pin 1 sleeve, '
    'pin 2 tip (left), pin 5 ring (right); spring contacts, no switches. 12 x 14.1 x 10 mm.',
    'audio jack 3.5mm stereo kycon stx-3120', 'Jack*3.5mm*STX*'))
items = [pad_tht(1, 0, 0, 1.8, 1.1, 'rect'), pad_tht(2, -5.0, 5.0, 1.8, 1.1), pad_tht(5, 5.0, 5.0, 1.8, 1.1)]
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-6.0, -3.0, 6.0, 7.6, layer, w))                         # body (y = 0 at pin 1)
    items.append(fp_rect(-3.4, -6.5, 3.4, -3.0, layer, w))                        # bezel, normally past the board edge
items.append(fp_rect(-6.3, -6.8, 6.3, 7.9, 'F.CrtYd', 0.05))
items.append(fp_text('opening', 0, -8.0, 'F.Fab', 0.6, 0.1))
items.append(fp_text('1=S 2=T 5=R', 0, 2.5, 'F.Fab', 0.6, 0.1))
items.append(fp_text('${REFERENCE}', 0, 6.3, 'F.Fab', 0.7, 0.1))
items.append(model(MODEL + 'STX-3120-3B.wrl'))                                      # built by tools/build_models.py
write_fp('Jack_3.5mm_Kycon_STX-3120-3B_Horizontal', footprint(
    'Jack_3.5mm_Kycon_STX-3120-3B_Horizontal',
    'Kycon STX-3120-3B 3.5 mm stereo jack (Adafruit 1699): pin 1 (sleeve, square) at the origin, pins 2 (tip) and '
    '5 (ring) 5.0 mm behind it at +/-5.0 mm; body 12 x 10.6 mm starting 3.0 mm in front of pin 1, 6.8 mm bezel a '
    'further 3.5 mm forward (usually past the board edge). Drills 1.1 mm for the 1.0 x 0.5 mm pins. From the Kycon drawing.',
    'audio jack 3.5mm kycon stx-3120 adafruit 1699', 'through_hole', items, 9.5, -9.5))

# --- ProtoSupplies PSB-1 MCU proto board with DC input ---------------------
# Geometry lives in tools/psb1_geometry.py (shared with gen_psb1.py, which lays the board itself out).
# Four footprints: the full board as a carrier (bare, and with the DC-input kit's 3D models), the prototyping grid
# alone (used by the layout, where the headers and kit parts are real footprints), and the two header blocks.
import psb1_geometry as PG

def psb1_items(grid=True, headers=True, kit_pads=True, outline=True, copper=True, courtyard=True):
    items = []
    def ppad(num, c, r, size=1.78, drill=1.02, shape='circle'):
        x, y = PG.grid(c, r); items.append(pad_tht(num, x, y, size, drill, shape))
    def pline(layer, w, pts):
        for (c1, r1), (c2, r2) in zip(pts, pts[1:]):
            x1, y1 = PG.grid(c1, r1); x2, y2 = PG.grid(c2, r2); items.append(fp_line(x1, y1, x2, y2, layer, w))
    if grid:
        for name, c, r, square in PG.grid_pads():
            ppad(name, c, r, shape='rect' if square else 'circle')
        if copper:
            for layer, net, pts in PG.copper_runs():
                pline(layer, 1.0 if net in ('G', 'VIN') or net.startswith('V') else 0.6, pts)
            for layer, net, w, pts in PG.input_runs():
                pline(layer, w, pts)
    if headers:
        c0, r0, n = PG.HEADER_2X20
        for i in range(n):
            ppad(f'H{2*i+1}', c0 + i, r0, shape='rect' if i == 0 else 'circle'); ppad(f'H{2*i+2}', c0 + i, r0 - 1)
            ppad(f'H{2*i+1}', c0 + i, r0 + 1); ppad(f'H{2*i+2}', c0 + i, r0 + 2)
        c0, r0, n = PG.HEADER_2X10
        for i in range(n):
            ppad(f'K{2*i+1}', c0 + i, r0, shape='rect' if i == 0 else 'circle'); ppad(f'K{2*i+2}', c0 + i + 0.5, r0 - 1)
            ppad(f'K{2*i+1}', c0 + i, r0 + 2); ppad(f'K{2*i+2}', c0 + i + 0.5, r0 + 1)
        if copper:
            for layer, net, pts in PG.header_links():
                pline(layer, 0.3, pts)
        for c, lbl, r in ((2, '1', 1), (2, '2', 0), (23.2, '39', 1), (23.2, '40', 0)):
            x, y = PG.grid(c, r); items.append(fp_text(lbl, x, y, 'F.SilkS', 0.7, 0.1))
        x, y = PG.grid(3, 0); items.append(fp_rect(x - 1.27, y - 1.27, x + 19 * PG.P + 1.27, y + PG.P + 1.27, 'F.SilkS'))
        x, y = PG.grid(25, 0); items.append(fp_rect(x - 1.27, y - 1.27, x + 9.5 * PG.P + 1.27, y + PG.P + 1.27, 'F.SilkS'))
    if kit_pads:
        for c, r in ((9, 26), (10, 26)):
            ppad(PG.v_net_of_col(10), c, r, shape='rect')
        for c, r in ((9, 27), (10, 27)):
            ppad('VIN', c, r, shape='rect')
        ppad('VIN', 0.75, 30.5, shape='rect'); ppad('G', 0.75, 29.5)                     # J1 JST XH: pin 1 (+) bottom
        ppad('VIN', 4.0, 30.54, shape='rect'); ppad('G', 4.0, 29.74)                      # C1 100 uF, 2 mm pitch, + bottom
        ppad('VIN', 6.0, 30.5); ppad('G', 6.0, 29.5)                                       # C2 100 nF
        ppad('VIN', 7.5, 29.0); ppad('LED', 7.5, 33.0)                                     # R1 1 k
        ppad('LED', 7.5, 35.0); ppad('G', 7.5, 36.0, shape='rect')                        # LED: anode top (fed by R1), cathode bottom
        for num, c, r, rot in (('VIN', 4.28, 33.14, 0), ('G', 4.28, 35.62, 0), ('G', 6.17, 34.28, 90)):   # DC jack (GCT DCJ200 pattern)
            x, y = PG.grid(c, r)
            items.append(f'(pad "{num}" thru_hole oval (at {f(x)} {f(y)} {rot}) (size 3.5 2.0) (drill oval 3.0 1.0)'
                         f' (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
        for txt, c, r in (('J1', 1.7, 30), ('C1', 4, 31.4), ('C2', 6, 31.4), ('R1', 7.5, 34), ('LED', 7.5, 37.1), ('P1', 1.9, 35)):
            x, y = PG.grid(c, r); items.append(fp_text(txt, x, y, 'F.SilkS', 0.7, 0.1))
        x, y = PG.grid(2.5, 32.9); items.append(fp_rect(x, y, x + 9.0, 51.0, 'F.Fab', 0.1))
    # silkscreen: bus boxes and labels, titles
    for c, (r0, r1) in PG.V_COLS.items():
        x0, y0 = PG.grid(c - 0.5, r0 - 0.5); x1, y1 = PG.grid(c + 1.5, r1 + 0.5)
        items.append(fp_rect(x0, y0, x1, y1, 'F.SilkS'))
        x, y = PG.grid(c, PG.V_BAND_ROW); items.append(fp_text('V', x, y, 'F.SilkS', 0.8, 0.12))
        x, y = PG.grid(c, r1 + 1); items.append(fp_text('V', x, y, 'F.SilkS', 0.8, 0.12))
        x, y = PG.grid(c + 1, r1 + 1); items.append(fp_text('G', x, y, 'F.SilkS', 0.8, 0.12))
    for c in PG.FEED:
        x, y = PG.grid(c - 1.5, PG.G_BAND_ROW); items.append(fp_text('G', x, y, 'F.SilkS', 0.8, 0.12))
    x0, y0 = PG.grid(-0.5, PG.G_BAND_ROW - 0.5); x1, y1 = PG.grid(37.5, PG.G_BAND_ROW + 0.5)
    items.append(fp_rect(x0, y0, x1, y1, 'F.SilkS'))
    for txt, c, r, sz in (('VIN', 10, 38, 0.7), ('G', 11, 38, 0.7), ('V', 8, 26, 0.8), ('VIN', 8, 27, 0.8), ('PSB-1', 3.5, 25.3, 1.2),
                          ('Proto Board', 3.5, 26.5, 1.2), ('Proto', 32.5, 35.3, 2.2), ('Supplies', 32.5, 37.0, 1.6)):
        x, y = PG.grid(c, r); items.append(fp_text(txt, x, y, 'F.SilkS', sz, sz * 0.15))
    if outline:
        for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
            items.append(fp_rect(-51.0, -51.0, 51.0, 51.0, layer, w))
        if courtyard:
            items.append(fp_rect(-51.25, -51.25, 51.25, 51.25, 'F.CrtYd', 0.05))
        for x in (-PG.MOUNT, PG.MOUNT):
            for y in (-PG.MOUNT, PG.MOUNT):
                items.append(pad_npth(x, y, PG.HOLE_D)); items.append(fp_circle(x, y, 3.0, 'F.Fab', 0.1))
    items.append(fp_text('${REFERENCE}', 0, 48.5, 'F.Fab'))
    return items

PSB1_DESCR = ('ProtoSupplies PSB-1 MCU proto board with DC input: 102 x 102 mm FR-4, 3.5 mm holes on a 91.44 mm square, '
              '2.54 mm grid of 1.02 mm plated holes with 1.78 mm pads. Pads are named by net: H1-H40 (2x20 header and its '
              'breakout pads), K1-K20 (staggered 2x10 header), G (ground columns, band and DC-input ground), %s, VIN (DC input, '
              '2x2 jumper bottom row, VIN column), LED (R1-LED node), a<row>..f<row> (3- or 6-hole strips, rows numbered 1-38 '
              'from the top). Copper lines reproduce the bus traces for the 3D view only; a design still needs tracks. '
              'Geometry from the vendor drawing, CAD renders and photos of the board.'
              % ('V (all V bus columns)' if PG.V_COMMON else 'V1-V7 (the seven V bus columns left to right, each with its feed pad)'))
write_fp('ProtoSupplies_PSB-1', footprint('ProtoSupplies_PSB-1', PSB1_DESCR + ' Bare board.',
         'protosupplies psb-1 protoboard proto board', 'through_hole', psb1_items(), -53, 53))
items = psb1_items()
for ref, lib, fpname, (c, r), rot, value, symlib, sym, nets in PG.KIT:
    x, y = PG.grid(c, r)
    items.append(model(f'{PG.STOCK_3D}{lib}.3dshapes/{fpname}.step', offset=(x, -y, 0), rotate=(0, 0, -rot)))
write_fp('ProtoSupplies_PSB-1_DCKit', footprint('ProtoSupplies_PSB-1_DCKit', PSB1_DESCR +
         ' With the DC-input component kit fitted (3D models of the stock KiCad parts: GCT DCJ200 jack, JST XH, caps, 1 k, LED, 2x2 header).',
         'protosupplies psb-1 protoboard proto board', 'through_hole', items, -53, 53))
write_fp('ProtoSupplies_PSB-1_Grid', footprint('ProtoSupplies_PSB-1_Grid',
         'Prototyping grid of the ProtoSupplies PSB-1 only (bus columns, bands, feed pads, strips, VIN column, silkscreen, '
         'mounting holes): the piece of projects/psb-1 that is not a real component. Use ProtoSupplies_PSB-1 as a carrier instead.',
         'protosupplies psb-1 protoboard grid', 'through_hole', psb1_items(headers=False, kit_pads=False, copper=False, courtyard=False), -53, 53))
for name, spec, descr in (('PSB-1_Header_2x20_Breakout', (True, False), '2x20 header holes of the PSB-1 with the two rows of breakout pads below (odd pins to the first row, even pins to the second); pin 1 at the origin.'),
                          ('PSB-1_Header_2x10_Staggered_Breakout', (False, True), 'Staggered 2x10 header of the PSB-1 (even pins and their breakout pads 1.27 mm to the right) with two breakout rows; pin 1 at the origin.')):
    hdr = []
    c0, r0, n = PG.HEADER_2X20 if spec[0] else PG.HEADER_2X10
    ox, oy = PG.grid(c0, r0)
    def hp(num, c, r, square=False):
        x, y = PG.grid(c, r); hdr.append(pad_tht(num, x - ox, y - oy, 1.78, 1.02, 'rect' if square else 'circle'))
    def hl(layer, w, c1, r1, c2, r2):
        x1, y1 = PG.grid(c1, r1); x2, y2 = PG.grid(c2, r2); hdr.append(fp_line(x1 - ox, y1 - oy, x2 - ox, y2 - oy, layer, w))
    for i in range(n):
        dx = 0 if spec[0] else 0.5
        hp(2 * i + 1, c0 + i, r0, i == 0); hp(2 * i + 2, c0 + i + dx, r0 - 1)
        hp(2 * i + 1, c0 + i, r0 + (1 if spec[0] else 2)); hp(2 * i + 2, c0 + i + dx, r0 + (2 if spec[0] else 1))
    x0, y0 = PG.grid(c0 - 0.5, r0 - 1.5); x1, y1 = PG.grid(c0 + n - 0.5 + (0 if spec[0] else 0.5), r0 + 0.5)
    hdr.append(fp_rect(x0 - ox, y0 - oy, x1 - ox, y1 - oy, 'F.SilkS'))
    hdr.append(fp_rect(x0 - ox - 0.3, y0 - oy - 0.3, x1 - ox + 0.3, PG.grid(0, r0 + 2.5)[1] - oy, 'F.CrtYd', 0.05))
    hdr.append(fp_text('${REFERENCE}', (x0 + x1) / 2 - ox, PG.grid(0, r0 + 0.5)[1] - oy, 'F.Fab', 0.8, 0.12))
    write_fp(name, footprint(name, descr, 'protosupplies psb-1 header breakout', 'through_hole', hdr, -5.5, 8.0))

# --- Waveshare RP2350B-Plus-W (Pico-2-W form factor, RP2350B with 15 extra GPIO pads on the back) -----------
# Geometry: Waveshare dimension drawing (21 x 51 mm, pins 1.25 mm from the top edge, rows 17.78 mm apart, radio
# module 16 mm wide), the vendor schematic (pin and pad assignments) and the board itself (calipers: 51.0 mm long,
# the module hangs 5.7 mm past the bottom edge; back pads 1.5 mm square on a 2.54 mm grid centred on the board,
# three rows level with pins 24/23/22 plus 0.5 mm).
rpw_left = [('1', 'GP0', 'bidirectional'), ('2', 'GP1', 'bidirectional'), ('3', 'GND', 'power_in'),
            ('4', 'GP2', 'bidirectional'), ('5', 'GP3', 'bidirectional'), ('6', 'GP4', 'bidirectional'), ('7', 'GP5', 'bidirectional'),
            ('8', 'GND', 'power_in'), ('9', 'GP6', 'bidirectional'), ('10', 'GP7', 'bidirectional'), ('11', 'GP8', 'bidirectional'),
            ('12', 'GP9', 'bidirectional'), ('13', 'GND', 'power_in'), ('14', 'GP10', 'bidirectional'), ('15', 'GP11', 'bidirectional'),
            ('16', 'GP12', 'bidirectional'), ('17', 'GP13', 'bidirectional'), ('18', 'GND', 'power_in'), ('19', 'GP14', 'bidirectional'),
            ('20', 'GP15', 'bidirectional'), None]
RPW_BACK = ['GP24', 'GP25', 'GP26', 'GP27', 'GP28', 'GP29', 'GP30', 'GP31', 'GP32', 'GP33', 'GP34', 'GP35', 'GP43', 'GP44', 'GP45']
rpw_left += [(str(41 + i), n, 'bidirectional') for i, n in enumerate(RPW_BACK)]
rpw_right = [('40', 'VBUS', 'power_in'), ('39', 'VSYS', 'power_in'), ('38', 'GND', 'power_in'), ('37', '3V3_EN', 'input'),
             ('36', '3V3(OUT)', 'power_out'), ('35', 'ADC_VREF', 'passive'), ('34', 'GP42/ADC2', 'bidirectional'), ('33', 'AGND', 'power_in'),
             ('32', 'GP41/ADC1', 'bidirectional'), ('31', 'GP40/ADC0', 'bidirectional'), ('30', 'RUN', 'input'), ('29', 'GP22', 'bidirectional'),
             ('28', 'GND', 'power_in'), ('27', 'GP21', 'bidirectional'), ('26', 'GP20', 'bidirectional'), ('25', 'GP19', 'bidirectional'),
             ('24', 'GP18', 'bidirectional'), ('23', 'GND', 'power_in'), ('22', 'GP17', 'bidirectional'), ('21', 'GP16', 'bidirectional')]
symbols.append(box_symbol(
    'RP2350B-Plus-W', 'U', rpw_left, rpw_right,
    f'{LIBNAME}:RP2350B-Plus-W', 'https://www.waveshare.com/wiki/RP2350B-Plus-W',
    'Waveshare RP2350B-Plus-W: RP2350B (dual Cortex-M33 / Hazard3, 150 MHz, 520 KB SRAM), 16 MB flash, Raspberry Pi '
    'Radio Module 2 (Wi-Fi 4 + BT 5.2 on GP36-39), USB-C, BOOT and RESET buttons, ME6217 3.3 V LDO. Pico 2 W pinout '
    '(pins 1-40, ADC on GP40-42) plus 15 solder pads on the back for GP24-35 and GP43-45 (pins 41-55). LED on GP23, '
    'VSYS sense GP46, PSRAM CS GP47 (PSRAM site unpopulated). 21 x 51 mm, module hangs 5.7 mm past the end.',
    'rp2350b waveshare pico wifi', 'RP2350B-Plus-W*'))
items = []
for i in range(20):
    y = -24.25 + 2.54 * i
    items.append(pad_tht(i + 1, -8.89, y, 1.6, 1.0, 'rect' if i == 0 else 'circle'))
    items.append(pad_tht(40 - i, 8.89, y, 1.6, 1.0, 'circle'))
for i, n in enumerate(RPW_BACK):
    col, row = i // 3, i % 3
    items.append(pad_smd(41 + i, -5.08 + 2.54 * col, 16.9 + 2.54 * row, 1.5, 1.5, 'B.Cu'))
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-10.5, -25.5, 10.5, 25.5, layer, w))
    items.append(fp_rect(-4.475, -26.8, 4.475, -19.5, layer, w))                     # USB-C, 1.3 mm proud of the top edge
    items.append(fp_rect(-8.0, 14.0, 8.0, 31.2, layer, w))                            # Radio Module 2 incl. the antenna overhang
items.append(fp_rect(-7.25, 14.0, 7.25, 25.5, 'F.Fab', 0.1))                            # module shield can
items.append(fp_rect(-5.0, -6.5, 5.0, 3.5, 'F.Fab', 0.1))                               # RP2350B
items.append(fp_text('RP2350B', 0, -1.5, 'F.Fab', 0.8, 0.12))
for x, lbl in ((-3.2, 'BOOT'), (3.2, 'RESET')):
    items.append(fp_rect(x - 1.5, -15.1, x + 1.5, -12.1, 'F.Fab', 0.1)); items.append(fp_text(lbl, x, -10.8, 'F.Fab', 0.6, 0.1))
items.append(fp_text('1', -10.5, -26.3, 'F.SilkS', 0.8, 0.12)); items.append(fp_text('40', 10.5, -26.3, 'F.SilkS', 0.8, 0.12))
items.append(fp_text('USB', 0, -27.6, 'F.Fab', 0.7, 0.1))
items.append(fp_text('back: 41-55 = GP24-35, GP43-45', 0, 12.6, 'F.Fab', 0.55, 0.1))
items.append(fp_rect(-10.75, -27.05, 10.75, 31.45, 'F.CrtYd', 0.05))
items.append(fp_text('${REFERENCE}', 0, 6.5, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'RP2350B-Plus-W.wrl'))                                      # built by tools/build_models.py
write_fp('RP2350B-Plus-W', footprint(
    'RP2350B-Plus-W',
    'Waveshare RP2350B-Plus-W, through-hole pads for the 40 castellated pins (Pico 2 W pattern: 2.54 mm pitch, rows '
    '17.78 mm apart, pin 1 top-left 1.25 mm below the top edge, USB-C at the top) plus 15 SMD pads on the back for '
    'GP24-35 and GP43-45 (pins 41-55, 1.5 mm square on a 2.54 mm grid centred on the board, rows about 0.5 mm below '
    'pins 24/23/22: read from photos, +/-0.3 mm). Board 21 x 51 mm; the radio module hangs 5.7 mm past the bottom edge.',
    'rp2350b waveshare pico wifi', 'through_hole', items, -29, 33))

# --- Vicharak Shrike-lite (RP2040 + Renesas ForgeFPGA SLG47910) v1 r0.5: geometry straight from the vendor's KiCad
# board (hardware/shrike-lite/kicad/v1_r0.5, CERN OHL v1.2): 25.4 x 58.5 mm, 2 mm corners, two 1x19 rows 22.86 mm
# apart with pin 1 (5V) 11.11 mm below the USB end, 2x6 PMOD site 1.69 / 4.23 mm above the far end (not fitted).
SHRIKE_LEFT = ['5V', '3V3', 'IO5', 'IO6', 'IO7', 'IO8', 'IO9', 'GND', 'IO10', 'IO11', 'IO14', 'IO15', 'GND',
               'F17', 'F18', 'F0', 'F1', 'F2', 'F7']                                       # J2, top (USB) down
SHRIKE_RIGHT = ['5V', '3V3', 'IO29', 'IO28', 'IO27', 'IO26', 'GND', 'IO25', 'IO24', 'IO23', 'IO22', 'IO21', 'GND',
                'IO20', 'IO19', 'IO18', 'IO17', 'IO16', 'GND']                            # J4, top (USB) down
SHRIKE_PMOD = ['3V3', '3V3', 'GND', 'GND', 'F9', 'F8', 'F11', 'F10', 'F13', 'F12', 'F15', 'F14']   # J3 pads 1-12
def _shrike_type(n):
    return {'5V': 'power_in', '3V3': 'power_out', 'GND': 'power_in'}.get(n, 'bidirectional')
sh_left = [(str(i + 1), n, _shrike_type(n)) for i, n in enumerate(SHRIKE_LEFT)] + [None] + \
          [('P%d' % (i + 1), n, _shrike_type(n)) for i, n in enumerate(SHRIKE_PMOD[:6])]
sh_right = [(str(i + 20), n, _shrike_type(n)) for i, n in enumerate(SHRIKE_RIGHT)] + [None] + \
           [('P%d' % (i + 7), n, _shrike_type(n)) for i, n in enumerate(SHRIKE_PMOD[6:])]
symbols.append(box_symbol(
    'Shrike-lite', 'U', sh_left, sh_right,
    f'{LIBNAME}:Shrike-lite', 'https://github.com/vicharak-in/shrike',
    'Vicharak Shrike-lite v1 r0.5: RP2040 + Renesas ForgeFPGA SLG47910 (1120 LUT5), 4 MB W25Q32 flash, USB-C, BOOT '
    'and RST buttons, one LED each (RP2040 GPIO4, FPGA GPIO16). Pins 1-19 = left row J2 and 20-38 = right row J4, '
    'both counted from the USB end; P1-P12 = the unfitted 2x6 PMOD site J3 (vendor pad order, columns from the J2 '
    'side). IOn = RP2040 GPIO, Fn = FPGA GPIO. IO14/IO15 are strapped to F17/F18 by 0 ohm links, so use one side only. '
    '5V is the USB VBUS rail, 3V3 is the on-board regulator.',
    'shrike vicharak rp2040 fpga forgefpga slg47910 dev board', 'Shrike-lite*'))
SH_W, SH_H = 25.4, 58.5
items = []
for i in range(19):
    y = -18.14 + 2.54 * i
    items.append(pad_tht(i + 1, -11.43, y, 1.7, 1.0, 'rect' if i == 0 else 'circle'))
    items.append(pad_tht(i + 20, 11.43, y, 1.7, 1.0, 'rect' if i == 0 else 'circle'))
    items.append(fp_text(SHRIKE_LEFT[i], -8.6, y, 'F.Fab', 0.55, 0.08))
    items.append(fp_text(SHRIKE_RIGHT[i], 8.6, y, 'F.Fab', 0.55, 0.08))
for i in range(12):
    col, row = i // 2, i % 2
    items.append(pad_tht('P%d' % (i + 1), -6.55 + 2.54 * col, 27.56 - 2.54 * row, 1.7, 1.0, 'rect' if i == 0 else 'circle'))
    items.append(fp_text(SHRIKE_PMOD[i], -6.55 + 2.54 * col, 25.9 - 2.54 * row + (0.0 if row else 0.0), 'F.Fab', 0.4, 0.06))
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-SH_W / 2, -SH_H / 2, SH_W / 2, SH_H / 2, layer, w))
    items.append(fp_rect(-4.48, -30.17, 4.48, -22.87, layer, w))                        # USB-C, 0.9 mm proud of the top edge
items.append(fp_rect(-3.5, -3.5, 3.5, 3.5, 'F.Fab', 0.1)); items.append(fp_text('RP2040', 0, 0, 'F.Fab', 0.7, 0.1))
items.append(fp_rect(-7.5, 15.0, -3.5, 19.0, 'F.Fab', 0.1)); items.append(fp_text('FPGA', -5.5, 20.0, 'F.Fab', 0.5, 0.08))
for y, lbl in ((-11.6, 'BOOT'), (11.6, 'RST')):
    items.append(fp_rect(4.8, y - 2.3, 7.8, y + 2.3, 'F.Fab', 0.1)); items.append(fp_text(lbl, 6.3, y - 3.2, 'F.Fab', 0.5, 0.08))
items.append(fp_rect(0.84, 17.35, 9.24, 22.25, 'F.Fab', 0.1)); items.append(fp_text('SH1.0 3P', 5.0, 23.2, 'F.Fab', 0.45, 0.07))   # J5 wafer
items.append(fp_text('1', -11.43, -20.4, 'F.SilkS', 0.8, 0.12)); items.append(fp_text('20', 11.43, -20.4, 'F.SilkS', 0.8, 0.12))
items.append(fp_text('USB', 0, -27.0, 'F.Fab', 0.7, 0.1))
items.append(fp_rect(-SH_W / 2 - 0.25, -30.42, SH_W / 2 + 0.25, SH_H / 2 + 0.25, 'F.CrtYd', 0.05))
items.append(fp_text('${REFERENCE}', 0, 6.5, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'Shrike-lite.wrl'))                                          # vendor STEP + headers, built by tools/build_models.py
write_fp('Shrike-lite', footprint(
    'Shrike-lite',
    'Vicharak Shrike-lite v1 r0.5 (RP2040 + ForgeFPGA), through-hole pads for the two 1x19 header rows (2.54 mm '
    'pitch, rows 22.86 mm apart, pin 1 = 5V top-left 11.11 mm below the USB end, pins 20-38 on the right counted the '
    'same way) and the unfitted 2x6 PMOD site P1-P12 at the far end. Board 25.4 x 58.5 mm with 2 mm corners, USB-C '
    '0.9 mm proud of the top edge. Geometry from the vendor KiCad board (CERN OHL v1.2), exact.',
    'shrike vicharak rp2040 fpga', 'through_hole', items, -32.5, 31.5))

# --- MIDI shield parts: DIN-5 PCB socket and the 3-pin slide switch (geometry in tools/midi_geometry.py) ------
import midi_geometry as MG
items = []
for num, (x, y) in MG.DIN['pins'].items():
    items.append(pad_tht(num, x, y, 1.8, MG.DIN['pin_drill'], 'rect' if num == '1' else 'circle'))
for x, y in MG.DIN['lugs']:
    d = MG.DIN['lug_drill']
    items.append(f'(pad "" thru_hole circle (at {f(x)} {f(y)}) (size {f(d + 1.0)} {f(d + 1.0)}) (drill {f(d)})'
                 f' (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
bw, bd, face = MG.DIN['body_w'], MG.DIN['body_d'], MG.DIN['face_from_pin2']
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-bw / 2, face, bw / 2, face + bd, layer, w))
items.append(fp_line(-bw / 2, face - MG.DIN['overhang'], bw / 2, face - MG.DIN['overhang'], 'F.Fab', 0.1))   # face when hung past the edge
items.append(fp_rect(-bw / 2 - 0.25, face - MG.DIN['overhang'] - 0.25, bw / 2 + 0.25, face + bd + 0.25, 'F.CrtYd', 0.05))
items.append(fp_text('opening', 0, face - 1.5, 'F.Fab', 0.7, 0.1))
items.append(fp_text('${REFERENCE}', 0, face + bd / 2, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'DIN-5_PCB_Socket.wrl'))                                     # converted by tools/convert_din5_vrml.py
write_fp('DIN-5_180deg_PCB_Socket', footprint(
    'DIN-5_180deg_PCB_Socket',
    'Right-angle PCB-mount 5-pin 180-degree DIN socket as used on the K194725ASJH MIDI shield: five pins 14.5 mm behind '
    'the face (pin 2 at the origin, opening toward -Y; pins 1/3 16 mm apart, 4/5 9.5 mm apart 2.5 mm further back, by '
    'calipers) and three shell lugs toward the face (from photos).',
    'din-5 midi socket', 'through_hole', items, face - 7.5, face + bd + 2))
items = []
p, lug = MG.SLIDE['pitch'], MG.SLIDE['lug_spacing'] / 2
for i, num in enumerate(('1', '2', '3')):
    items.append(pad_tht(num, (i - 1) * p, 0, 1.5, 0.9, 'rect' if i == 0 else 'circle'))
for x in (-lug, lug):
    items.append(f'(pad "" thru_hole oval (at {f(x)} 0 90) (size 2.0 1.3) (drill oval 1.5 0.8)'
                 f' (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
bl, bwid, _ = MG.SLIDE['body']
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-bl / 2, -bwid / 2, bl / 2, bwid / 2, layer, w))
items.append(fp_rect(-lug - 1.3, -bwid / 2 - 0.25, lug + 1.3, bwid / 2 + 2.0, 'F.CrtYd', 0.05))
items.append(fp_text('${REFERENCE}', 0, -bwid / 2 - 1.2, 'F.Fab', 0.7, 0.1))
items.append(model(MODEL + 'SW_Slide_SPDT_P2.5mm.wrl'))                                 # built by tools/build_models.py
write_fp('SW_Slide_SPDT_P2.5mm_Lugs', footprint(
    'SW_Slide_SPDT_P2.5mm_Lugs',
    'Miniature SPDT slide switch: three pins at 2.5 mm, two solder lugs 10 mm apart on the same line, '
    'body 8.6 x 3.6 mm with the actuator toward +Y. Pitch and lug spacing from photos (2.3-2.5 mm read); verify.',
    'slide switch spdt ss12d00', 'through_hole', items, -4, 4))

# --- The whole MIDI shield as a module footprint: the 32 header pins (stock Arduino_UNO_R3 numbering, true top view),
#     outline and socket positions on F.Fab, STEP exported from projects/midi-shield ---------------------------------
UNO_FIRST = {'J1': 3, 'J2': 9, 'J3': 30, 'J4': 22}      # J1/J2 count up along +X, J3/J4 count down (stock R3 numbering)
items = []
for ref, _, (hx, hy), names in MG.HEADERS:
    for i, nm in enumerate(names):
        num = UNO_FIRST[ref] + i if ref in ('J1', 'J2') else UNO_FIRST[ref] - i
        items.append(pad_tht(str(num), hx + 2.54 * i, hy, 1.7, 1.0, 'rect' if num == 1 else 'circle'))
B = MG.BOARD
for layer, w, m in (('F.Fab', 0.1, 0.0), ('F.SilkS', 0.12, 0.1), ('F.CrtYd', 0.05, 0.25)):
    items.append(fp_rect(B['x0'] - m, B['y0'] - m, B['x1'] + m, B['y1'] + m, layer, w))
def rot_pt(x, y, deg):
    c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return x * c + y * s_, -x * s_ + y * c
bw, bd, face = MG.DIN['body_w'], MG.DIN['body_d'], MG.DIN['face_from_pin2']
for ref, name, (sx, sy), rot in MG.SOCKETS:
    corners = [(-bw / 2, face), (bw / 2, face), (bw / 2, face + bd), (-bw / 2, face + bd)]
    pts = [rot_pt(x, y, rot) for x, y in corners]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        items.append(fp_line(sx + x1, sy + y1, sx + x2, sy + y2, 'F.Fab', 0.1))
    lx, ly = rot_pt(0, face + bd / 2, rot)
    items.append(fp_text('MIDI ' + name, sx + lx, sy + ly, 'F.Fab', 1.0, 0.12, rot if rot in (0, 180) else 90))
items.append(fp_text('${REFERENCE}', 17.0, -27.0, 'F.Fab', 1.2, 0.15))
items.append(model(MODEL + 'MIDI_Shield_K194725ASJH.wrl', offset=(0, 0, 8.5)))    # exported from projects/midi-shield; sits on 8.5 mm female headers
write_fp('MIDI_Shield_K194725ASJH', footprint(
    'MIDI_Shield_K194725ASJH',
    'Arduino UNO MIDI shield (board marking K194725ASJH) as a stacked module: the older 6+6 / 8+8 header pattern '
    '(28 pins, numbered as in the stock Arduino_UNO_R3 footprint, no NC/IOREF/SDA/SCL), true top view (R3 power pin 1 '
    'position at the origin, digital header toward -Y, USB end toward -X), board 57.2 x 53 mm. Three DIN-5 sockets drawn '
    'on F.Fab. Pads are the shield pins; the host needs female headers. Layout from photos and calipers, see projects/midi-shield.',
    'midi shield arduino uno din 6n138 k194725asjh', 'through_hole', items, B['y0'] - 2.0, B['y1'] + 2.0))

# --- Small ProtoSupplies breakouts and an Amazon USB-C breakout (PCB sizes from the listings, header pins at
#     2.54 mm along an edge, everything else placed from the product photos; front view, board centre at the origin)
def module_outline(items, w, h, cy=0.0):
    hw, hh = w / 2, h / 2
    for layer, lw in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
        items.append(fp_rect(-hw, cy - hh, hw, cy + hh, layer, lw))
    items.append(fp_rect(-hw - 0.25, cy - hh - 0.25, hw + 0.25, cy + hh + 0.25, 'F.CrtYd', 0.05))

# 3.5 mm TRRS jack breakout: 14 x 18 PCB, 1x4 header on the left edge (TIP at the bottom), PJ-320A style jack
# opening at the top edge
items = []; module_outline(items, 14, 18)
for i, name in enumerate(('TIP', 'RING1', 'RING2', 'SLEEVE')):
    items.append(pad_tht(i + 1, -5.7, 3.81 - 2.54 * i, shape='rect' if i == 0 else 'circle'))
    items.append(fp_text(name, -2.6, 3.81 - 2.54 * i, 'F.Fab', 0.6, 0.1))
items.append(fp_rect(-0.5, -9.0, 5.5, 3.0, 'F.Fab', 0.1))                              # jack body 6 x 12, face at the edge
items.append(fp_circle(2.5, -9.0, 1.8, 'F.Fab', 0.1))
items.append(fp_text('${REFERENCE}', 2.5, 6.5, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'TRRS_Jack_Breakout.wrl'))
write_fp('TRRS_3.5mm_Jack_Breakout', footprint(
    'TRRS_3.5mm_Jack_Breakout',
    'ProtoSupplies 3.5 mm TRRS audio jack breakout: 14 x 18 mm PCB, 1x4 header (TIP, RING1, RING2, SLEEVE) 1.3 mm '
    'inside the left edge, PJ-320A-style jack opening on the top edge. PCB size from the listing, positions from photos.',
    'trrs 3.5mm audio jack breakout', 'through_hole', items, -10.5, 10.5))
symbols.append(box_symbol(
    'TRRS_3.5mm_Jack_Breakout', 'J', [('1', 'TIP', 'passive'), ('2', 'RING1', 'passive'), ('3', 'RING2', 'passive'), ('4', 'SLEEVE', 'passive')], [],
    f'{LIBNAME}:TRRS_3.5mm_Jack_Breakout', 'https://protosupplies.com/product/3-5mm-trrs-audio-jack-breakout/',
    '3.5 mm TRRS female jack on a 14 x 18 mm breakout with a 1x4 header: TIP = left, RING1 = right, RING2 = mic/video '
    '(= sleeve with a TRS plug), SLEEVE = ground.', 'trrs trs audio jack 3.5mm breakout', 'TRRS*'))

# WS2812 RGB LED module: 18 x 13 PCB, 1x3 headers on both short edges (5V DI GND in on the left, 5V DO GND out on the
# right), 5050 LED in the middle, two M2 holes at the top corners
items = []; module_outline(items, 18, 13)
ws_pins = [('1', '5V', -7.7, -0.5), ('2', 'DI', -7.7, 2.04), ('3', 'GND', -7.7, 4.58), ('4', '5V', 7.7, -0.5), ('5', 'DO', 7.7, 2.04), ('6', 'GND', 7.7, 4.58)]
for num, name, x, y in ws_pins:
    items.append(pad_tht(num, x, y, shape='rect' if num in ('1', '4') else 'circle'))
    items.append(fp_text(name, x + (2.0 if x < 0 else -2.0), y, 'F.Fab', 0.5, 0.08))
for x in (-6.3, 6.3):
    items.append(pad_npth(x, -4.3, 2.2)); items.append(fp_circle(x, -4.3, 1.6, 'F.Fab', 0.1))
items.append(fp_rect(-2.5, -1.5, 2.5, 3.5, 'F.Fab', 0.1)); items.append(fp_text('WS2812', 0, 1.0, 'F.Fab', 0.6, 0.1))
items.append(fp_text('${REFERENCE}', 0, -4.3, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'WS2812_LED_Module.wrl'))
write_fp('WS2812_RGB_LED_Module', footprint(
    'WS2812_RGB_LED_Module',
    'ProtoSupplies WS2812 addressable RGB LED module: 18 x 13 mm PCB, 5050 LED, 1x3 input header on the left edge '
    '(5V, DI, GND) and 1x3 output header on the right (5V, DO, GND), two 2.2 mm holes. PCB size from the listing, '
    'positions from photos.', 'ws2812 neopixel rgb led module', 'through_hole', items, -8, 8))
symbols.append(box_symbol(
    'WS2812_RGB_LED_Module', 'D', [('1', '5V', 'power_in'), ('2', 'DI', 'input'), ('3', 'GND', 'power_in')],
    [('4', '5V', 'passive'), ('5', 'DO', 'output'), ('6', 'GND', 'passive')],
    f'{LIBNAME}:WS2812_RGB_LED_Module', 'https://protosupplies.com/product/ws2812-addressable-rgb-led-module/',
    'WS2812 (WS2811 driver + 5050 RGB LED) on an 18 x 13 mm breakout, 5-7 V, 60 mA max; input header 5V/DI/GND, '
    'output header 5V/DO/GND for chaining.', 'ws2812 neopixel rgb led module', 'WS2812*'))

# MicroSD card module (3.3 V, raw slot, 10 k pull-ups): 20 x 18 PCB, 1x6 header on the left edge of the front view
# (3V3 CS MOSI CLK MISO GND from the top), two M2 holes beside the header, card slot opening to the right (card adds 7 mm)
items = []; module_outline(items, 20, 18)
sd_names = ('3V3', 'CS', 'MOSI', 'CLK', 'MISO', 'GND')
for i, name in enumerate(sd_names):
    items.append(pad_tht(i + 1, -8.7, -6.35 + 2.54 * i, shape='rect' if i == 0 else 'circle'))
    items.append(fp_text(name, -5.9, -6.35 + 2.54 * i, 'F.Fab', 0.5, 0.08))
for y in (-7.4, 7.4):
    items.append(pad_npth(-5.7, y, 2.2)); items.append(fp_circle(-5.7, y, 1.6, 'F.Fab', 0.1))
items.append(fp_rect(-3.0, -7.5, 10.0, 7.5, 'F.Fab', 0.1)); items.append(fp_line(10.0, -5.5, 17.0, -5.5, 'F.Fab', 0.1))
items.append(fp_line(17.0, -5.5, 17.0, 5.5, 'F.Fab', 0.1)); items.append(fp_line(10.0, 5.5, 17.0, 5.5, 'F.Fab', 0.1))   # inserted card
items.append(fp_text('microSD', 3.5, 0, 'F.Fab', 0.8, 0.12)); items.append(fp_text('${REFERENCE}', 3.5, -8.0, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'MicroSD_Card_Module.wrl'))
write_fp('MicroSD_Card_Module_SPI_3V3', footprint(
    'MicroSD_Card_Module_SPI_3V3',
    'ProtoSupplies MicroSD card module (3.3 V raw slot, SPI, 10 k pull-ups): 20 x 18 mm PCB, 1x6 header on the left edge '
    '(3V3, CS, MOSI, CLK, MISO, GND), two 2.2 mm holes, push-in slot opening to the right (card adds 7 mm). PCB size '
    'from the listing, positions from photos.', 'microsd sd card module spi', 'through_hole', items, -10.5, 10.5))
symbols.append(box_symbol(
    'MicroSD_Card_Module_SPI_3V3', 'J', [('1', '3V3', 'power_in'), ('2', 'CS', 'input'), ('3', 'MOSI', 'input'),
                                         ('4', 'CLK', 'input'), ('5', 'MISO', 'output'), ('6', 'GND', 'power_in')], [],
    f'{LIBNAME}:MicroSD_Card_Module_SPI_3V3', 'https://protosupplies.com/product/microsd-card-module/',
    'MicroSD card slot on a 20 x 18 mm module, SPI, 3.3 V only (no level shifter), 10 k pull-ups on the data lines; '
    'up to 100 mA when writing.', 'microsd sd card module spi', 'MicroSD*'))

# USB-C female breakout (Teansic, Amazon B0B2NKYML9): 0.5 x 0.85 in PCB, 16-pin USB 2.0 receptacle at the left end,
# 1x6 header along the top edge (VBUS GND CC1 D- D+ CC2), 5.1 k CC pull-downs, two 3.2 mm holes
items = []; module_outline(items, 21.6, 12.7)
usbc_names = ('VBUS', 'GND', 'CC1', 'D-', 'D+', 'CC2')
for i, name in enumerate(usbc_names):
    items.append(pad_tht(i + 1, -5.35 + 2.54 * i, -5.08, shape='rect' if i == 0 else 'circle'))
    items.append(fp_text(name, -5.35 + 2.54 * i, -2.9, 'F.Fab', 0.45, 0.08, 90))
for x, y in ((-8.8, -2.3), (8.3, 3.5)):                                                  # H1 top-left, H2 bottom-right
    items.append(pad_npth(x, y, 3.2)); items.append(fp_circle(x, y, 2.1, 'F.Fab', 0.1))
items.append(fp_rect(-8.45, -0.95, 0.45, 6.35, 'F.Fab', 0.1))                            # receptacle 8.9 x 7.3, opening on the bottom edge
items.append(fp_text('USB-C', 4.5, 1.0, 'F.Fab', 0.8, 0.12)); items.append(fp_text('${REFERENCE}', 4.5, 3.5, 'F.Fab', 0.7, 0.1))
items.append(model(MODEL + 'USB-C_Breakout.wrl'))
write_fp('USB-C_Breakout_16P_6pin', footprint(
    'USB-C_Breakout_16P_6pin',
    'USB-C female breakout (Teansic 16-pin, Amazon B0B2NKYML9): 12.7 x 21.6 mm PCB, 1x6 header along the top edge '
    '(VBUS, GND, CC1, D-, D+, CC2), receptacle under the first pins opening on the bottom edge, 5.1 k CC pull-downs, '
    '3.2 mm holes at the top-left and bottom-right. PCB size from the listing, positions from photos.',
    'usb-c type-c breakout', 'through_hole', items, -8, 8))
symbols.append(box_symbol(
    'USB-C_Breakout_16P_6pin', 'J', [('1', 'VBUS', 'power_out'), ('2', 'GND', 'power_in'), ('3', 'CC1', 'passive')],
    [('4', 'D-', 'bidirectional'), ('5', 'D+', 'bidirectional'), ('6', 'CC2', 'passive')],
    f'{LIBNAME}:USB-C_Breakout_16P_6pin', 'https://www.amazon.com/dp/B0B2NKYML9',
    'USB-C female receptacle (16-pin, USB 2.0) on a 12.7 x 21.6 mm breakout with a 1x6 header: VBUS, GND, CC1, D-, D+, '
    'CC2; 5.1 k pull-downs on CC1/CC2 so a source supplies 5 V. Up to 3 A.', 'usb-c type-c breakout receptacle', 'USB-C_Breakout*'))

# Miniature 6 x 6 mm tactile pushbutton with two 6 mm leads on 5.08 mm centres (ProtoSupplies 10-pack)
items = []
for i, x in enumerate((-2.54, 2.54)):
    items.append(pad_tht(i + 1, x, 0, 1.8, 1.0, 'rect' if i == 0 else 'circle'))
for layer, lw in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-3.0, -3.0, 3.0, 3.0, layer, lw))
items.append(fp_circle(0, 0, 1.75, 'F.Fab', 0.1)); items.append(fp_rect(-3.5, -3.3, 3.5, 3.3, 'F.CrtYd', 0.05))
items.append(fp_text('${REFERENCE}', 0, -4.2, 'F.Fab', 0.7, 0.1))
items.append(model(MODEL + 'SW_Push_6mm_2pin.wrl'))
write_fp('SW_Push_6x6mm_2pin_P5.08mm', footprint(
    'SW_Push_6x6mm_2pin_P5.08mm',
    'Miniature momentary tactile pushbutton, 6 x 6 x 5 mm body, two solder leads on 5.08 mm centres (ProtoSupplies '
    '10-pack). Leads drawn on the centre line; the body may sit offset on the real part.',
    'tactile pushbutton momentary 6mm 2 pin', 'through_hole', items, -5, 5))

# --- Mouser order 282968441 (2026-11-13): parts without a stock KiCad footprint ------------------------------------
# Same Sky SDS-50J DIN-5 socket, exact from the datasheet (geometry in midi_geometry.SDS50J, same frame as the shield socket)
items = []
SJ = MG.SDS50J
for num, (x, y) in SJ['pins'].items():
    items.append(pad_tht(num, x, y, 2.0, SJ['pin_drill'], 'rect' if num == '1' else 'circle'))
for x, y in SJ['ground']:
    items.append(f'(pad "" thru_hole circle (at {f(x)} {f(y)}) (size 2.0 2.0) (drill {f(SJ["pin_drill"])}) (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
for x, y in SJ['lugs']:
    items.append(f'(pad "" thru_hole circle (at {f(x)} {f(y)}) (size 3.6 3.6) (drill {f(SJ["lug_drill"])}) (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
bw, bd, face = SJ['body_w'], SJ['body_d'], SJ['face_from_pin2']
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-bw / 2, face, bw / 2, face + bd, layer, w))
items.append(fp_rect(-bw / 2 - 0.25, face - 0.25, bw / 2 + 0.25, face + bd + 0.25, 'F.CrtYd', 0.05))
items.append(fp_text('opening', 0, face - 1.5, 'F.Fab', 0.7, 0.1)); items.append(fp_text('${REFERENCE}', 0, face + bd / 2, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'DIN-5_SDS-50J.wrl'))                                         # converted by tools/convert_din5_vrml.py
write_fp('DIN-5_180deg_SameSky_SDS-50J', footprint(
    'DIN-5_180deg_SameSky_SDS-50J',
    'Same Sky (CUI Devices) SDS-50J 5-pin 180-degree DIN receptacle, right angle, pin 2 at the origin and the opening '
    'toward -Y: pins 1/3 at +/-7.5 mm, 4/5 at +/-5 mm 2.5 mm back, two 2.4 mm mounting lugs 5 mm and two ground pins (E) '
    '10 mm toward the face, face 12.5 mm ahead of the pin row, 20 x 21.1 x 15.8 mm housing. SDS-J datasheet 09/12/2024.',
    'din-5 midi socket same sky cui sds-50j', 'through_hole', items, face - 2, face + bd + 2))

# Same Sky SDS-80J DIN-8 (262 deg) socket, exact from the SDS-J datasheet (09/12/2024, page 5), in the SDS-50J's frame:
# pin 2 at the origin, opening toward -Y, face 12.5 mm ahead of pin 2; the drawing's top view turned 180 degrees.
# Stand-in for the SP21 GU-2902 I/O unit's CN925 (an 8-pin DIN by the panel survey; maker unknown).
SDS80J = {'pins': {'1': (-5.0, 0.0), '2': (0.0, 0.0), '3': (5.0, 0.0), '4': (-2.5, 2.5), '5': (2.5, 2.5), '6': (-7.5, 2.5),
                   '7': (7.5, 2.5), '8': (0.0, 5.0)},
          'ground': ((-2.5, -10.0), (2.5, -10.0)), 'lugs': ((-7.5, -5.0), (7.5, -5.0))}
items = []
for num, (x, y) in SDS80J['pins'].items():
    items.append(pad_tht(num, x, y, 2.0, 1.3, 'rect' if num == '1' else 'circle'))
for x, y in SDS80J['ground']:
    items.append(f'(pad "" thru_hole circle (at {f(x)} {f(y)}) (size 2.0 2.0) (drill 1.3) (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
for x, y in SDS80J['lugs']:
    items.append(f'(pad "" thru_hole circle (at {f(x)} {f(y)}) (size 3.6 3.6) (drill 2.4) (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-10.0, -12.5, 10.0, 6.0, layer, w))
items.append(fp_rect(-10.25, -12.75, 10.25, 6.25, 'F.CrtYd', 0.05))
items.append(fp_text('opening', 0, -14.0, 'F.Fab', 0.7, 0.1)); items.append(fp_text('${REFERENCE}', 0, 3.0, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'DIN-8_SDS-80J.wrl'))
write_fp('DIN-8_262deg_SameSky_SDS-80J', footprint(
    'DIN-8_262deg_SameSky_SDS-80J',
    'Same Sky (CUI Devices) SDS-80J 8-pin DIN receptacle, right angle, pin 2 at the origin and the opening toward -Y: '
    'pins 1/3 at -/+5 mm, 4/5 at -/+2.5 mm and 6/7 at -/+7.5 mm 2.5 mm back, 8 at 5 mm back, two 2.4 mm lugs 5 mm and two '
    'ground pins (E) 10 mm toward the face, face 12.5 mm ahead of pin 2; 20 x 21.1 x 18.5 mm, axis 10 mm up. SDS-J '
    'datasheet 09/12/2024.', 'din-8 din socket same sky cui sds-80j', 'through_hole', items, -15.5, 8.0))

# --- Right-angle RCA and mini-DIN jacks (stand-ins for the SP21 GU-2902 I/O unit's CN921, CN923, CN922, CN924) -----------
# All in one frame: pin 1 at the origin, the opening toward -Y (the drawings' top views turned to face up), holes as
# dimensioned by the makers; slot positions derived from the overall edge-to-edge figures where the drawing gives those.
def slot_pad(num, x, y, dw, dh, ring=0.45):
    return (f'(pad "{num}" thru_hole oval (at {f(x)} {f(y)}) (size {f(dw + 2 * ring)} {f(dh + 2 * ring)}) (drill oval {f(dw)} '
            f'{f(dh)}) (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')


def jack_fp(name, descr, tags, pads, body, fronts, model_name, extra=()):
    """pads: (num, x, y, drill[, w, h for a slot]); body: (x0, y0, x1, y1) behind the face; fronts: (x0, y0, x1, y1) of the
    barrels / collars ahead of it (fab only, usually past the board edge)."""
    items = []
    for p in pads:
        if len(p) == 4:
            num, x, y, d = p
            items.append(pad_tht(num, x, y, d + 0.8, d, 'rect' if num == '1' else 'circle'))
        else:
            num, x, y, _, dw, dh = p
            items.append(slot_pad(num, x, y, dw, dh))
    x0, y0, x1, y1 = body
    for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
        items.append(fp_rect(x0, y0, x1, y1, layer, w))
    for fx0, fy0, fx1, fy1 in fronts:
        items.append(fp_rect(fx0, fy0, fx1, fy1, 'F.Fab', 0.1))
    items += list(extra)
    xs = [x0, x1] + [b[0] for b in fronts] + [b[2] for b in fronts] + [p[1] for p in pads]
    ys = [y0, y1] + [b[1] for b in fronts] + [p[2] for p in pads]
    cx0, cx1, cy0, cy1 = min(xs) - 1.25, max(xs) + 1.25, min(ys) - 0.25, max(ys) + 1.5
    items.append(fp_rect(cx0, cy0, cx1, cy1, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', (x0 + x1) / 2, (y0 + y1) / 2, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + model_name + '.wrl'))
    write_fp(name, footprint(name, descr, tags, 'through_hole', items, cy0 - 1.0, cy1 + 1.0))


# Same Sky RCJ-22 (datasheet 09/15/2026, page 2): two RCA jacks stacked, 14 mm apart, axes 6.7 and 20.7 mm up, 16 mm wide
# housing (20 mm with the side ear), 11.2 mm behind the face datum; Ø8.3 barrels 7.8 mm ahead of it. Pin 1 = common sleeve
# 7.0 mm behind the face, 2 = lower jack centre (X2) at -4 mm / 10.25, 3 = upper jack centre (X1) at +4 mm / 11.5, Ø1.2;
# two 1.7 x 3.0 mounting slots 7.5 mm back, centred +/-7.25 (16.2 mm over their outer edges). Kycon KLP42X-60 shares it.
jack_fp('RCA_Jack_2x1_Stacked_SameSky_RCJ-22_Horizontal',
        'Same Sky (CUI) RCJ-22 two RCA (phono) jacks stacked, right angle: pin 1 common sleeve at the origin, 2 lower-jack '
        'centre, 3 upper-jack centre, two mounting tabs; axes 6.7 and 20.7 mm up, opening toward -Y, housing 16 x 27.6 mm '
        '(ear to 20 mm), face 7.0 mm ahead of pin 1. From the Same Sky drawing.',
        'RCA phono jack stacked 2 right angle same sky cui rcj-22 kycon klp42',
        [('1', 0, 0, 1.2), ('2', -4.0, 3.25, 1.2), ('3', 4.0, 4.5, 1.2), ('', -7.25, 0.5, 0, 1.7, 3.0), ('', 7.25, 0.5, 0, 1.7, 3.0)],
        (-8.0, -7.0, 8.0, 4.2), [(-4.15, -14.8, 4.15, -7.0), (-12.0, -7.0, -8.0, -6.0)], 'RCA_Jack_2x1_Stacked_SameSky_RCJ-22')

# Switchcraft PJRAS2X2S01 (Bulletin 535, page 3): 2 x 2 RCA jacks, columns and rows 14 mm apart, axes 6.5 and 20.5 mm up,
# 27 x 28.5 mm housing 13.7 mm behind the datum, Ø8.3 barrels 8.2 mm ahead. Per column a Ø1.5 sleeve hole 5.25 mm behind the
# face at the column axis -3.75 and two Ø1.3 centre-terminal holes 12.5 mm back at the axis +/-3.75 (which is the upper and
# which the lower jack is not stated); two 1.7 x 3.0 slots 8.75 mm back, centred +/-13.15 (24.6 / 28.0 over their edges).
jack_fp('RCA_Jack_2x2_Stacked_Switchcraft_PJRAS2X2S01_Horizontal',
        'Switchcraft PJRAS2X2S01 2 x 2 RCA (phono) jacks, right angle: pins 1-3 left column (1 sleeve, 2/3 centre terminals), '
        '4-6 right column, two mounting tabs; columns and rows 14 mm apart, axes 6.5 and 20.5 mm up, opening toward -Y, 27 x '
        '28.5 mm housing, face 5.25 mm ahead of pin 1. Which centre hole is the upper jack is not given. From Switchcraft '
        'Bulletin 535.', 'RCA phono jack 2x2 stacked right angle switchcraft pjras2x2s01',
        [('1', 0, 0, 1.5), ('2', 0, 7.25, 1.3), ('3', 7.5, 7.25, 1.3), ('4', 14.0, 0, 1.5), ('5', 14.0, 7.25, 1.3), ('6', 21.5, 7.25, 1.3),
         ('', -2.4, 3.5, 0, 1.7, 3.0), ('', 23.9, 3.5, 0, 1.7, 3.0)],
        (-2.75, -5.25, 24.25, 8.45), [(3.75 - 4.15, -13.45, 3.75 + 4.15, -5.25), (17.75 - 4.15, -13.45, 17.75 + 4.15, -5.25)],
        'RCA_Jack_2x2_Stacked_Switchcraft_PJRAS2X2S01')

# Same Sky MD-40SM (md-sm datasheet, page 2, PCB layout for date codes before 03/03/2022, fully dimensioned): 4-pin mini-DIN,
# right angle, side shielded: 14.0 x 13.0 x 13.0 mm, axis 6.5 mm up, face at the board edge; pins 1/2 8.5 mm and 3/4 11.0 mm
# behind the face, 6.5 mm apart (Ø1.0), earth tab slot 2.5 x 1.0 and two Ø2.5 shield-leg holes 13.4 mm apart, 4.7 mm back.
# Two of these at the measured axis spacing stand in for a dual side-by-side block (no drawing of one was found).
jack_fp('MiniDIN-4_SameSky_MD-40SM_Horizontal',
        'Same Sky (CUI) MD-40SM 4-pin mini-DIN (S-video type) receptacle, right angle, side shielded: pins 1/2 at the origin '
        'row, 3/4 2.5 mm behind, 6.5 mm apart; earth tab and two shield legs (SH) 3.8 mm ahead of pin 1; axis 6.5 mm up, '
        'opening toward -Y, 14 x 13 x 13 mm, face 8.5 mm ahead of pin 1. Pre-2022 Same Sky PCB layout.',
        'mini-din 4 s-video connector right angle shielded same sky cui md-40sm',
        [('1', 0, 0, 1.0), ('2', 6.5, 0, 1.0), ('3', 0, 2.5, 1.0), ('4', 6.5, 2.5, 1.0), ('SH', 3.25, -3.8, 0, 2.5, 1.0),
         ('SH', -3.45, -3.8, 2.5), ('SH', 9.95, -3.8, 2.5)],
        (-3.75, -8.5, 10.25, 4.5), [], 'MiniDIN-4_SameSky_MD-40SM')

# CUI UJ2-AH-4-TH USB 2.0 type A receptacle, horizontal through-hole (pattern from the vendor data: pins at 0, 2.5,
# 4.5, 7.0 mm, shell pegs 2.67 mm ahead on a 10 mm pitch, shell 13 wide x 15.3 deep opening toward -Y)
items = []
for num, x in (('1', 0.0), ('2', 2.5), ('3', 4.5), ('4', 7.0)):
    items.append(pad_tht(num, x, 0, 1.5, 0.9, 'rect' if num == '1' else 'circle'))
for x in (-1.5, 8.5):
    items.append(f'(pad "5" thru_hole circle (at {f(x)} -2.67) (size 3.45 3.45) (drill 2.3) (layers "*.Cu" "*.Mask") (remove_unused_layers no) (uuid "{U()}"))')
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-3.0, -12.57, 10.0, 2.7, layer, w))
items.append(fp_rect(-3.25, -12.82, 10.25, 2.95, 'F.CrtYd', 0.05))
items.append(fp_text('USB A', 3.5, -8.5, 'F.Fab', 0.8, 0.12)); items.append(fp_text('${REFERENCE}', 3.5, -5.0, 'F.Fab', 0.8, 0.12))
items.append(model(MODEL + 'USB_A_UJ2-AH-4-TH.wrl'))                                     # built by tools/build_models.py
write_fp('USB_A_CUI_UJ2-AH-4-TH_Horizontal', footprint(
    'USB_A_CUI_UJ2-AH-4-TH_Horizontal',
    'CUI Devices UJ2-AH-4-TH USB 2.0 type A receptacle, horizontal through-hole: pins 1 VBUS, 2 D-, 3 D+, 4 GND on a '
    '2.5/2.0/2.5 mm pattern, two 2.3 mm shell pegs (pad 5) 2.67 mm ahead on a 10 mm pitch, shell 13 x 15.3 mm opening '
    'toward -Y. Pattern from the vendor PCB data; shell height drawn as 6.4 mm.',
    'usb a receptacle cui uj2-ah-4-th', 'through_hole', items, -14, 4.5))

# Fair-Rite 2743001112 bead on lead (43 material, 3.5 mm dia x 4.45 mm long on 22 AWG wire), axial on 7.62 mm
items = [pad_tht(1, 0, 0, 1.8, 0.9, 'rect'), pad_tht(2, 7.62, 0, 1.8, 0.9)]
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(3.81 - 2.225, -1.75, 3.81 + 2.225, 1.75, layer, w))
items.append(fp_line(1.0, 0, 3.81 - 2.225, 0, 'F.SilkS', 0.12)); items.append(fp_line(3.81 + 2.225, 0, 6.62, 0, 'F.SilkS', 0.12))
items.append(fp_rect(-1.2, -2.0, 8.82, 2.0, 'F.CrtYd', 0.05)); items.append(fp_text('${REFERENCE}', 3.81, -2.8, 'F.Fab', 0.7, 0.1))
items.append(model(MODEL + 'FerriteBead_2743001112.wrl'))                                # built by tools/build_models.py
write_fp('FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm', footprint(
    'FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm',
    'Fair-Rite 2743001112 bead on lead (43 material, 68 ohm at 100 MHz): 3.5 mm dia x 4.45 mm bead on 22 AWG tinned '
    'wire, mounted axially on 7.62 mm. Bead dimensions from the Fair-Rite data sheet.',
    'ferrite bead on lead axial fair-rite', 'through_hole', items, -3.5, 3.5))

# --- TBD100x100t Eurorack test-bench power distribution board (2020 DipTrace design): parts without stock footprints
# Cal Test CT3151V1 4 mm sheathed safety banana jack, vertical PCB mount: four 1.6 mm holes on a diamond 2.38 mm from
# the centre (drawing CT3151 rev K sheet 3), body 11.5 mm dia, 13.4 mm flange, 19 mm tall
items = [pad_tht(1, 2.38, 0, 2.4, 1.6, 'rect'), pad_tht(1, -2.38, 0, 2.4, 1.6), pad_tht(1, 0, 2.38, 2.4, 1.6), pad_tht(1, 0, -2.38, 2.4, 1.6),
         fp_circle(0, 0, 5.75, 'F.Fab', 0.1), fp_circle(0, 0, 6.7, 'F.Fab', 0.1), fp_circle(0, 0, 6.85, 'F.SilkS', 0.12), fp_circle(0, 0, 7.0, 'F.CrtYd', 0.05),
         fp_text('${REFERENCE}', 0, -8.3, 'F.Fab', 0.8, 0.12), model(MODEL + 'Banana_CalTest_CT3151V1.wrl')]
write_fp('Banana_CalTest_CT3151V1_Vertical', footprint(
    'Banana_CalTest_CT3151V1_Vertical',
    'Cal Test CT3151V1-x 4 mm sheathed (safety) banana jack, vertical PCB mount, 25 A / 1 kV CAT III: four 1.6 mm '
    'solder pins on a diamond 2.38 mm from the centre (all one net), 11.5 mm body with a 13.4 mm flange, 19 mm above '
    'the board. Colour by suffix (-0 black, -2 red, -4 yellow, -6 blue). Cal Test drawing CT3151 rev K.',
    'banana jack 4mm safety cal test vertical', 'through_hole', items, -8.3, 8.3))

# Johnson / Cinch 105-075x-001 tip jack for 2 mm (.080") probes, horizontal PCB mount: two pins on 10.16 mm (the
# pattern of the 2020 board; the vendor drawing is only available on request), body 10.5 x 4.0 x 5.2 mm
items = [pad_tht(1, 0, 0, 2.2, 1.4, 'rect'), pad_tht(1, 10.16, 0, 2.2, 1.4)]
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-0.2, -2.0, 10.3, 2.0, layer, w))
items.append(fp_circle(-0.2, 0, 1.0, 'F.Fab', 0.1))
items += [fp_rect(-0.45, -2.25, 10.55, 2.25, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 5.08, -3.0, 'F.Fab', 0.7, 0.1), model(MODEL + 'TipJack_Johnson_105-075x.wrl')]
write_fp('TipJack_Johnson_105-075x_Horizontal_P10.16mm', footprint(
    'TipJack_Johnson_105-075x_Horizontal_P10.16mm',
    'Cinch / Johnson 105-075x-001 insulated tip jack for 2 mm (0.080 in) test probes, horizontal PCB mount, 5 A: two '
    'solder pins on 10.16 mm (both pad 1), body 10.5 x 4.0 x 5.2 mm with the opening at the pin-1 end. Pin spacing '
    'follows the TBD100x100t board; Cinch supplies the drawing on request, so verify before use.',
    'tip jack test probe johnson cinch', 'through_hole', items, -3.5, 3.5))

# Bourns MF-R110 radial PPTC: 5.1 mm lead spacing, 0.51 mm leads, 8.9 x 14 mm disc 3 mm thick (MF-R datasheet style 1)
items = [pad_tht(1, -2.55, 0, 1.6, 0.9, 'rect'), pad_tht(2, 2.55, 0, 1.6, 0.9)]
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-4.45, -1.5, 4.45, 1.5, layer, w))
items += [fp_rect(-4.7, -1.75, 4.7, 1.75, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 0, -2.6, 'F.Fab', 0.7, 0.1), model(MODEL + 'Fuse_Bourns_MF-R110.wrl')]
write_fp('Fuse_Bourns_MF-R110', footprint(
    'Fuse_Bourns_MF-R110',
    'Bourns MF-R110 radial PTC resettable fuse (1.1 A hold, 30 V): leads 0.51 mm on 5.1 mm, disc 8.9 mm wide, '
    '14 mm tall, 3 mm thick standing above the pads. MF-R series datasheet, style 1.',
    'pptc polyfuse resettable bourns mf-r', 'through_hole', items, -3.5, 3.5))

# API Delevan 4211R-29 axial ferrite bead (228 ohm at 25 MHz): 3.5 mm dia x 13.84 mm body on 0.8 mm leads, laid
# horizontally on 20.32 mm (the 2020 board used 27.84 mm)
items = [pad_tht(1, 0, 0, 1.8, 1.0, 'rect'), pad_tht(2, 20.32, 0, 1.8, 1.0)]
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(10.16 - 6.92, -1.75, 10.16 + 6.92, 1.75, layer, w))
items += [fp_line(1.1, 0, 10.16 - 6.92, 0, 'F.SilkS', 0.12), fp_line(10.16 + 6.92, 0, 19.2, 0, 'F.SilkS', 0.12),
          fp_rect(-1.2, -2.0, 21.52, 2.0, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 10.16, -2.8, 'F.Fab', 0.7, 0.1), model(MODEL + 'FerriteBead_Delevan_4211R.wrl')]
write_fp('FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm', footprint(
    'FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm',
    'API Delevan 4211R-29 axial ferrite bead, 228 ohm at 25 MHz: 3.51 mm dia x 13.84 mm body on 0.8 mm leads, '
    'horizontal on 20.32 mm. Body size from the distributor listing (the Delevan drawing was not reachable).',
    'ferrite bead axial delevan 4211r', 'through_hole', items, -3.5, 3.5))

# Same Sky (CUI) TB001-500-04 screw terminal block, 4 poles on 5.0 mm (TB001-500 datasheet): 1.3 mm holes, pin 1 at
# the origin, body 20 x 9 x 12.5 mm with the pins 5 mm from the back and the wire entry toward +Y
items = []
for i in range(4):
    items.append(pad_tht(i + 1, 5.0 * i, 0, 2.2, 1.3, 'rect' if i == 0 else 'circle'))
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-2.5, -5.0, 17.5, 4.0, layer, w))
for i in range(4):
    items.append(fp_circle(5.0 * i, -1.0, 1.6, 'F.Fab', 0.1))                              # screw heads
items += [fp_rect(-2.75, -5.25, 17.75, 4.25, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 7.5, -6.2, 'F.Fab', 0.8, 0.12), model(MODEL + 'TerminalBlock_TB001-500-04.wrl')]
write_fp('TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm', footprint(
    'TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm',
    'Same Sky (CUI Devices) TB001-500-04 4-pole screw terminal block, 5.0 mm pitch, 22-12 AWG, M3 screws: 1.0 mm pins '
    'in 1.3 mm holes, pin 1 at the origin, 20 x 9 mm body 12.5 mm tall, pins 5 mm from the back edge, wire entry '
    'toward +Y. TB001-500 datasheet 09/12/2024; -04BE is the blue one.',
    'terminal block screw 5mm cui same sky tb001', 'through_hole', items, -6.5, 5.5))

# --- Bourns RLB0914 radial inductor (RLB datasheet): 8.7 mm dia x 12 mm body, 0.65 mm leads on 5.0 mm ---------------
items = [pad_tht(1, 0, 0, 2.2, 1.1, 'rect'), pad_tht(2, 5.0, 0, 2.2, 1.1),
         fp_circle(2.5, 0, 4.35, 'F.Fab', 0.1), fp_circle(2.5, 0, 4.5, 'F.SilkS', 0.12), fp_circle(2.5, 0, 4.7, 'F.CrtYd', 0.05),
         fp_text('${REFERENCE}', 2.5, -5.8, 'F.Fab', 0.8, 0.12), model(MODEL + 'L_Radial_Bourns_RLB0914.wrl')]
write_fp('L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914', footprint(
    'L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914',
    'Bourns RLB0914 series radial power inductor (e.g. RLB0914-100KL, 10 uH, 2.7 A, 48 mOhm): 8.7 +/-0.5 mm dia, '
    '12 +/-1 mm tall, 0.65 mm leads on 5.0 mm. RLB series datasheet. Same pad pattern as the stock Fastron 07HCP '
    'footprint, with the 12 mm body for the model.', 'inductor radial bourns rlb0914 power', 'through_hole', items, -6, 6))

# --- Same Sky CMS-160925-078S-67 micro speaker, 16 x 9 x 2.5 mm, spring contacts (CMS-160925-078X-67 datasheet
#     04/21/2025): recommended pads 2.4 x 0.9 mm centred 1.55 mm either side of the long axis (3.1 mm apart), 7.45 mm
#     from the centre at the contact end; frame 16 x 9 with four corner ears, cone opening 13.2 x 6.6. Long axis along X,
#     contacts at +X.
items = [pad_smd(1, 7.45, -1.55, 0.9, 2.4), pad_smd(2, 7.45, 1.55, 0.9, 2.4)]              # 1 = (-), 2 = (+)
for layer, w in (('F.Fab', 0.1), ('F.SilkS', 0.12)):
    items.append(fp_rect(-8.0, -4.5, 8.0, 4.5, layer, w))
items.append(fp_rect(-6.6, -3.3, 6.6, 3.3, 'F.Fab', 0.1))                                      # cone opening
for x in (-7.3, 7.3):
    for y in (-3.9, 3.9):
        items.append(fp_circle(x, y, 0.4, 'F.Fab', 0.1))                                       # corner ears
items += [fp_text('-', 6.3, -1.55, 'F.Fab', 0.6, 0.1), fp_text('+', 6.3, 1.55, 'F.Fab', 0.6, 0.1),
          fp_rect(-8.25, -4.75, 8.25, 4.75, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 0, -5.6, 'F.Fab', 0.8, 0.12),
          model(MODEL + 'Speaker_SameSky_CMS-160925-078S.wrl')]   # vendor STEP re-exported by tools/build_models.py
write_fp('Speaker_SameSky_CMS-160925-078S', footprint(
    'Speaker_SameSky_CMS-160925-078S',
    'Same Sky (CUI Devices) CMS-160925-078S-67 micro speaker, 16 x 9 x 2.5 mm, 8 ohm, 0.7 W, IPX7 face, spring '
    'contacts: two 2.4 x 0.9 mm pads 3.1 mm apart at the +X end (pad 1 = -, pad 2 = +), contacts 1.2 x 0.8 mm, 3.8 mm '
    'free / 2.5 mm working height. Pad layout and outline from the CMS-160925-078X-67 datasheet; 3D model from the '
    'vendor STEP (lib/vendor/sameSky).', 'speaker micro same sky cui cms-160925 spring contacts', 'smd', items, -6, 6))

# --- M3 hex standoff, 6 mm (mechanical, used to stand boards off in the parts preview) ----------------------------
items = [pad_npth(0, 0, 3.2), fp_circle(0, 0, 3.0, 'F.Fab', 0.1), fp_circle(0, 0, 3.3, 'F.CrtYd', 0.05),
         fp_text('${REFERENCE}', 0, -4.5, 'F.Fab', 0.6, 0.1), model(MODEL + 'Standoff_M3_H6mm.wrl')]
write_fp('Standoff_M3_H6mm', footprint(
    'Standoff_M3_H6mm', 'M3 clearance hole with a 6 mm brass hex standoff (5.5 mm across flats) and screw as the 3D model.',
    'standoff m3 mounting hole', 'through_hole', items, -6, 6))

# --- Optocouplers with logic output (stock DIP footprints and 3D models) -----
def opto_symbol(name, ref, anode, cathode, vcc, vo, gnd, ncs, footprint, datasheet, desc, keywords, fp_filters):
    """Opto-isolator with an LED input (left), a dashed isolation barrier and an inverting open-collector output
    (right). ncs = list of no-connect pin numbers, kept as hidden unconnected pins along the bottom edge."""
    W, H = 12.7, 15.24
    g = []
    def poly(pts, width=0.254, dash=False, fill='none'):
        g.append('(polyline (pts ' + ' '.join(f'(xy {f(x)} {f(y)})' for x, y in pts) +
                 f') (stroke (width {width}) (type {"dash" if dash else "default"})) (fill (type {fill})))')
    g.append(f'(rectangle (start {f(-W/2)} {f(H/2)}) (end {f(W/2)} {f(-H/2)}) (stroke (width 0.254) (type default)) (fill (type background)))')
    poly([(-6.35, 2.54), (-3.81, 2.54), (-3.81, 1.27)])                         # anode lead
    poly([(-4.83, 1.27), (-2.79, 1.27), (-3.81, -0.76), (-4.83, 1.27)], fill='outline')   # LED triangle
    poly([(-4.83, -0.76), (-2.79, -0.76)])                                       # cathode bar
    poly([(-3.81, -0.76), (-3.81, -2.54), (-6.35, -2.54)])                      # cathode lead
    for dy in (0.9, 0.0):                                                        # light arrows toward the detector
        poly([(-2.3, dy - 0.3), (-0.9, dy - 0.3)], 0.152)
        poly([(-1.4, dy + 0.1), (-0.9, dy - 0.3), (-1.4, dy - 0.7)], 0.152)
    poly([(0, 6.35), (0, -6.35)], 0.152, dash=True)                              # isolation barrier
    poly([(1.27, 1.78), (1.27, -1.78), (4.06, 0), (1.27, 1.78)], fill='outline')  # amplifier / inverter
    g.append('(circle (center 4.5 0) (radius 0.44) (stroke (width 0.152) (type default)) (fill (type none)))')
    poly([(4.94, 0), (6.35, 0)])                                                 # VO lead
    pins = [pin(anode, 'A', 'passive', -(W / 2 + 2.54), 2.54, 0), pin(cathode, 'K', 'passive', -(W / 2 + 2.54), -2.54, 0),
            pin(vcc, 'VCC', 'power_in', W / 2 + 2.54, 5.08, 180), pin(vo, 'VO', 'open_collector', W / 2 + 2.54, 0, 180),
            pin(gnd, 'GND', 'power_in', W / 2 + 2.54, -5.08, 180)]
    for i, n in enumerate(ncs):
        pins.append(pin(n, 'NC', 'no_connect', -2.54 * (len(ncs) - 1) / 2 + 2.54 * i, -(H / 2 + 2.54), 90)
                    .replace('(length 2.54)', '(length 2.54) (hide yes)', 1))        # hidden, like stock NC pins
    props = [prop('Reference', ref, -W / 2, H / 2 + 1.27, justify='left'), prop('Value', name, -W / 2, -H / 2 - 3.81, justify='left'),
             prop('Footprint', footprint, 0, -H / 2 - 6.35, hide=True), prop('Datasheet', datasheet, 0, -H / 2 - 8.89, hide=True),
             prop('Description', desc, 0, -H / 2 - 11.43, hide=True), prop('ki_keywords', keywords, 0, 0, hide=True),
             prop('ki_fp_filters', fp_filters, 0, 0, hide=True)]
    return ('(symbol "%s" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)\n\t%s\n'
            '\t(symbol "%s_0_1"\n\t\t%s\n\t)\n\t(symbol "%s_1_1"\n\t\t%s\n\t)\n\t(embedded_fonts no)\n)'
            % (name, '\n\t'.join(props), name, '\n\t\t'.join(g), name, '\n\t\t'.join(pins)))

# Sharp PC900V (PC900V0NSZXF): 6-pin DIP, 7.12 x 6.5 mm body, 7.62 mm row, 2.54 mm pitch (Sharp sheet D2-A05302EN).
symbols.append(opto_symbol(
    'PC900V', 'U', '1', '2', '6', '4', '5', ['3'],
    'Package_DIP:DIP-6_W7.62mm', 'https://global.sharp/products/device/lineup/data/pdf/datasheet/pc900v0nszxf_e.pdf',
    'Sharp PC900V OPIC photocoupler, 6-pin DIP: IRED input, digital open-collector output (normal OFF, output goes '
    'low with LED current), TTL/LSTTL compatible, VCC 3-15 V, 5 kV isolation; the classic MIDI-in optocoupler. '
    'Pins 1 A, 2 K, 3 NC, 4 VO, 5 GND, 6 VCC.', 'optocoupler photocoupler opic midi sharp', 'DIP*W7.62mm*'))

# Toshiba TLP2962: 8-pin DIP (11-10C4S), 9.66 x 6.4 mm body, 7.62 mm row (Toshiba sheet 2016-12-14 rev 4.0).
symbols.append(opto_symbol(
    'TLP2962', 'U', '2', '3', '8', '6', '5', ['1', '4', '7'],
    'Package_DIP:DIP-8_W7.62mm', 'https://toshiba.semicon-storage.com/info/TLP2962_datasheet_en_20161214.pdf',
    'Toshiba TLP2962 high-speed photocoupler, 8-pin DIP: IRED input, inverting open-collector photo-IC output '
    '(LED on = output low), 15 MBd, VCC 2.7-5.5 V, 5 mA threshold, internal Faraday shield (20 kV/us CMTI), '
    '5 kVrms isolation. Pins 2 A, 3 K, 5 GND, 6 VO, 8 VCC; 1, 4, 7 NC.',
    'optocoupler photocoupler high speed toshiba', 'DIP*W7.62mm*'))

# === SP21 main board 837-11814 'IC BD COMMANDER C' ========================================================================
# Footprints measured on the board (iFixRetro IMG_1440, rectified to board mm at 20 px/mm by the TechDocs research tools;
# the photo itself is third-party and stays out of this repository). Hole centres found by template matching and fitted
# to the nominal grid (least squares, separate x / y scale); mechanical holes mapped into the fitted grid frame.

def silk_broken(x0, y0, x1, y1, keepout, layer='F.SilkS', w=0.12, gap=0.2):
    """An axis-aligned silk line, split where it would cross any keep-out box (x0, y0, x1, y1) grown by gap."""
    vert = x0 == x1
    a, b = (y0, y1) if vert else (x0, x1)
    cuts = []
    for kx0, ky0, kx1, ky1 in keepout:
        if vert and kx0 - gap <= x0 <= kx1 + gap:
            cuts.append((ky0 - gap, ky1 + gap))
        elif not vert and ky0 - gap <= y0 <= ky1 + gap:
            cuts.append((kx0 - gap, kx1 + gap))
    segs, s = [], a
    for c0, c1 in sorted(cuts):
        if c1 <= s or c0 >= b:
            continue
        if c0 > s:
            segs.append((s, c0))
        s = max(s, c1)
    if s < b:
        segs.append((s, b))
    if vert:
        return [fp_line(x0, s0, x1, s1, layer, w) for s0, s1 in segs]
    return [fp_line(s0, y0, s1, y1, layer, w) for s0, s1 in segs]


def roundrect_slot(num, x, y, dw, dh, pw, ph):
    return (f'(pad "{num}" thru_hole roundrect (at {f(x)} {f(y)}) (size {f(pw)} {f(ph)}) (drill oval {f(dw)} {f(dh)})'
            f' (layers "*.Cu" "*.Mask") (remove_unused_layers no) (roundrect_rratio 0.25) (uuid "{U()}"))')


# CN1, the unpopulated cartridge slot: 2 x 67 contacts (A, B) at 1.0 mm, each row split into two columns 2.0 mm apart
# with the even pins staggered half a pitch, so four columns at x -3 (B odd), -1 (B even), +1 (A odd), +3 (A even) and
# pin n at y (n - 1) - 36.5, plus 7 mm after pin 36 (an 8 mm key gap). Fitted on 112 of the holes: x rms 0.02 mm, y rms
# 0.06 mm, local photo scale 0.985 / 0.988, so the nominal 1.0 / 2.0 mm grid holds. Every fifth pin (5, 10 ... 65 on both
# rows) has a large ring on the board. Mechanical holes, placed with 180-degree symmetry about the grid centre (each pair
# agreed within 0.2 mm): Ø3.5 plated holes on the centre line +/-46.05, Ø2.5 at +/-41.25, plated 2.2 x 3.7 slots at
# (-3.2, -40.6) / (+3.2, +40.6) and two in the key gap at (+/-3.2, +2.5), 0.9 x 4.7 slots at (+4.45, -40.4) / (-4.45, +40.4).
# Pad sizes and the small-hole drill are ESTIMATED from the rings. Counts and pitch agree with the Saturn VA0.5
# reproduction's CART_SLOT (checked as numbers only; nothing taken from that CERN-OHL-S file).
def cn1_slot():
    items = []
    keep = []
    col = {('B', 1): -3.0, ('B', 0): -1.0, ('A', 1): 1.0, ('A', 0): 3.0}
    for row in 'AB':
        for n in range(1, 68):
            x = col[(row, n % 2)]
            y = (n - 1) + (7.0 if n >= 37 else 0.0) - 36.5
            big = n % 5 == 0
            size = 1.7 if big else 1.0
            items.append(pad_tht(f'{row}{n}', x, y, size, 0.6, 'rect' if (row, n) == ('A', 1) else 'circle'))
    mech = [(0, -46.05, 3.5, 4.4), (0, 46.05, 3.5, 4.4), (0, -41.25, 2.5, 3.2), (0, 41.25, 2.5, 3.2)]
    for x, y, d, pd in mech:
        items.append(pad_tht('MP', x, y, pd, d))
        keep.append((x - pd / 2, y - pd / 2, x + pd / 2, y + pd / 2))
    for x, y in ((-3.2, -40.6), (3.2, 40.6), (-3.2, 2.5), (3.2, 2.5)):
        items.append(roundrect_slot('MP', x, y, 2.2, 3.7, 2.9, 4.6))
        keep.append((x - 1.45, y - 2.3, x + 1.45, y + 2.3))
    for x, y in ((4.45, -40.4), (-4.45, 40.4)):
        items.append(slot_pad('MP', x, y, 0.9, 4.7))
        keep.append((x - 0.9, y - 2.8, x + 0.9, y + 2.8))
    X, Y = 4.6, 49.75
    items.append(fp_rect(-X, -Y, X, Y, 'F.Fab', 0.1))
    for x0, y0, x1, y1 in ((-X, -Y, -X, Y), (X, -Y, X, Y), (-X, -Y, X, -Y), (-X, Y, X, Y)):
        items += silk_broken(x0, y0, x1, y1, keep)
    items.append(f'(fp_poly (pts (xy 5.25 -36.5) (xy 6.0 -36.95) (xy 6.0 -36.05)) (stroke (width 0.1) (type solid)) '
                 f'(fill yes) (layer "F.SilkS") (uuid "{U()}"))')                       # pin-1 arrow, as on the board
    for text, x, y in (('A2', 7.9, -40.6), ('A1', 6.65, -40.6), ('B2', -6.5, -40.6), ('B1', -7.7, -40.6),
                       ('A66', 7.5, 47.3), ('A67', 6.2, 47.3), ('B66', -6.3, 47.3), ('B67', -7.7, 47.3)):
        items.append(fp_text(text, x, y, 'F.SilkS', 0.8, 0.12, 270))
    items.append(fp_rect(-8.6, -50.25, 8.6, 50.25, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15, 90))
    name = 'Sega_Cartridge_Slot_2x67_P1.00mm_Staggered_SP21_CN1'
    write_fp(name, footprint(
        name, 'Sega Super Prologue 21 main board (837-11814) CN1, the unpopulated cartridge slot: 2 x 67 contacts (A1-A67, '
        'B1-B67) at 1.0 mm, each row in two columns 2.0 mm apart with the even pins staggered (columns B odd, B even, A odd, '
        'A even at x -3, -1, +1, +3), an 8 mm key gap after pin 36; origin at the grid centre (pins 1 at y -36.5, 67 at '
        '+36.5). Plated mounting holes and slots (pads MP) at the ends and in the key gap. MEASURED on a board photo '
        '(hole grid rms 0.02 / 0.06 mm); pad sizes and drills ESTIMATED.', 'sega sp21 saturn cartridge slot card edge 134',
        'through_hole', items, -51.0, 51.0))


cn1_slot()


def fp_arc(start, mid, end, layer, w=0.1):
    return (f'(fp_arc (start {f(start[0])} {f(start[1])}) (mid {f(mid[0])} {f(mid[1])}) (end {f(end[0])} {f(end[1])})'
            f' (stroke (width {f(w)}) (type solid)) (layer "{layer}") (uuid "{U()}"))')


def keyhole_cut(xc, s):
    """A keyhole cut-out on Edge.Cuts: a 3.7 x 1.95 mm head at |y| 25.9-27.85 and a 1.9 mm neck ending in a
    semicircle at |y| 24.0; s = -1 for the pin-1 end, +1 for the other."""
    pts = [(xc - 1.85, 27.85), (xc + 1.85, 27.85), (xc + 1.85, 25.9), (xc + 0.95, 25.9), (xc + 0.95, 24.95)]
    pts2 = [(xc - 0.95, 24.95), (xc - 0.95, 25.9), (xc - 1.85, 25.9), (xc - 1.85, 27.85)]
    out = [fp_line(a[0], s * a[1], b[0], s * b[1], 'Edge.Cuts', 0.1) for a, b in zip(pts, pts[1:])]
    out.append(fp_arc((xc + 0.95, s * 24.95), (xc, s * 24.0), (xc - 0.95, s * 24.95), 'Edge.Cuts'))
    out += [fp_line(a[0], s * a[1], b[0], s * b[1], 'Edge.Cuts', 0.1) for a, b in zip(pts2, pts2[1:])]
    return out


# CN11, an unpopulated 100-hole footprint beside the SH-1 (board text 'CN11', ink stamp '660306'): 2 x 50 at 1.0 mm, each row
# in two columns 2.0 mm apart with the even pins staggered, four columns 1.5 mm apart. Drawn with pin 1 at the top, so it
# sits on the board at 180 degrees (the board has A1 / B1 at the lower end): columns x -2.25 (B odd), -0.75 (B even), +0.75
# (A odd), +2.25 (A even), pin n at y (n - 1) - 24.5. All 100 holes fitted: x rms 0.03 mm, y rms 0.16 mm (small, soft
# holes), photo scale 0.999 / 1.007, so 1.0 / 1.5 mm rather than inch steps. Two keyhole cut-outs 8.4 mm to the side,
# heads outward; silk outline as printed (x -3.35 to +14.5, y +/-27.9). Pad size and drill ESTIMATED.
def cn11_fp():
    items = []
    col = {('B', 1): -2.25, ('B', 0): -0.75, ('A', 1): 0.75, ('A', 0): 2.25}
    for row in 'AB':
        for n in range(1, 51):
            items.append(pad_tht(f'{row}{n}', col[(row, n % 2)], (n - 1) - 24.5, 1.0, 0.6,
                                 'rect' if (row, n) == ('A', 1) else 'circle'))
    xk = 8.4
    for s in (-1, 1):
        items += keyhole_cut(xk, s)
    keep = [(xk - 1.85, s * 27.85 if s < 0 else 23.95, xk + 1.85, -23.95 if s < 0 else 27.85) for s in (-1, 1)]
    X0, X1, Y = -3.35, 14.5, 27.9
    items.append(fp_rect(X0, -Y, X1, Y, 'F.Fab', 0.1))
    for x0, y0, x1, y1 in ((X0, -Y, X0, Y), (X1, -Y, X1, Y), (X0, -Y, X1, -Y), (X0, Y, X1, Y)):
        items += silk_broken(x0, y0, x1, y1, keep)
    for (a, b), x in zip((('A2', 'A50'), ('A1', 'A49'), ('B2', 'B50'), ('B1', 'B49')), (2.25, 0.75, -0.75, -2.25)):
        items.append(fp_text(a, x, -29.3, 'F.SilkS', 0.7, 0.1, 90))
        items.append(fp_text(b, x, 29.3, 'F.SilkS', 0.7, 0.1, 90))
    items.append(fp_rect(-3.85, -28.4, 15.0, 28.4, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 5.5, 0, 'F.Fab', 1.0, 0.15, 90))
    name = 'Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11'
    write_fp(name, footprint(
        name, 'Sega Super Prologue 21 main board (837-11814) CN11, an unpopulated 100-hole connector footprint: 2 x 50 '
        '(A1-A50, B1-B50) at 1.0 mm, each row in two columns 2.0 mm apart with the even pins staggered, columns 1.5 mm '
        'apart (B odd, B even, A odd, A even at x -2.25, -0.75, +0.75, +2.25), origin at the grid centre, pin 1 at the top '
        '(place at 180 degrees to match the board); two keyhole cut-outs on Edge.Cuts 8.4 mm to the side. MEASURED on a '
        'board photo (x rms 0.03, y rms 0.16 mm); pad size and drill ESTIMATED.', 'sega sp21 saturn connector 100 keyhole',
        'through_hole', items, -31.0, 31.0))


cn11_fp()


# IC20, the Sega 315-5746 (Saturn clock PLL): no drawing exists; read on the board photo. About 7 x 7 mm with 10 lead
# positions a side at 0.65 mm. Sides 1 and 3 (pins 1-6, 15-20) carry 3 leads, two ~1.0 mm tabs, 3 leads; sides 2 and 4
# (pins 7-14, 21-28) carry 4 leads, one tab, 4 leads: 28 leads and 6 tabs (T1-T6, function unknown; numbered
# counter-clockwise from the pin-1 side). About 10.6 mm over the leads. Pin 1 by the body's index dot (top left on the
# board), numbering counter-clockwise skipping the tabs. The 34-pad count agrees with the Saturn VA0.5 reproduction
# (checked as a number only). Pads 0.4 / 1.05 x 1.9 mm at +/-4.65 (our choice for the estimated lead tips at ~5.3).
def pll_5746_fp():
    c, L = 4.65, 1.9
    items = []
    def pad(num, x, y, horiz, w):
        sx, sy = (L, w) if horiz else (w, L)
        items.append(f'(pad "{num}" smd roundrect (at {f(x)} {f(y)}) (size {f(sx)} {f(sy)}) (layers "F.Cu" "F.Paste" "F.Mask")'
                     f' (roundrect_rratio 0.25) (uuid "{U()}"))')
    n = 1
    for y in (-2.925, -2.275, -1.625):
        pad(n, -c, y, True, 0.4); n += 1
    pad('T1', -c, -0.65, True, 1.05); pad('T2', -c, 0.65, True, 1.05)
    for y in (1.625, 2.275, 2.925):
        pad(n, -c, y, True, 0.4); n += 1
    for x in (-2.925, -2.275, -1.625, -0.975):
        pad(n, x, c, False, 0.4); n += 1
    pad('T3', 0, c, False, 1.05)
    for x in (0.975, 1.625, 2.275, 2.925):
        pad(n, x, c, False, 0.4); n += 1
    for y in (2.925, 2.275, 1.625):
        pad(n, c, y, True, 0.4); n += 1
    pad('T4', c, 0.65, True, 1.05); pad('T5', c, -0.65, True, 1.05)
    for y in (-1.625, -2.275, -2.925):
        pad(n, c, y, True, 0.4); n += 1
    for x in (2.925, 2.275, 1.625, 0.975):
        pad(n, x, -c, False, 0.4); n += 1
    pad('T6', 0, -c, False, 1.05)
    for x in (-0.975, -1.625, -2.275, -2.925):
        pad(n, x, -c, False, 0.4); n += 1
    assert n == 29
    b = 3.5
    items.append(f'(fp_poly (pts (xy {f(-b + 1)} {f(-b)}) (xy {f(b)} {f(-b)}) (xy {f(b)} {f(b)}) (xy {f(-b)} {f(b)}) (xy {f(-b)} '
                 f'{f(-b + 1)})) (stroke (width 0.1) (type solid)) (fill no) (layer "F.Fab") (uuid "{U()}"))')
    s = 3.61
    for x0, y0, x1, y1 in ((-s, -s, -3.25, -s), (s, -s, 3.25, -s), (s, -s, s, -3.25), (s, s, 3.25, s), (s, s, s, 3.25),
                           (-s, s, -3.25, s), (-s, s, -s, 3.25), (-s, -s, -s, -3.25)):
        items.append(fp_line(x0, y0, x1, y1, 'F.SilkS'))
    items.append(f'(fp_poly (pts (xy -4.4 -3.45) (xy -4.7 -3.75) (xy -4.1 -3.75)) (stroke (width 0.1) (type solid)) '
                 f'(fill yes) (layer "F.SilkS") (uuid "{U()}"))')
    items.append(fp_rect(-5.85, -5.85, 5.85, 5.85, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746.wrl'))
    name = 'QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746'
    write_fp(name, footprint(
        name, 'Sega 315-5746 (Saturn clock PLL; Super Prologue 21 main board IC20): about 7 x 7 mm, 0.65 mm pitch, 10 '
        'positions a side; pins 1-6 / 15-20 sides: 3 leads, tabs, 3 leads; pins 7-14 / 21-28 sides: 4 leads, tab, 4 leads; '
        'tabs T1-T6 (function unknown). ESTIMATED from a board photo (lead span about 10.6 mm); no maker drawing exists.',
        'sega saturn 315-5746 pll qfp', 'smd', items, -6.9, 6.9))


pll_5746_fp()


# Hitachi TTP-50D, 400 mil 50-pin TSOP II (HM5241605 data sheets: ADE-203-186 Rev. 0.3 in the 1994 Graphic Memory Data
# Book, p.49, and ADE-203-381B, p.52): body 20.95 x 10.16 mm, 11.76 +/-0.2 mm over the leads, 0.8 mm pitch, 0.27 mm leads,
# 0.5 mm foot, 1.2 mm max. Pads as KiCad's TSOP-II-54_22.2x10.16mm (same 400 mil lead form): 1.5 x 0.45 mm at +/-5.75.
so_footprint('TSOP-II-50_10.16x20.95mm_P0.8mm_Hitachi_TTP-50D', 50, 10.16, 20.95, 5.75, 1.5, 0.45, 0.8,
             'TSOP-II-50, 400 mil: 10.16 x 20.95 mm body, 11.76 mm over the leads, 0.8 mm pitch, 1.2 mm max (Hitachi TTP-50D, '
             'HM5241605 data sheets). Pads as KiCad TSOP-II-54_22.2x10.16mm.', 'TSOP TSOP-II 50 400mil Hitachi TTP-50D HM5241605',
             'TSOP-II-50_10.16x20.95mm_P0.8mm_Hitachi_TTP-50D')

# Hitachi CP-40DA, 400 mil 40-pin SOJ (HM514270C data sheet ADE-203-365A, p.26): body 25.80 x 10.16 mm, 11.18 mm over the
# leads, J-leads touching at 9.40 +/-0.25 mm, 1.27 mm pitch, 3.50 mm tall on 0.8. The Hyundai HY514260 'JC' package (1993
# sheet, package page) lies inside those figures, so the footprint serves both. All 40 positions are populated. Pads as
# KiCad's SOJ-44_10.16x28.575mm (JEDEC MS-027, same 400 mil J-lead): 2.15 x 0.6 mm at +/-4.95.
so_footprint('SOJ-40_10.16x25.8mm_P1.27mm_Hitachi_CP-40DA', 40, 10.16, 25.8, 4.95, 2.15, 0.6, 1.27,
             'SOJ-40, 400 mil: 10.16 x 25.80 mm body, J-leads 9.40 mm apart at the board, 1.27 mm pitch, 3.5 mm tall (Hitachi '
             'CP-40DA, HM514270C data sheet; Hyundai HY514260 JC within it). Pads as KiCad SOJ-44_10.16x28.575mm.',
             'SOJ SOJ40 400mil Hitachi CP-40DA HM514270 HY514260', 'SOJ-40_10.16x25.8mm_P1.27mm_Hitachi_CP-40DA')

# Hitachi FP-64B (the FS suffix in Hitachi's ordering tables, e.g. the HD404708/709 in the 1989 4-bit microcomputer data
# book #U76, whose p.20 has the drawing): 20 x 14 mm body, 24.8 x 18.8
# +/-0.4 mm over the leads, 19 + 13 leads a side at 1.0 mm, 0.35 mm leads, 1.2 mm foot, 2.9 mm max. Pads 2.1 x 0.55 mm from
# 0.3 mm inside the heel to 0.5 mm past the tip (also covering FP-64, the 25.6 x 19.6 mm variant with a 1.7 mm foot).
# Hitachi FP-64, the same 20 x 14 mm body and numbering with longer leads (data book #U76 p.19): 25.6 x 19.6 +/-0.4 mm over
# the leads, 1.7 +/-0.3 mm foot. The SP21 main board's 315-5744 (HD404920FS) measures as FP-64 on the photo (19.7 mm toe to
# toe across the long rows, a method that reads 0.3-0.95 mm short on the SH-2s), against the FS = FP-64B suffix rule.
# Pads 2.5 x 0.55 mm from 0.3 mm inside the heel to 0.5 mm past the tip.
qfp_footprint('QFP-64_14x20mm_P1.0mm_Hitachi_FP-64', 19, 13, 1.0, 14.0, 20.0, 9.05, 12.05, 2.5, 0.55,
              'QFP-64, 14 x 20 mm, 1.0 mm pitch, 19 + 13 leads a side (Hitachi FP-64: 25.6 x 19.6 mm over the leads, 1.7 mm '
              'foot, 2.9 mm max; 4-bit microcomputer data book #U76 p.19).',
              'QFP-64 FP-64 Hitachi HD404920 SMPC 315-5744', 'QFP-64_14x20mm_P1.0mm_Hitachi_FP-64')
qfp_footprint('QFP-64_14x20mm_P1.0mm_Hitachi_FP-64B', 19, 13, 1.0, 14.0, 20.0, 8.9, 11.95, 2.1, 0.55,
              'QFP-64, 14 x 20 mm, 1.0 mm pitch, 19 + 13 leads a side (Hitachi FP-64B: 24.8 x 18.8 mm over the leads, 2.9 mm max; '
              '4-bit microcomputer data book #U76 p.20). Lands also fit FP-64 (25.6 x 19.6 mm).',
              'QFP-64 FP-64B Hitachi', 'QFP-64_14x20mm_P1.0mm_Hitachi_FP-64B')


# Epson SG-615P SMD crystal oscillator (Epson quartz catalogue 1999 p.30; SPXO catalogue 2006 p.33): 14.0 x 8.65 mm, 4.7 mm
# max, J-leads 5.08 mm apart along the body and 7.62 mm across; Epson's land: 1.3 x 3.0 mm pads on 5.08 x 8.8 mm centres.
# Pin 1 OE (lower left in Epson's top view, by the index notch), 2 GND, 3 OUT, 4 VDD. Same frame as the SG-531P footprint.
def sg615_fp():
    items = [pad_smd(n, x, y, 1.3, 3.0) for n, x, y in (('1', -2.54, 4.4), ('2', 2.54, 4.4), ('3', 2.54, -4.4), ('4', -2.54, -4.4))]
    items += [fp_rect(-7.0, -4.325, 7.0, 4.325, 'F.Fab'), fp_line(-7.0, 3.325, -6.0, 4.325, 'F.Fab')]
    keep = [(x - 0.65, y - 1.5, x + 0.65, y + 1.5) for x in (-2.54, 2.54) for y in (-4.4, 4.4)]
    for x0, y0, x1, y1 in ((-7.11, -4.44, 7.11, -4.44), (-7.11, 4.44, 7.11, 4.44), (-7.11, -4.44, -7.11, 4.44), (7.11, -4.44, 7.11, 4.44)):
        items += silk_broken(x0, y0, x1, y1, keep)
    items += [fp_line(-4.2, 3.4, -4.2, 5.4, 'F.SilkS', 0.3),
              fp_rect(-7.35, -6.15, 7.35, 6.15, 'F.CrtYd', 0.05),
              fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15),
              fp_text('1 OE 2 GND 3 OUT 4 VDD', 0, 1.8, 'F.Fab', 0.6, 0.1),
              model(MODEL + 'Oscillator_SG-615P.wrl')]
    name = 'Oscillator_SeikoEpson_SG-615P'
    write_fp(name, footprint(name, 'Seiko Epson SG-615P SMD crystal oscillator, 14.0 x 8.65 x 4.7 mm max, four J-leads on 5.08 x '
                             '7.62 mm; Epson land pattern (1.3 x 3.0 mm pads, 5.08 x 8.8 mm centres). Pin 1 OE, 2 GND, 3 OUT, 4 VDD. '
                             'Epson quartz crystal catalogue (1999) p.30.', 'oscillator SG-615 SG-615P Epson SMD', 'smd', items, -7.1, 7.1))


# 3M MDR (Mini D Ribbon, 'half-pitch') 102-series 50-position right-angle shielded receptacle, TS-0531-B sheets 2-3: four
# tail rows 1.90 mm apart at 1.27 mm (positions 1-25 alternate between the two rear rows, 26-50 between the two front rows,
# 26 behind 1), Ø0.70 mm holes; mounting holes 46.50 mm apart on the second row from the rear (the origin), plated Ø2.60
# for the ground lock (a 4-40 screw lock wants Ø3.2); front tail row at most 4.8 mm from the board edge, flange face 8.6
# mm ahead of the mounting holes. Mating face toward -Y, position 1 at the left seen from above (the right seen from the
# connector side). A candidate for the SP21 main board's CN501 / CN502, whose tails are hidden under their shells.
def mdr50_fp():
    items, keep = [], []
    for p in range(1, 26):
        x = -15.24 + (p - 1) * 1.27
        items.append(pad_tht(str(p), x, 1.9 if p % 2 else 0.0, 1.05, 0.7, 'rect' if p == 1 else 'circle'))
        items.append(pad_tht(str(25 + p), x, -1.9 if p % 2 else -3.8, 1.05, 0.7))
    for x in (-23.25, 23.25):
        items.append(pad_tht('MP', x, 0, 4.0, 2.6))
        keep.append((x - 2.0, -2.0, x + 2.0, 2.0))
    items += [fp_rect(-21.2, -7.6, 21.2, 4.1, 'F.Fab', 0.1), fp_rect(-26.2, -8.6, 26.2, -7.6, 'F.Fab', 0.1),
              fp_rect(-17.75, -15.1, 17.75, -8.6, 'F.Fab', 0.1),
              fp_line(-30, -8.6, 30, -8.6, 'Dwgs.User', 0.1), fp_text('board edge (max)', 0, -9.3, 'Dwgs.User', 0.8, 0.1)]
    for x0, y0, x1, y1 in ((-21.31, -7.49, -21.31, 4.21), (21.31, -7.49, 21.31, 4.21), (-21.31, 4.21, 21.31, 4.21)):
        items += silk_broken(x0, y0, x1, y1, keep)
    items += [fp_text('1', -15.24, 3.4, 'F.SilkS', 0.8, 0.12), fp_rect(-26.45, -15.35, 26.45, 4.45, 'F.CrtYd', 0.05),
              fp_text('${REFERENCE}', 0, -2.5, 'F.Fab', 1.0, 0.15),
              model(MODEL + 'Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal.wrl')]
    name = 'Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal'
    write_fp(name, footprint(name, '3M MDR 102-series 50-position right-angle shielded receptacle (half-pitch SCSI-2 style): '
                             'four tail rows 1.90 mm apart at 1.27 mm, mounting holes 46.50 mm apart (plated Ø2.60, ground lock) '
                             'on the second row from the rear, at the origin; mating face toward -Y, flange 8.6 mm ahead at the '
                             'board edge. 3M TS-0531-B sheets 2-3.', 'connector mdr half-pitch scsi 50 3M 102 right angle',
                             'through_hole', items, 5.5, -16.2))


# SP21 main board EM2-EM35: orange 3-terminal EMI filters. The empty positions show three square pads about 1.5 x 1.4 mm,
# 2.5 mm apart, in an 8.4 x 2.6 mm silk box; the fitted parts look like epoxy discs (~6 mm) on formed leads, leaning over
# their neighbours. Maker and part not identified (Murata NFM / TDK ACF chips are far smaller); ESTIMATED from the photo.
def emi3_fp():
    items = [pad_smd(n, x, 0, 1.5, 1.4) for n, x in (('1', -2.5), ('2', 0.0), ('3', 2.5))]
    items += [fp_rect(-4.2, -1.3, 4.2, 1.3, 'F.SilkS'), fp_rect(-3.0, -5.9, 3.0, 0.6, 'F.Fab', 0.1),
              fp_rect(-4.45, -6.15, 4.45, 1.55, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 0, -3.0, 'F.Fab', 0.8, 0.12),
              fp_text('1 IN 2 GND 3 OUT', 0, 1.0, 'F.Fab', 0.5, 0.08), model(MODEL + 'Filter_EMI_Disc_3Pin_P2.50mm_SP21.wrl')]
    name = 'Filter_EMI_3Pin_SMD_P2.50mm_SP21'
    write_fp(name, footprint(name, 'Three-terminal SMD EMI filter land as on the Sega Super Prologue 21 main board (EM2-EM35): '
                             'three 1.5 x 1.4 mm pads 2.5 mm apart in an 8.4 x 2.6 mm silk box; the orange disc body leans toward '
                             '-Y. Part not identified: ESTIMATED from a board photo. Pin 2 (centre) is ground.',
                             'emi filter 3 terminal sega sp21', 'smd', items, -7.0, 2.3))


sg615_fp()
mdr50_fp()
emi3_fp()


# === SP21 TDK modem board (EAAB0711-3 / P150 B, SKC-1000C) ================================================================
# Measured on the TechDocs rectified photo of the board (iFixRetro IMG_1392, third-party; read for lands and markings only,
# not kept here). The Rockwell chips' solder fillets end ~1 mm beyond KiCad's IPC PLCC lands, so their lands are rebuilt
# with the stock inner pad ends and the outer ends where the fillets stop.
def plcc_footprint(name, n_side, body, pad_c, pad_l, pad_w, descr, tags, model_name):
    """PLCC J-lead land in KiCad's numbering: pin 1 at the middle of the top side, counting counter-clockwise (left along
    the top, down the left side, along the bottom, up the right side, back along the top); n_side pads a side at 1.27 mm
    centred +/-pad_c, pad_l long across the rows."""
    half = (n_side - 1) // 2
    run = [(i - half) * 1.27 for i in range(n_side)]
    pos = ([(-i * 1.27, -pad_c, 'v') for i in range(half + 1)] + [(-pad_c, y, 'h') for y in run]
           + [(x, pad_c, 'v') for x in run] + [(pad_c, y, 'h') for y in run[::-1]] + [(x, -pad_c, 'v') for x in run[::-1][:half]])
    items = [pad_smd(n, x, y, *((pad_w, pad_l) if o == 'v' else (pad_l, pad_w))) for n, (x, y, o) in enumerate(pos, 1)]
    hb, ch = body / 2, 1.0
    items.append(f'(fp_poly (pts (xy {f(-hb + ch)} {f(-hb)}) (xy {f(hb)} {f(-hb)}) (xy {f(hb)} {f(hb)}) (xy {f(-hb)} {f(hb)})'
                 f' (xy {f(-hb)} {f(-hb + ch)})) (stroke (width 0.1) (type default)) (fill no) (layer "F.Fab") (uuid "{U()}"))')
    items += [fp_line(-0.5, -hb, 0, -hb + 0.7, 'F.Fab', 0.1), fp_line(0, -hb + 0.7, 0.5, -hb, 'F.Fab', 0.1)]
    s, e = hb + 0.11, run[-1] + pad_w / 2 + 0.3                    # silk corners stop short of the end pads
    for cx in (-1, 1):
        for cy in (-1, 1):
            items += [fp_line(cx * s, cy * s, cx * e, cy * s, 'F.SilkS'), fp_line(cx * s, cy * s, cx * s, cy * e, 'F.SilkS')]
    ty = -(pad_c + pad_l / 2 + 0.35)                               # pin-1 arrow above pad 1
    items += [fp_line(-0.4, ty - 0.6, 0.4, ty - 0.6, 'F.SilkS'), fp_line(-0.4, ty - 0.6, 0, ty, 'F.SilkS'),
              fp_line(0.4, ty - 0.6, 0, ty, 'F.SilkS')]
    c = pad_c + pad_l / 2 + 0.25
    items += [fp_rect(-c, -c, c, c, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15),
              model(MODEL + model_name + '.wrl')]
    write_fp(name, footprint(name, descr, tags, 'smd', items, -(c + 1.6), c + 0.8))


plcc_footprint('PLCC-84_29.3x29.3mm_P1.27mm_LongPads', 21, 29.31, 14.825, 2.65, 0.65,
               'PLCC-84 (JEDEC MO-047, 29.3 mm body) with pads 2.65 x 0.65 mm centred +/-14.825 mm: the stock IPC inner pad '
               'ends, the outer ends at +/-16.15 mm where the solder fillets of U14 stop on the Sega Super Prologue 21 TDK modem '
               'board (photo measurement, ~1 mm beyond the stock land). 3D: that board\'s Rockwell C39R/U controller.',
               'PLCC PLCC-84 J-lead long pads rockwell sega sp21', 'PLCC-84_29.3x29.3mm_Rockwell_C39R-U_C4000-13')
plcc_footprint('PLCC-68_24.2x24.2mm_P1.27mm_LongPads', 17, 24.23, 12.25, 2.6, 0.65,
               'PLCC-68 (JEDEC MO-047, 24.2 mm body) with pads 2.6 x 0.65 mm centred +/-12.25 mm: the stock IPC inner pad '
               'ends, the outer ends at +/-13.55 mm where the solder fillets of U15 stop on the Sega Super Prologue 21 TDK modem '
               'board (photo measurement, ~0.9 mm beyond the stock land). 3D: that board\'s Rockwell RC144DPi data pump.',
               'PLCC PLCC-68 J-lead long pads rockwell sega sp21', 'PLCC-68_24.2x24.2mm_Rockwell_RC144DPi_R6645-20')


def tdk_a10_fp():
    """TDK A10-01 line transformer (SP21 TDK modem T1): five gull-wing feet a side at 2.54 mm, foot rows 15.55 mm apart
    (feet from 6.4 to 9.15 mm off the centre line), numbered like KiCad's SMDIP-10 (pin 1 top left, 1-5 down the left
    side) so it drops in for the SMDIP-10 stand-in at the same rotation."""
    items = [pad_smd(i + 1, -7.8, -5.08 + 2.54 * i, 3.2, 1.3) for i in range(5)]
    items += [pad_smd(10 - i, 7.8, -5.08 + 2.54 * i, 3.2, 1.3) for i in range(5)]
    items.append(f'(fp_poly (pts (xy -5.25 -7.75) (xy 6.25 -7.75) (xy 6.25 7.75) (xy -6.25 7.75) (xy -6.25 -6.75))'
                 f' (stroke (width 0.1) (type default)) (fill no) (layer "F.Fab") (uuid "{U()}"))')
    items += [fp_line(-5.9, -7.86, 5.9, -7.86, 'F.SilkS'), fp_line(-5.9, 7.86, 5.9, 7.86, 'F.SilkS'),
              fp_line(-9.4, -6.2, -6.2, -6.2, 'F.SilkS'),                                  # pin 1, above pad 1
              fp_rect(-9.65, -8.0, 9.65, 8.0, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15),
              model(MODEL + 'Transformer_TDK_A10-01_SMD.wrl')]
    name = 'Transformer_TDK_A10-01_SMD-10_P2.54mm'
    write_fp(name, footprint(name, 'TDK A10-01 telephone line transformer, SMD, 10 gull-wing feet at 2.54 mm, foot rows '
                             '15.55 mm apart: pads 3.2 x 1.3 mm centred +/-7.8 mm, measured on the Sega Super Prologue 21 TDK '
                             'modem board (T1; photo measurement). Black bobbin 15.5 x 12.5 mm under a taped core, about 9 mm '
                             'tall (ESTIMATED). Numbered as KiCad SMDIP-10.',
                             'transformer line DAA TDK A10-01 smd sega sp21 modem', 'smd', items, -9.0, 9.0))


tdk_a10_fp()


# === SP21 main board A 837-11135 'SATURN FOR KARAOKE' (171-6900B) ==========================================================
# CN1, the link to the GU-2825 card set, read on a board photo rectified to 20 px/mm (about 5.4 px/mm native; the photo is
# third-party and stays out of this repository): a black card-edge socket with contacts on both walls of its slot, 72
# positions at 1.27 mm (contact rows comb-fitted, 1.294 mm projected = 1.27 x 1.019 housing-height parallax) with a key bar
# over the middle two, so 70 contacts a row (silkscreen '70' at the left end, a triangle and '1' at the right). The two end
# contacts at each end sit higher than the rest (seen displaced). Tails: one row shows through the housing's lower front
# edge, 2.54 mm pitch (comb-fitted on 27 tails) at the odd contacts, 3.6-4.3 mm in front of the slot, missing at the key.
# The other three tail rows are hidden: taken as the even front contacts at +1.27 and the B side mirrored (ASSUMED), on a
# 1.27 x 2.54 grid; drills and pads ESTIMATED. Housing and towers symmetric about the key once parallax is allowed for.
def card_edge_2x70_fp():
    items = []
    xn = lambda n: 45.085 - ((n if n <= 35 else n + 2) - 1) * 1.27         # contact n; positions 36-37 are the key
    for side, s in (('A', 1), ('B', -1)):
        for n in range(1, 71):
            y = s * (3.81 if n % 2 else 1.27)
            items.append(pad_tht(f'{side}{n}', xn(n), y, 1.2, 0.75, 'rect' if (side, n) == ('A', 1) else 'circle'))
    hx, tx, hy = 48.3, 53.0, 4.6
    items.append(f'(fp_poly (pts (xy {f(-tx)} -3.5) (xy {f(-hx)} -3.5) (xy {f(-hx)} {f(-hy)}) (xy {f(hx)} {f(-hy)})'
                 f' (xy {f(hx)} -3.5) (xy {f(tx)} -3.5) (xy {f(tx)} 3.5) (xy {f(hx)} 3.5) (xy {f(hx)} {f(hy)})'
                 f' (xy {f(-hx)} {f(hy)}) (xy {f(-hx)} 3.5) (xy {f(-tx)} 3.5)) (stroke (width 0.1) (type default)) (fill no)'
                 f' (layer "F.Fab") (uuid "{U()}"))')
    items.append(fp_rect(-45.985, -0.9, 45.985, 0.9, 'F.Fab', 0.1))                         # the slot
    items.append(fp_rect(-1.035, -0.9, 1.035, 0.9, 'F.Fab', 0.1))                           # key bar
    items.append(fp_rect(-53.25, -4.85, 53.25, 4.85, 'F.SilkS'))
    items.append(f'(fp_poly (pts (xy {f(xn(1))} 5.15) (xy {f(xn(1) - 0.6)} 6.05) (xy {f(xn(1) + 0.6)} 6.05)) (stroke (width 0.1)'
                 f' (type solid)) (fill yes) (layer "F.SilkS") (uuid "{U()}"))')            # triangle under contact 1
    items.append(fp_text('1', xn(1) + 1.5, 5.6, 'F.SilkS', 1.0, 0.15))
    items.append(fp_text('70', xn(70) + 0.4, 5.6, 'F.SilkS', 1.0, 0.15))
    items.append(fp_rect(-53.5, -5.1, 53.5, 6.4, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, 2.6, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'CardEdge_Socket_2x70_P1.27mm_Vertical_Black.wrl'))
    name = 'CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey'
    write_fp(name, footprint(
        name, 'Card-edge socket, 70 contacts a wall at 1.27 mm (A1-A70 front, B1-B70 back; 140 in all) over 72 positions, '
        'the middle two (between contacts 35 and 36) a key bar; through-hole tails in four rows on a 1.27 x 2.54 mm grid: '
        'odd contacts at y +/-3.81, even at +/-1.27 (A at +y). Origin at the key, contact 1 at +x. As fitted at CN1 of '
        'the Sega Super Prologue 21 main board A (837-11135): positions, key and the front odd-tail row MEASURED on a '
        'board photo; the hidden tail rows ASSUMED, drills and pads ESTIMATED, no mounting pegs seen. Maker not '
        'identified.', 'card edge socket slot 1.27 2x70 140 key sega sp21 saturn karaoke 837-11135 cn1', 'through_hole',
        items, -6.0, 7.6))


card_edge_2x70_fp()


# === SP21 GU-2825-1 SCSI / MPEG-audio card (Denon 2222825003, A build) =====================================================
# Its connectors, read on a third-party board photo rectified to 20 px/mm (about 16 px/mm native; not kept here). Pin fields
# MEASURED where the photo shows pins or pads, the rest ASSUMED as each description says.
def pad_oval_tht(num, x, y, sx, sy, drill, shape='oval'):
    rr = ' (roundrect_rratio 0.25)' if shape == 'roundrect' else ''
    return (f'(pad "{num}" thru_hole {shape} (at {f(x)} {f(y)}) (size {f(sx)} {f(sy)}) (drill {f(drill)})'
            f' (layers "*.Cu" "*.Mask"){rr} (remove_unused_layers no) (uuid "{U()}"))')


# === SP21 A build: Phylon modem board (SKC-1000, rev A2A) ==================================================================
def gdt_3electrode_fp():
    """Three-electrode gas discharge arrester lying flat (Phylon modem ARR1): Ø8.0 x 13.0 mm body seen on the board
    photos; its leads are under the body, so three leads in a row at 5.0 mm under the end caps and the centre band is
    INFERRED (pin 2 the centre electrode)."""
    name = 'GDT_3Electrode_D8.0mm_L13.0mm_P5.00mm_Horizontal'
    items = [pad_tht(1, 0, 0, 1.8, 1.0, 'rect'), pad_tht(2, 5.0, 0, 1.8, 1.0), pad_tht(3, 10.0, 0, 1.8, 1.0)]
    items.append(fp_rect(-1.5, -4.0, 11.5, 4.0, 'F.Fab', 0.1))
    for x in (1.0, 4.2, 5.8, 9.0):                                     # caps, ceramics and centre band
        items.append(fp_line(x, -4.0, x, 4.0, 'F.Fab', 0.1))
    items.append(fp_rect(-1.61, -4.11, 11.61, 4.11, 'F.SilkS'))
    items.append(fp_rect(-1.85, -4.35, 11.85, 4.35, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 5.0, 0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'GDT_3Electrode_D8.0mm_L13.0mm_Horizontal.wrl'))
    write_fp(name, footprint(name, 'Three-electrode gas discharge arrester, Ø8.0 x 13.0 mm, lying flat, three wire leads '
                             'in a row at 5.0 mm (pin 2 the centre electrode). As fitted at ARR1 on the Phylon modem board of '
                             'the Sega Super Prologue 21 (SKC-1000): body MEASURED on board photos (end caps, two white '
                             'ceramics, centre band); lead count and pitch INFERRED (the leads are under the body).',
                             'GDT gas discharge tube arrester surge 3-electrode telephone line', 'through_hole', items,
                             -5.2, 5.2))


def modular_jack_6p6c_127_fp():
    """6-position side-entry modular jack whose PCB pins stand at 1.27 mm in two rows 2.54 mm apart (Phylon modem CN1 /
    CN2): frame and numbering as KiCad's RJ25_Wayconn_MJEA-660X1_Horizontal (pin 1 at the origin, pins toward -X, the
    even pins in the row nearer the opening, which faces +Y), with the 1.27 mm pitch the board's legends give
    ('6' to '2' 5.1 mm). The pins are under the body; no pegs are seen."""
    name = 'ModularJack_6P6C_Horizontal_P1.27mm_Staggered'
    items = [pad_tht(n, -(n - 1) * 1.27, 2.54 if n % 2 == 0 else 0.0, 1.5, 0.9, 'rect' if n == 1 else 'circle')
             for n in range(1, 7)]
    cx, back, front = -3.175, -1.6, 14.2
    items.append(fp_rect(cx - 8.0, back, cx + 8.0, front, 'F.Fab', 0.1))
    items.append(fp_line(cx - 4.83, front, cx + 4.83, front, 'F.Fab', 0.3))           # the opening
    s = 0.11
    items += [fp_line(cx - 8.0 - s, back - s, cx + 8.0 + s, back - s, 'F.SilkS'),
              fp_line(cx - 8.0 - s, back - s, cx - 8.0 - s, front, 'F.SilkS'),
              fp_line(cx + 8.0 + s, back - s, cx + 8.0 + s, front, 'F.SilkS'),
              fp_line(0.9, -1.0, 1.5, -1.0, 'F.SilkS'), fp_line(1.5, -1.0, 1.2, -0.5, 'F.SilkS'),
              fp_line(1.2, -0.5, 0.9, -1.0, 'F.SilkS')]
    items.append(fp_rect(cx - 8.25, back - 0.25, cx + 8.25, front + 0.25, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', cx, 7.0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'ModularJack_6P6C_Unshielded_Grey_H13mm.wrl'))
    write_fp(name, footprint(name, '6-position side-entry modular jack (RJ11 / RJ12 class), PCB pins at 1.27 mm in two '
                             'rows 2.54 mm apart, pin 1 at the origin, pins toward -X, the even pins in the row nearer the '
                             'opening (+Y), as KiCad\'s Wayconn MJEA-660X1 land with 1.27 mm in place of 1.02. Body 16.0 x '
                             '15.8 mm, 13.0 mm tall, back 1.6 mm behind the pin-1 row. As fitted at CN1 / CN2 on the '
                             'Phylon modem board of the Sega Super Prologue 21 (SKC-1000): pitch from the board\'s pin '
                             'legends, body MEASURED on board photos; pin positions under the body INFERRED, no pegs seen.',
                             'RJ11 RJ12 modular jack 6P6C telephone side entry 1.27mm', 'through_hole', items,
                             back - 1.2, front + 1.0))


def card_edge_plug_2x70_fp():
    """B401: the plug half of CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey, straddling the board edge."""
    items = []
    xn = lambda n: 45.085 - ((n if n <= 35 else n + 2) - 1) * 1.27         # contact n; positions 36-37 are the key
    for side, layer in (('A', 'F.Cu'), ('B', 'B.Cu')):
        for n in range(1, 71):
            items.append(pad_smd(f'{side}{n}', xn(n), -2.0, 0.7, 3.0, layer))
    for lay in ('F.Fab', 'B.Fab'):
        items.append(f'(fp_poly (pts (xy -54 -4) (xy -50 -4) (xy -50 -4.5) (xy 50 -4.5) (xy 50 -4) (xy 54 -4) (xy 54 4)'
                     f' (xy 50 4) (xy 50 1.5) (xy 45.8 1.5) (xy 45.8 7.5) (xy 1.135 7.5) (xy 1.135 3.5) (xy -1.135 3.5)'
                     f' (xy -1.135 7.5) (xy -45.8 7.5) (xy -45.8 1.5) (xy -50 1.5) (xy -50 4) (xy -54 4))'
                     f' (stroke (width 0.1) (type default)) (fill no) (layer "{lay}") (uuid "{U()}"))')
    items.append(fp_line(-56.0, 0.0, 56.0, 0.0, 'Dwgs.User', 0.1))                          # the board edge
    items.append(fp_text('board edge', -48.0, 0.8, 'Dwgs.User', 0.8, 0.1))
    items.append(fp_line(-54.25, -4.75, 54.25, -4.75, 'F.SilkS'))
    for x in (-54.25, 54.25):
        items.append(fp_line(x, -4.75, x, -0.3, 'F.SilkS'))
    items.append(f'(fp_poly (pts (xy {f(xn(1))} -5.15) (xy {f(xn(1) - 0.6)} -6.05) (xy {f(xn(1) + 0.6)} -6.05)) (stroke (width 0.1)'
                 f' (type solid)) (fill yes) (layer "F.SilkS") (uuid "{U()}"))')            # triangle over contact 1
    items.append(fp_text('1', xn(1) + 1.5, -5.6, 'F.SilkS', 1.0, 0.15))
    items.append(fp_text('70', xn(70) + 0.4, -5.6, 'F.SilkS', 1.0, 0.15))
    for lay in ('F.CrtYd', 'B.CrtYd'):
        items.append(fp_rect(-54.5, -5.0, 54.5, 8.0, lay, 0.05))
    items.append(fp_text('${REFERENCE}', 0, -2.0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'CardEdge_Plug_2x70_P1.27mm_Straddle_Black.wrl'))
    name = 'CardEdge_Plug_2x70_P1.27mm_Straddle_CentreKey'
    write_fp(name, footprint(
        name, 'Card-edge plug straddling the board edge, the mate of CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey: '
        '70 contacts a face at 1.27 mm over 72 positions, the middle two keyed; SMD pads A1-A70 on the top face (F.Cu) and '
        'B1-B70 on the bottom (B.Cu), numbered and placed as the socket\'s (contact 1 at +x, the key at the origin), so the '
        'top face mates the socket\'s A wall when the card\'s top faces the socket\'s A (+y) side; facing the other way, '
        'pad xn(n) on F.Cu meets the socket\'s B(71-n). Origin on the board edge (Dwgs.User line), the board toward -y, '
        'the blade toward +y. As fitted at B401 of the Sega Super Prologue 21 GU-2825-1 card: 72 positions and the centre '
        'key MEASURED on a board photo (the contacts run over the housing); housing about 108 mm with end ears, gripping '
        'the board about 4.5 mm (photo, parallax-corrected); the pads lie under the housing and are ESTIMATED (0.7 x 3.0 mm, '
        '0.5-3.5 mm in from the edge). Maker not identified.',
        'card edge plug straddle 1.27 2x70 140 key sega sp21 karaoke gu-2825 b401', 'smd', items, -7.0, 9.0))


# CN702A (GU-2825-1) / CN702B (GU-2825-2), the pair between the two cards: vertical 1.27 mm 2 x 35 connectors, both
# photos showing the same housing (about 60.3 mm long, a rib at the middle of the A side, end towers) and the same row
# of 18 tails at 2.54 mm just inside its A-side edge, spanning 43.18 mm = 34 x 1.27, so the odd contacts of one row; the
# GU-2825-2's shows 35 contacts a row at 1.27 mm (apparent 1.333 at their ~8 mm height) in an open slot. The other three
# tail rows are hidden: taken as the even A contacts and the B row mirrored about the contact rows, 1.905 mm apart, which
# centres the four rows on the contact rows as measured (ASSUMED); drills and pads ESTIMATED.
def btob_2x35_fp():
    items = []
    xn = lambda n: (n - 18) * 1.27                                         # contact n of a row, 18 at the centre
    for side, s in (('A', -1), ('B', 1)):
        for n in range(1, 36):
            items.append(pad_tht(f'{side}{n}', xn(n), s * (2.8575 if n % 2 else 0.9525), 1.1, 0.7,
                                 'rect' if (side, n) == ('A', 1) else 'circle'))
    hx, hy, rx = 30.15, 3.75, 2.15

    def outline(d, layer, w):
        return (f'(fp_poly (pts (xy {f(-hx - d)} {f(-hy - d)}) (xy {f(-rx - d)} {f(-hy - d)}) (xy {f(-rx - d)} {f(-hy - 0.5 - d)})'
                f' (xy {f(rx + d)} {f(-hy - 0.5 - d)}) (xy {f(rx + d)} {f(-hy - d)}) (xy {f(hx + d)} {f(-hy - d)})'
                f' (xy {f(hx + d)} {f(hy + d)}) (xy {f(-hx - d)} {f(hy + d)})) (stroke (width {f(w)}) (type default))'
                f' (fill no) (layer "{layer}") (uuid "{U()}"))')
    items.append(outline(0.0, 'F.Fab', 0.1))
    items.append(fp_rect(-23.0, -0.9, 23.0, 0.9, 'F.Fab', 0.1))                              # the contact slot
    items.append(outline(0.11, 'F.SilkS', 0.12))
    items.append(fp_line(xn(1) - 0.6, -4.9, xn(1) + 0.6, -4.9, 'F.SilkS'))                   # A1 tick
    items.append(fp_rect(-hx - 0.5, -hy - 1.3, hx + 0.5, hy + 0.5, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, 2.0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'BtoB_2x35_P1.27mm_Vertical_Socket_Black.wrl'))
    name = 'BtoB_2x35_P1.27mm_Vertical_THT_Staggered'
    write_fp(name, footprint(
        name, 'Vertical board-to-board connector, 2 rows of 35 contacts at 1.27 mm (A1-A35, B1-B35; contact n at x = (n - 18) '
        'x 1.27, the origin at the pin-field centre), through-hole tails at 2.54 mm staggered in four rows 1.905 mm apart: A '
        'odd at y -2.8575, A even -0.9525, B even +0.9525, B odd +2.8575; housing 60.3 x 7.5 mm with a rib at the middle of '
        'the A side. As fitted at CN702A of the Sega Super Prologue 21 GU-2825-1 card and CN702B of the GU-2825-2, which '
        'mate: the A-odd tail row (18 at 2.54 mm), the 35-contact rows, the housing length and the rib MEASURED on board '
        'photos; the other three tail rows ASSUMED, drills and pads ESTIMATED; contact 1 end not seen. Model: the '
        "GU-2825-2's socket (BtoB_2x35_P1.27mm_Vertical_Housing_Black for the GU-2825-1's, whose top is not seen). Maker "
        'not identified.', 'board to board connector 1.27 2x35 70 staggered sega sp21 karaoke gu-2825 cn702a cn702b',
        'through_hole', items, -5.6, 5.0))


def sip9_flat_fp():
    """RAX1 / RAX2 (GU-2825-2): blue 9-pin SIP networks at 1.778 mm lying flat beside their pin row."""
    items, p = [], 1.778
    for i in range(9):
        items.append(pad_tht(str(i + 1), i * p, 0.0, 1.3, 0.8, 'rect' if i == 0 else 'circle'))
    x0, x1 = -0.9, 8 * p + 0.9
    items.append(fp_rect(x0, 0.4, x1, 3.4, 'F.Fab', 0.1))
    items.append(fp_line(x0 - 0.11, 1.0, x0 - 0.11, 3.51, 'F.SilkS'))
    items.append(fp_line(x0 - 0.11, 3.51, x1 + 0.11, 3.51, 'F.SilkS'))
    items.append(fp_line(x1 + 0.11, 3.51, x1 + 0.11, 1.0, 'F.SilkS'))
    items.append(fp_line(-1.3, -0.8, -1.3, 0.8, 'F.SilkS'))                                    # pin-1 tick
    items.append(fp_rect(x0 - 0.6, -1.0, x1 + 0.6, 3.9, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 4 * p, 1.9, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'R_Array_SIP9_P1.778mm_Flat_Blue.wrl'))
    name = 'R_Array_SIP9_P1.778mm_Flat'
    write_fp(name, footprint(
        name, 'Resistor network, SIP-9 at 1.778 mm (0.07 in) lying flat: one row of 9 pins along +X (pin 1 at the origin), '
        'the body (16.0 x 3.0 mm) on the board beside them toward +Y. As fitted twice (blue, no designator seen) on the Sega '
        'Super Prologue 21 GU-2825-2 card: pitch (1.79 mm), pin row and body MEASURED on a board photo; the pins hidden under '
        'a capacitor counted from the body length; drills and pads ESTIMATED; pin-1 end not seen. Maker not identified.',
        'resistor network array SIP SIP9 1.778 0.07 flat sega sp21 gu-2825', 'through_hole', items, -1.8, 4.6))


def xh_s3b_revnum_fp():
    """CN911 (GU-2825-2): KiCad's JST XH S3B-XH-A land numbered the other way, as that board's silkscreen."""
    items = []
    for i, num in enumerate(('3', '2', '1')):
        items.append(pad_oval_tht(num, 2.5 * i, 0.0, 1.7, 1.95, 0.95, 'roundrect' if num == '1' else 'oval'))
    items.append(fp_rect(-2.45, -2.3, 7.45, 9.2, 'F.Fab', 0.1))
    items.append(fp_rect(-2.56, -2.41, 7.56, 9.31, 'F.SilkS'))
    items.append(fp_line(4.4, -2.8, 5.6, -2.8, 'F.SilkS'))                                    # pin-1 tick
    items.append(fp_rect(-2.95, -2.81, 7.95, 9.7, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 2.5, 5.0, 'F.Fab', 1.0, 0.15))
    items.append(model(PG.STOCK_3D + 'Connector_JST.3dshapes/JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal.step'))
    name = 'JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal_ReverseNumbered'
    write_fp(name, footprint(
        name, "KiCad's JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal pads and model with the pads numbered the other way (3, 2, "
        "1 along +X, pin 1 at x 5.0; housing outline simplified to its box), for a 3-way 2.5 mm side-entry header whose "
        "board marks pin 1 at that end: CN911 of the Sega Super Prologue 21 GU-2825-2 card (red housing, its mating face "
        "out over the board edge, '3' and '1' printed at the ends; pitch MEASURED on a board photo). Not JST's numbering: "
        'type and maker not identified.', 'connector JST XH side entry 2.5 3 pin reverse numbered sega sp21 gu-2825 cn911',
        'through_hole', items, -3.6, 10.4))


def sip22_row_fp():
    """IC67 (GU-2825-3) and the unlabelled row in front of the GU-2825-1's CN12A: 22 plated holes at 1.778 mm, empty."""
    items, p = [], 1.778
    for i in range(22):
        items.append(pad_tht(str(i + 1), i * p, 0.0, 1.3, 0.8, 'rect' if i == 0 else 'circle'))
    x0, x1 = -2.5, 21 * p + 2.5
    items.append(fp_rect(x0, -2.5, x1, 2.5, 'F.Fab', 0.1))
    items.append(fp_rect(x0 - 0.11, -2.61, x1 + 0.11, 2.61, 'F.SilkS'))
    items.append(fp_line(-1.0, -1.1, 1.0, -1.1, 'F.SilkS'))                                   # pin-1 tick
    items.append(fp_rect(x0 - 0.5, -3.0, x1 + 0.5, 3.0, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 10.5 * p, 1.6, 'F.Fab', 1.0, 0.15))
    name = 'SIP-22_P1.778mm'
    write_fp(name, footprint(
        name, 'Single row of 22 plated through holes at 1.778 mm (0.07 in) along +X, pin 1 at the origin, in a 42.3 x 5.0 mm '
        'outline; no body (the sites seen are empty). As on the Sega Super Prologue 21 GU-2825-3 card (IC67: holes and '
        'outline MEASURED on a board photo, 1.78 mm, every SCSI line from CN12B routed through it) and in front of CN12A on '
        'the GU-2825-1 card (the same 22 x 1.78 mm row, one hole seen open); pads and drills ESTIMATED; pin-1 end not seen. '
        'The part meant for it is not identified.', 'SIP SIP22 1.778 0.07 single row empty site sega sp21 gu-2825 ic67',
        'through_hole', items, -3.6, 3.6))


def pinsocket_2x19_ab_fp():
    """CN12B (GU-2825-3) / CN12A (GU-2825-1): brown 2 x 19 2.0 mm top-entry socket, rows A and B as CN12B's silkscreen."""
    items = []
    for n in range(1, 20):
        items.append(pad_tht(f'A{n}', -2.0 * (n - 1), 0.0, 1.35, 0.8, 'rect' if n == 1 else 'circle'))
        items.append(pad_tht(f'B{n}', -2.0 * (n - 1), 2.0, 1.35, 0.8))
    x0, x1, y0, y1 = -38.1, 2.1, -1.5, 3.5
    items.append(fp_rect(x0, y0, x1, y1, 'F.Fab', 0.1))
    items.append(fp_rect(x0 - 0.11, y0 - 0.11, x1 + 0.11, y1 + 0.11, 'F.SilkS'))
    for t, x, y in (('A1', 3.4, 0.0), ('B1', 3.4, 2.0), ('A19', -39.7, 0.0), ('B19', -39.7, 2.0)):
        items.append(fp_text(t, x, y, 'F.SilkS', 0.8, 0.12))
    items.append(fp_rect(x0 - 2.9, y0 - 0.5, x1 + 2.5, y1 + 0.5, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', -18.0, 1.0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'PinSocket_2x19_P2.00mm_Vertical_Brown.wrl'))
    name = 'PinSocket_2x19_P2.00mm_Vertical_AB'
    write_fp(name, footprint(
        name, 'Top-entry 2 x 19 socket at 2.0 mm, rows A (y 0) and B (y +2.0), A1 at the origin and A19 at x -36 (to the '
        "left), pads numbered A1-A19 / B1-B19 as the board's silkscreen; housing 40.2 x 5.0 mm about the pin field. As "
        'fitted at CN12B of the Sega Super Prologue 21 GU-2825-3 card (brown; 19 openings a row at 2.0 mm, the housing and '
        'the A1 / A19 / B1 / B19 marks MEASURED on a board photo, its height ESTIMATED) and, by its matching housing, CN12A of '
        "the GU-2825-1 card; pad and drill as KiCad's 2.00 mm headers. Maker not identified.",
        'socket female 2.0 2x19 top entry brown sega sp21 karaoke gu-2825 cn12a cn12b', 'through_hole', items, -2.6, 4.6))


def dsub_ra_fp(n, female, edge=9.34, fitted=None, board='gu-2825'):
    """CN18 / CN19 (GU-2825-3): right-angle D-subs whose board locks sit in line with the rear pin row, the front row 6.50
    mm and the locks 9.34 mm from the board edge (KiCad's nearest stock land, EdgePinOffset7.70mm_..._MountingHolesOffset
    9.12mm, has the locks between the rows). edge = lock-to-board-edge distance; fitted = the description's 'As fitted
    at ...' sentence for another board."""
    r1, r2, s = (n + 1) // 2, n // 2, -1 if female else 1
    D, F, S = {25: (47.04, 53.04, 38.4), 9: (24.99, 30.81, 16.9)}[n]          # lock spacing, flange, D-shell width
    front = edge - 2.84
    xc = s * 2.77 * (r1 - 1) / 2
    items = []
    for i in range(r1):
        items.append(pad_tht(str(i + 1), s * 2.77 * i, 0.0, 1.6, 1.0, 'rect' if i == 0 else 'circle'))
    for j in range(r2):
        items.append(pad_tht(str(r1 + j + 1), s * (1.385 + 2.77 * j), 2.84, 1.6, 1.0))
    for x in (xc - D / 2, xc + D / 2):
        items.append(pad_tht('MP', x, 0.0, 4.0, 3.2))
    xl, xr = xc - F / 2, xc + F / 2
    items += [fp_rect(xl, -2.6, xr, edge, 'F.Fab', 0.1), fp_rect(xl, edge, xr, edge + 1.0, 'F.Fab', 0.1),
              fp_rect(xc - S / 2, edge + 1.0, xc + S / 2, edge + 7.0, 'F.Fab', 0.1),
              fp_line(xl - 2.0, edge, xr + 2.0, edge, 'Dwgs.User', 0.1),
              fp_text('board edge', xc, edge - 0.8, 'Dwgs.User', 0.8, 0.1)]
    items.append(fp_rect(xl - 0.11, -2.71, xr + 0.11, edge - 0.15, 'F.SilkS'))
    items.append(fp_text('1', -s * 1.6, -1.5, 'F.SilkS', 1.0, 0.15))
    items.append(fp_rect(xl - 0.5, -3.2, xr + 0.5, edge + 7.5, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', xc, 5.0, 'F.Fab', 1.0, 0.15))
    kind = 'Socket' if female else 'Pins'
    name = f'DSUB-{n}_{kind}_Horizontal_P2.77x2.84mm_EdgePinOffset{front:.2f}mm_Housed_MountingHolesOffset{edge:.2f}mm'
    items.append(model(MODEL + name + '.wrl'))
    if fitted is None:
        fitted = (f'As fitted at {"CN18" if female else "CN19"} of the Sega Super Prologue 21 GU-2825-3 card: lock positions, '
                  "board edge and the silkscreen's end pin numbers MEASURED on a board photo (+/-0.5 mm)")
    write_fp(name, footprint(
        name, f'{n}-pin D-Sub connector, horizontal / angled (90 deg), THT, {"socket (female)" if female else "pins (male)"}, '
        f'pitch 2.77 x 2.84 mm: board locks ({D:.2f} mm apart, as the standard mounting holes) in line with the rear pin row, '
        f'the front row {front:.2f} mm and the locks {edge:.2f} mm behind the board edge. {fitted}; pin grid, flange and '
        "shell standard; pads and drills as KiCad's D-sub lands. Maker not identified.",
        f'connector D-sub DSUB DB{n} DE{n} right angle board lock sega sp21 {board}', 'through_hole', items, -4.2, edge + 8.4))


def jst_zh_b15b_fp():
    """CN17A: JST ZH B15B-ZR, top entry, the stock ZH geometry extended to 15 circuits (KiCad ships B2B-B12B)."""
    items = []
    for i in range(15):
        items.append(pad_oval_tht(str(i + 1), 1.5 * i, 0.0, 1.03, 1.73, 0.73, 'roundrect' if i == 0 else 'oval'))
    A = 1.5 * 14
    items.append(fp_rect(-1.5, -1.3, A + 1.5, 2.2, 'F.Fab', 0.1))
    items.append(fp_rect(-1.61, -1.41, A + 1.61, 2.31, 'F.SilkS'))
    items.append(fp_line(-1.9, -1.0, -1.9, 1.0, 'F.SilkS'))                                  # pin-1 tick
    items.append(fp_rect(-2.0, -1.8, A + 2.0, 2.7, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', A / 2, 0.5, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical_Orange.wrl'))
    name = 'JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical'
    write_fp(name, footprint(
        name, 'JST ZH series connector, B15B-ZR, top entry, 15 circuits at 1.5 mm: the pads and outline of KiCad\'s '
        'JST_ZH_BxxB-ZR footprints (1.03 x 1.73 mm, 0.73 mm drills; housing A + 3.0 = 24.0 x 3.5 mm, 5.6 mm mounting '
        'height per JST) extended to 15. As fitted at CN17A of the Sega Super Prologue 21 GU-2825-1 card (orange housing, '
        "'1' at the left end).", 'connector JST ZH B15B-ZR 1.5 top entry sega sp21 gu-2825 cn17a', 'through_hole', items,
        -2.8, 3.8))


def box_header_2x19_ab_fp():
    """CN705: brown shrouded 2 x 19 at 2.0 mm, rows A and B, A1 at the right as the board's silkscreen."""
    items = []
    for n in range(1, 20):
        items.append(pad_tht(f'A{n}', -2.0 * (n - 1), 0.0, 1.35, 0.8, 'rect' if n == 1 else 'circle'))
        items.append(pad_tht(f'B{n}', -2.0 * (n - 1), 2.0, 1.35, 0.8))
    x0, x1, y0, y1 = -38.2, 2.2, -2.45, 4.45
    items.append(fp_rect(x0, y0, x1, y1, 'F.Fab', 0.1))
    items.append(fp_rect(-29.4, 3.65, -6.6, 4.45, 'F.Fab', 0.1))                             # the low wall on the B side
    items.append(fp_rect(x0 - 0.11, y0 - 0.11, x1 + 0.11, y1 + 0.11, 'F.SilkS'))
    items.append(fp_text('A1', 0.0, -3.4, 'F.SilkS', 1.0, 0.15))
    items.append(fp_text('A19', -36.0, -3.4, 'F.SilkS', 1.0, 0.15))
    items.append(fp_text('B19', -39.6, 3.0, 'F.SilkS', 1.0, 0.15, 90))
    items.append(fp_rect(x0 - 0.5, y0 - 0.5, x1 + 0.5, y1 + 0.5, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', -18.0, 1.0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'BoxHeader_2x19_P2.00mm_Vertical_Brown.wrl'))
    name = 'BoxHeader_2x19_P2.00mm_Vertical_AB'
    write_fp(name, footprint(
        name, 'Shrouded 2 x 19 header at 2.0 mm, rows A (y 0) and B (y +2.0), A1 at the origin and A19 at x -36 (to the '
        "left), pads numbered A1-A19 / B1-B19 as the board's silkscreen; shroud 40.4 x 6.9 mm about the pin field, its "
        'B-side wall low over the middle. As fitted at CN705 of the Sega Super Prologue 21 GU-2825-1 card: pin rows and '
        'the brown shroud MEASURED on a board photo, its height ESTIMATED; pad and drill as KiCad\'s 2.00 mm pin headers. '
        'Maker not identified.', 'box header shrouded 2.0 2x19 brown sega sp21 karaoke gu-2825 cn705', 'through_hole',
        items, -4.8, 5.8))


# --- SP21 GU-2826-1 video rear card (Denon, A build) -----------------------------------------------------------------------
# Jack frame as jack_fp: pin 1 at the origin, the opening toward -Y. On the card (jacks facing the left edge) that is
# rotation 90, the footprint's -X pointing down the board (+y).
def rca_single_sidelug_fp():
    """CN921A/B, CN923A-D: single right-angle RCA jack, black, centre contact at the rear, one ground lug at one side."""
    U = lambda u: u - 13.2                                       # distance behind the face -> footprint y
    items = [pad_tht('1', 0, 0, 2.2, 1.2, 'rect'), slot_pad('2', -6.85, U(16.2), 0.8, 2.3)]
    for x0, y0, x1, y1 in ((-5.6, U(0.3), 5.6, U(10.6)), (-6.6, U(3.0), -5.6, U(15.0))):   # housing, lug-side rail
        items.append(fp_rect(x0, y0, x1, y1, 'F.Fab', 0.1))
    items += [fp_rect(-5.0, U(-1.5), 5.0, U(0.0), 'F.Fab', 0.1), fp_rect(-4.15, U(-9.0), 4.15, U(-1.5), 'F.Fab', 0.1),
              fp_line(-7.5, U(0.0), 7.5, U(0.0), 'Dwgs.User', 0.1), fp_text('board edge', 0, U(0.0) - 0.8, 'Dwgs.User', 0.8, 0.1)]
    items.append(fp_rect(-6.3, U(0.0), 6.3, U(11.7), 'F.SilkS'))
    items.append(fp_rect(-8.2, U(-9.5), 6.8, U(18.0), 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, U(5.5), 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'RCA_Jack_Single_Horizontal_SideLug_Black.wrl'))
    name = 'RCA_Jack_Single_Horizontal_SideLug'
    write_fp(name, footprint(
        name, 'Single RCA (phono) jack, right angle, black housing with a nickel front plate and barrel: pin 1 centre '
        'contact at the origin, 13.2 mm behind the face; pin 2 ground lug (a 1.9 mm blade, slot) 3.0 mm further back and '
        '6.85 mm to the side (-X); opening toward -Y, face at the board edge. Housing 11.2 x 10.6 mm, 12.3 mm tall, axis 6.5 '
        'mm up, a low rail along the lug side to the lug. As fitted six times (CN921A/B, CN923A-D, 14.0 mm apart) on the '
        'Sega Super Prologue 21 GU-2826-1 card: the centre-contact holes and their silkscreen boxes, the lug blades and the '
        "housings MEASURED on one angled board photo with the camera's parallax taken out (+/-0.3 mm for pin 1, +/-0.6 mm "
        'for the lug and the body); heights ESTIMATED; no other pin seen (the front plate may have hidden legs). Maker not '
        'identified.', 'RCA phono jack single right angle black side lug sega sp21 gu-2826', 'through_hole', items,
        U(-10.5), U(19.0)))


def mdin4_reartab_fp():
    """CN922: 4-pin mini-DIN with its shield's ground tab at the rear, soldered in an L of copper."""
    items = [pad_tht('1', 0, 0, 1.8, 1.0, 'rect'), pad_tht('2', 6.5, 0, 1.8, 1.0), pad_tht('3', 0, 2.5, 1.8, 1.0),
             pad_tht('4', 6.5, 2.5, 1.8, 1.0), pad_tht('SH', -3.45, -3.8, 3.3, 2.5), pad_tht('SH', 9.95, -3.8, 3.3, 2.5),
             slot_pad('SH', 3.2, 5.15, 4.0, 0.9), pad_smd('SH', 4.8, 7.15, 1.1, 2.7)]
    items += [fp_rect(-3.75, -8.5, 10.25, 4.5, 'F.Fab', 0.1), fp_rect(-3.75, -8.5, 10.25, 3.6, 'F.SilkS'),
              fp_line(-5.5, -8.5, 12.0, -8.5, 'Dwgs.User', 0.1), fp_text('board edge', 3.25, -9.3, 'Dwgs.User', 0.8, 0.1)]
    items.append(fp_rect(-5.4, -9.0, 11.9, 9.0, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 3.25, -2.0, 'F.Fab', 1.0, 0.15))
    items.append(model(MODEL + 'MiniDIN-4_Horizontal_RearTab_Black.wrl'))
    name = 'MiniDIN-4_Horizontal_RearTab'
    write_fp(name, footprint(
        name, '4-pin mini-DIN (S-video type) receptacle, right angle, shielded, with the shield grounded by a 4.3 mm tab at '
        'the rear: pins 1/2 at the origin row, 3/4 2.5 mm behind, 6.5 mm apart, two shield legs 3.8 mm ahead of pin 1 '
        '(SH), the rear tab in a 4.0 x 0.9 mm slot 13.65 mm behind the face on the axis, with a 1.1 x 2.7 mm copper arm '
        'beside it (the L the tab is soldered in); axis 6.5 mm up, opening toward -Y, 14 x 13 mm body, face 8.5 mm ahead '
        'of pin 1. As fitted at CN922 of the Sega Super Prologue 21 GU-2826-1 card: the soldered L MEASURED on a board '
        "photo (+/-0.4 mm); the pins and legs are hidden under the body and taken from Same Sky's MD-40SM (ASSUMED). Maker "
        'not identified.', 'mini-din 4 s-video connector right angle shielded rear tab sega sp21 gu-2826', 'through_hole',
        items, -10.0, 9.8))


def filter_4pin_block_fp():
    """LF901 / LF902: brown 4-terminal block filter, leads on a 5.0 x 3.5 mm rectangle."""
    items = [pad_tht('1', 0, 0, 1.7, 0.9, 'rect'), pad_tht('2', 5.0, 0, 1.7, 0.9), pad_tht('3', 5.0, 3.5, 1.7, 0.9),
             pad_tht('4', 0, 3.5, 1.7, 0.9)]
    items += [fp_rect(-1.0, -0.85, 6.0, 4.35, 'F.Fab', 0.1), fp_rect(-1.11, -0.96, 6.11, 4.46, 'F.SilkS'),
              fp_line(-1.6, -0.6, -1.6, 0.6, 'F.SilkS'), fp_rect(-1.5, -1.35, 6.5, 4.85, 'F.CrtYd', 0.05),
              fp_text('${REFERENCE}', 2.5, 1.75, 'F.Fab', 0.8, 0.12), model(MODEL + 'Filter_4Pin_Block_Brown_7.0x5.2mm.wrl')]
    name = 'Filter_4Pin_Block_P5.00x3.50mm'
    write_fp(name, footprint(
        name, 'Four-terminal block filter (EMI filter or common-mode choke, kind not identified), leads on a 5.0 x 3.5 mm '
        'rectangle, pin 1 at the origin and numbered round it; brown body 7.0 x 5.2 mm, about 4 mm tall. As fitted at '
        'LF901 / LF902 of the Sega Super Prologue 21 GU-2826-1 card: body and the two lead fillets of the +Y row MEASURED on '
        'a board photo (+/-0.5 mm); the -Y row (under the body, two bright wire ends above it) and all heights ESTIMATED; '
        'pin numbers not seen. Part not identified.', 'filter emi common mode choke 4 pin block brown sega sp21 gu-2826 lf901',
        'through_hole', items, -2.0, 5.5))


def outline_silk_nopads_fp():
    """IC901 (GU-2826-1): a silkscreen outline with no land: 3.3 x 8.0 mm, notch at the top end."""
    items = []
    for layer, w in (('F.SilkS', 0.12), ('F.Fab', 0.1)):
        items += [fp_line(-1.65, -4.0, -0.6, -4.0, layer, w), fp_arc((-0.6, -4.0), (0.0, -3.4), (0.6, -4.0), layer, w),
                  fp_line(0.6, -4.0, 1.65, -4.0, layer, w), fp_line(1.65, -4.0, 1.65, 4.0, layer, w),
                  fp_line(1.65, 4.0, -1.65, 4.0, layer, w), fp_line(-1.65, 4.0, -1.65, -4.0, layer, w)]
    items.append(fp_rect(-1.9, -4.25, 1.9, 4.25, 'F.CrtYd', 0.05))
    items.append(fp_text('${REFERENCE}', 0, 0, 'F.Fab', 0.8, 0.12, 90))
    name = 'Outline_Silk_3.3x8.0mm_NoPads'
    write_fp(name, footprint(
        name, 'Silkscreen outline only, 3.3 x 8.0 mm with a notch at the -Y end, origin at its centre: no pads, holes or '
        'body. For an empty, padless site such as IC901 of the Sega Super Prologue 21 GU-2826-1 card (outline MEASURED on a '
        'board photo; nothing fitted, no land on the component side).', 'outline silkscreen empty site no pads dnp sega '
        'sp21 gu-2826 ic901', 'exclude_from_pos_files exclude_from_bom', items, -5.0, 5.0))


# --- SP21 GU-2831-1 mixing board (Denon, A build) --------------------------------------------------------------------------
def rca_2x1_stacked_black_fp():
    """JK001 / JK004 / JK005 / JKX1 / JKX2: stacked RCA pair, black, housing from the photo, pins hidden (RCJ-22's kept)."""
    jack_fp('RCA_Jack_2x1_Stacked_Horizontal_Black_18.0x13.5mm',
            'Two RCA (phono) jacks stacked, right angle, black housing 18.0 wide x 13.5 deep x 27.5 mm tall, face at the '
            'board edge 7.0 mm ahead of pin 1, barrels on axes about 6.7 and 20.7 mm up, solder lugs down its rear face; '
            'opening toward -Y. As fitted five times (about 20 mm apart) along the edge of the Sega Super Prologue 21 '
            'GU-2831-1 mixing board: housing, height and rear lugs MEASURED on one angled board photo (+/-1 mm); the pins '
            "are hidden under the housing, so Same Sky RCJ-22's pattern is kept (pin 1 common sleeve, 2 lower-jack centre, "
            '3 upper-jack centre, two mounting slots; ASSUMED). Maker not identified.',
            'RCA phono jack stacked 2 right angle black sega sp21 gu-2831',
            [('1', 0, 0, 1.2), ('2', -4.0, 3.25, 1.2), ('3', 4.0, 4.5, 1.2), ('', -7.25, 0.5, 0, 1.7, 3.0), ('', 7.25, 0.5, 0, 1.7, 3.0)],
            (-9.0, -7.0, 9.0, 6.5), [(-4.15, -15.0, 4.15, -7.0)], 'RCA_Jack_2x1_Stacked_Horizontal_Black_18.0x13.5mm')


# --- SP21 GU-2821-2 front-plate board (Denon, A build) ---------------------------------------------------------------------
def relay_nec_ea2_fp():
    """RL301: NEC (NEC TOKIN) EA2 DPDT signal relay, from the EA2 data sheet (August 2002)."""
    items = []
    for i in range(5):
        items.append(pad_tht(str(i + 1), 0.0, 2.54 * i, 1.6, 0.8, 'rect' if i == 0 else 'circle'))
        items.append(pad_tht(str(10 - i), 7.62, 2.54 * i, 1.6, 0.8))
    x0, x1, y0, y1 = 3.81 - 4.6, 3.81 + 4.6, 5.08 - 7.1, 5.08 + 7.1
    items += [fp_rect(x0, y0, x1, y1, 'F.Fab', 0.1), fp_rect(x0 - 0.11, y0 - 0.11, x1 + 0.11, y1 + 0.11, 'F.SilkS'),
              fp_rect(x0 + 0.4, y0 + 0.4, x1 - 0.4, y0 + 0.9, 'F.Fab', 0.1),          # the index bar by pins 1 / 10
              fp_rect(x0 - 0.5, y0 - 0.5, x1 + 0.5, y1 + 0.5, 'F.CrtYd', 0.05),
              fp_text('${REFERENCE}', 3.81, 5.08, 'F.Fab', 1.0, 0.15), model(MODEL + 'Relay_DPDT_NEC_EA2-12_Orange.wrl')]
    name = 'Relay_DPDT_NEC_EA2'
    write_fp(name, footprint(
        name, 'NEC (NEC TOKIN) EA2 series DPDT signal relay, through hole: 10 pins (1-5 and 10-6) on a 2.54 mm grid in two '
        'rows 7.62 mm apart, Ø0.8 mm holes, body 14.2 x 9.2 x 5.4 mm max centred on the pins; non-latching coil 1 (+) / '
        '10 (-), contacts on 2-4 and 7-9, 5 / 6 used by the latching types; index mark at the pin 1 / 10 end. From NEC '
        "TOKIN's EA2 data sheet (0141EMDD03VOL01E, August 2002). As fitted at RL301 (EA2-12) of the Sega Super Prologue 21 "
        'GU-2821-2 card.', 'relay DPDT signal NEC TOKIN EA2 EA2-12 sega sp21 gu-2821', 'through_hole', items, -3.0, 13.2))


def adjustable_3x_block_fp():
    """LF011 / LF01X: green block with three slotted dark-grey adjusters; pins hidden (two per section assumed)."""
    items = []
    for i, y in enumerate((-8.4, 0.0, 8.4)):
        items.append(pad_tht(str(i + 1), -2.5, y, 1.8, 1.0, 'rect' if i == 0 else 'circle'))
        items.append(pad_tht(str(6 - i), 2.5, y, 1.8, 1.0))
    items += [fp_rect(-4.2, -13.1, 4.2, 13.1, 'F.Fab', 0.1), fp_rect(-4.31, -13.21, 4.31, 13.21, 'F.SilkS'),
              fp_rect(-4.7, -13.6, 4.7, 13.6, 'F.CrtYd', 0.05), fp_text('${REFERENCE}', 0, 4.2, 'F.Fab', 0.8, 0.12, 90),
              model(MODEL + 'Filter_Adjustable_3x_Block_Green_8.4x26.2x12mm.wrl')]
    items += [fp_circle(0, y, 3.25, 'F.Fab', 0.1) for y in (-8.4, 0.0, 8.4)]
    name = 'Filter_Adjustable_3x_Block_8.4x26.2mm_P8.40mm'
    write_fp(name, footprint(
        name, 'Green moulded block 8.4 x 26.2 mm, about 12 mm tall, with three flush Ø6.5 mm dark-grey adjusters (each '
        'with a short slot) at 8.4 mm pitch: a 3-section adjustable-core LC filter (variable inductors) INFERRED from '
        "Denon's 'LF' designator (pots are 'VR' on the sister boards), the matte sintered look of the adjusters and their "
        'differently set slots; 3-gang trimmers not excluded. As fitted twice (LF011 and its twin) on the Sega Super '
        'Prologue 21 GU-2821-2 card: body, height and adjusters MEASURED on one angled board photo (+/-0.5 mm); the pins '
        'are hidden, two per section on rows 5.0 mm apart ASSUMED. Part not identified.',
        'filter LC adjustable inductor coil trimmer block 3 section green sega sp21 gu-2821 lf011', 'through_hole', items,
        -14.6, 14.6))



# --- SP21 GU-2902-1 display unit (Denon, B build) ---------------------------------------------------------------------------
def meter_holder_3x11_fp():
    """The GU-2902-1's meter LED holder: a body-only part (no pads) over the 33 meter LED lands."""
    x0, x1, y0, y1 = 224.8, 292.2, 5.4, 46.2                     # board level, as build_models.DPU_HOLDER
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    hw, hh = (x1 - x0) / 2, (y1 - y0) / 2
    items = [fp_rect(-hw, -hh, hw, hh, 'F.Fab', 0.1), fp_rect(-hw - 0.25, -hh - 0.25, hw + 0.25, hh + 0.25, 'F.CrtYd', 0.05),
             fp_text('${REFERENCE}', 0, hh - 4.0, 'F.Fab', 1.0, 0.15)]
    for by in (13.71, 23.34, 32.73):
        for bx in (229.08, 235.14, 240.98, 247.05, 253.08, 259.24, 265.11, 271.17, 276.92, 282.93, 288.75):
            items.append(fp_circle(round(bx - cx, 2), round(by - cy, 2), 2.7, 'F.Fab', 0.1))
    items.append(model(MODEL + 'Denon_GU-2902-1_Meter_LED_Holder_3x11.wrl'))
    name = 'Denon_GU-2902-1_Meter_LED_Holder_3x11'
    write_fp(name, footprint(
        name, 'Black moulded LED holder 67.4 x 40.8 x 9.7 mm with three rows of 11 round windows (about 6 mm pitch) for '
        '3 mm LEDs, origin at its centre: a body-only part with no pads (its fixing pegs are not seen). As fitted over the '
        'tempo / key / mic-echo meter LEDs of the Denon GU-2902-1 display unit of the Sega Super Prologue 21 (B build): '
        'outline and windows MEASURED on one video frame and mapped to board level with its camera fit (+/-1 mm); the '
        "right end is outside the frame and is set 0.75 mm past the last windows' rims (ASSUMED). The 3D body carries the "
        'LED domes seen in the windows.', 'led holder spacer meter bar graph 3 x 11 black denon sega sp21 gu-2902',
        'exclude_from_pos_files', items, -hh - 1.5, hh + 1.5))


# --- Sega Saturn controller socket (SP21 SKC-1000 pad-port board) -----------------------------------------------------------
def saturn_socket_fp():
    """Sega Saturn controller socket: nine pins at 2.0 mm and two shield tabs, the mouth toward +Y."""
    items = [pad_tht(str(i + 1), 2.0 * i, 0, 1.6, 1.0, 'rect' if i == 0 else 'circle') for i in range(9)]
    items += [pad_tht('SH', x, 0, 2.2, 1.5) for x in (-2.0, 18.0)]
    x0, x1, yb, yf, edge = -5.6, 21.6, -3.0, 16.0, 8.0
    items += [fp_rect(x0, yb, x1, yf, 'F.Fab', 0.1), fp_line(x0, edge, x1, edge, 'F.Fab', 0.1),
              fp_rect(x0 - 0.11, yb - 0.11, x1 + 0.11, edge, 'F.SilkS'),
              fp_line(-0.5, yb - 0.6, 0.5, yb - 0.6, 'F.SilkS'), fp_line(-0.5, yb - 0.6, 0, yb - 0.2, 'F.SilkS'),
              fp_line(0.5, yb - 0.6, 0, yb - 0.2, 'F.SilkS'),
              fp_line(x0 - 1.0, edge, x1 + 1.0, edge, 'Dwgs.User', 0.1), fp_text('board edge', 8.0, edge + 0.8, 'Dwgs.User', 0.6, 0.09),
              fp_rect(x0 - 0.25, yb - 0.25, x1 + 0.25, yf + 0.25, 'F.CrtYd', 0.05),
              fp_text('${REFERENCE}', 8.0, 4.0, 'F.Fab', 1.0, 0.15),
              model(MODEL + 'Sega_Saturn_Controller_Socket_1x09_P2.00mm_Horizontal.wrl')]
    name = 'Sega_Saturn_Controller_Socket_1x09_P2.00mm_Horizontal'
    write_fp(name, footprint(
        name, 'Sega Saturn controller socket, 9 contacts, right angle: pins 1-9 in one row at 2.0 mm (Ø1.0 drills), two '
        'shield tabs SH 2.0 mm beyond the end pins (Ø1.5), the 23.2 x 8.0 mm mouth toward +Y, its face 16 mm ahead of the '
        'pins and 8 mm past a board edge 8 mm ahead (Dwgs.User). Pitch, tab position, mouth and edge MEASURED on photos '
        'of the Sega Super Prologue 21 front pad-port board (the contacts seen in the mouths, the solder-side joints; '
        'low resolution, rounded to the 2.0 mm grid); drills and pads chosen here. Cross-checked against the Saturn '
        "console's own controller-port land as recorded by the open VA0.5 reproduction. Model: one socket; "
        'Sega_Saturn_Controller_Socket_Pair_P45.2mm draws the two-socket moulding on the first socket of a pair.',
        'sega saturn controller pad port socket 9 pin right angle 2.0mm shield sp21', 'through_hole', items,
        yb - 1.8, yf + 1.2))

# --- Hitachi JA00292 'MECHA PWB' (the Sega Super Prologue 21 CD drive's control board) --------------------------------
def sdip_m24_fp():
    """ROHM SDIP-M24 (BA6798S): KiCad DIP frame, pin 1 at the origin, pins 1-12 down +Y, 13-24 up the row at +X, and the
    two fin holes under the body's end notches."""
    p, row, n, cx = 1.778, 15.24, 12, 7.62
    cy = (n - 1) * p / 2
    items = []
    for i in range(n):
        items.append(pad_oval_tht(str(i + 1), 0, i * p, 1.8, 1.2, 0.8, 'roundrect' if i == 0 else 'oval'))
        items.append(pad_oval_tht(str(2 * n - i), row, i * p, 1.8, 1.2, 0.8))
    items += [pad_tht('', cx, cy + s * 9.4, 5.6, 4.2) for s in (-1, 1)]
    hx, hy = 6.0, 11.9
    for s in (-1, 1):                                           # F.Fab body outline with the U-notches at both ends
        ye, yc = cy + s * hy, cy + s * 9.4
        items += [fp_line(cx - hx, ye, cx - 1.8, ye, 'F.Fab', 0.1), fp_line(cx + 1.8, ye, cx + hx, ye, 'F.Fab', 0.1),
                  fp_line(cx - 1.8, ye, cx - 1.8, yc, 'F.Fab', 0.1), fp_line(cx + 1.8, ye, cx + 1.8, yc, 'F.Fab', 0.1),
                  fp_arc((cx - 1.8, yc), (cx, yc - s * 1.8), (cx + 1.8, yc), 'F.Fab')]
    items += [fp_line(cx - hx, cy - hy, cx - hx, cy + hy, 'F.Fab', 0.1), fp_line(cx + hx, cy - hy, cx + hx, cy + hy, 'F.Fab', 0.1),
              fp_line(cx - hx, cy - hy + 1.0, cx - hx + 1.0, cy - hy, 'F.Fab', 0.1)]
    sx, sy = hx + 0.11, hy + 0.11
    items += [fp_line(cx - sx, cy - sy, cx - sx, cy + sy, 'F.SilkS'), fp_line(cx + sx, cy - sy, cx + sx, cy + sy, 'F.SilkS')]
    for s in (-1, 1):                                           # end lines broken round the fin holes' rings
        items += [fp_line(cx - sx, cy + s * sy, cx - 3.0, cy + s * sy, 'F.SilkS'),
                  fp_line(cx + 3.0, cy + s * sy, cx + sx, cy + s * sy, 'F.SilkS')]
    items += [fp_line(-1.4, -0.6, -1.4, 0.6, 'F.SilkS', 0.3),
              fp_rect(-1.15, cy - 9.4 - 3.05, row + 1.15, cy + 9.4 + 3.05, 'F.CrtYd', 0.05),   # rings reach 2.8 past the slots
              fp_text('${REFERENCE}', cx, cy, 'F.Fab', 1.0, 0.15),
              model(MODEL + 'SDIP-M24_ROHM_BA6798S.wrl')]
    name = 'SDIP-24_W15.24mm_P1.778mm_ROHM_SDIP-M24'
    write_fp(name, footprint(
        name, 'ROHM SDIP-M24 (shrink DIP with heat-sink fin, as the BA6798S 4-channel BTL CD driver): 2 x 12 leads at '
        '1.778 mm, rows 15.24 mm apart at the board (13.8 mm at the lead shoulders, leads splayed 0-15 degrees), body '
        '23.8 x 12.0 mm, 5.3 mm tall, fin notches R1.8 18.8 mm apart (ROHM BA6798S data sheet, external dimensions). '
        'Two 4.2 mm holes with 5.6 mm rings (unnumbered pads) under the notches, as on the Hitachi JA00292 CD drive board '
        'of the Sega Super Prologue 21, MEASURED on photos (that board reads its rows 14.9 +/-0.4 apart); drills and '
        'pads chosen here. Pin 1 at the origin, KiCad DIP numbering.',
        'SDIP SDIP-M24 ROHM BA6798S shrink DIP 1.778mm finned CD driver', 'through_hole', items,
        cy - 9.4 - 3.9, cy + 9.4 + 3.9))


def ffc_1x20_tht_staggered_fp():
    """Through-hole flat-cable socket, 20 contacts at 1.0 mm in two staggered rows: odd pins on the mouth side."""
    items = []
    for n in range(1, 21):
        x, y = n - 10.5, (0.9 if n % 2 else -0.9)
        items.append(pad_tht(str(n), x, y, 1.2, 0.7, 'rect' if n == 1 else 'circle'))
    x0, x1, yb, yf = -12.0, 12.0, -1.3, 4.6
    items += [fp_rect(x0, yb, x1, yf, 'F.Fab', 0.1), fp_line(x0, yf - 0.6, x1, yf - 0.6, 'F.Fab', 0.1),
              fp_text('cable', 0, yf - 1.3, 'F.Fab', 0.6, 0.09),
              fp_line(x0 - 0.11, -1.75, x1 + 0.11, -1.75, 'F.SilkS'),           # behind the even pins' pads
              fp_line(x0 - 0.11, -1.75, x0 - 0.11, yf + 0.11, 'F.SilkS'), fp_line(x1 + 0.11, -1.75, x1 + 0.11, yf + 0.11, 'F.SilkS'),
              fp_line(-10.0, -2.6, -9.0, -2.6, 'F.SilkS'), fp_line(-10.0, -2.6, -9.5, -2.1, 'F.SilkS'),
              fp_line(-9.0, -2.6, -9.5, -2.1, 'F.SilkS'),                        # pin 1 (x -9.5)
              fp_rect(x0 - 0.25, -2.0, x1 + 0.25, yf + 0.25, 'F.CrtYd', 0.05),
              fp_text('${REFERENCE}', 0, 2.2, 'F.Fab', 1.0, 0.15),
              model(MODEL + 'FFC_1x20_P1.00mm_THT_Staggered_Horizontal.wrl')]
    name = 'FFC_1x20_P1.00mm_THT_Staggered_Horizontal'
    write_fp(name, footprint(
        name, 'Flat-cable socket, 20 contacts at 1.0 mm, through hole: two staggered rows of ten at 2.0 mm, 1.8 mm apart, '
        'odd pins in the row on the mouth side (+Y), pin 1 at -X; pale grey housing 24 mm long reaching 4.6 mm ahead of '
        'the row centre line, the cable entering at +Y. As fitted at the board edge of the Hitachi JA00292 CD drive board '
        '(Sega Super Prologue 21), the drive end of its 20-way flat cable: pitch, rows and housing MEASURED on photos '
        '(+/-0.4), height 3.0 mm assumed, pin 1 end from a weak legend reading; drills and pads chosen here.',
        'FFC FPC flat cable socket 20 pin 1.0mm through hole staggered horizontal CD drive', 'through_hole', items,
        -3.6, yf + 1.4))


def coil_7mm_adjustable_fp():
    """7 mm shielded adjustable coil: pins 1-3 in the row at -Y, 4-5 at +Y, the can's two lugs SH at +/-X."""
    p, r = 2.2, 4.65
    items = [pad_tht(str(i + 1), (i - 1) * p, -r / 2, 1.4, 0.8, 'rect' if i == 0 else 'circle') for i in range(3)]
    items += [pad_tht('4', p, r / 2, 1.4, 0.8), pad_tht('5', -p, r / 2, 1.4, 0.8)]
    items += [pad_tht('SH', s * 3.55, 0, 2.0, 1.2) for s in (-1, 1)]
    h = 3.7
    items += [fp_rect(-h, -h, h, h, 'F.Fab', 0.1), fp_circle(0, 0, 2.4, 'F.Fab', 0.1),
              fp_line(-h - 0.11, -h - 0.11, h + 0.11, -h - 0.11, 'F.SilkS'), fp_line(-h - 0.11, h + 0.11, h + 0.11, h + 0.11, 'F.SilkS'),
              fp_line(-h - 0.11, -h - 0.11, -h - 0.11, -1.25, 'F.SilkS'), fp_line(-h - 0.11, 1.25, -h - 0.11, h + 0.11, 'F.SilkS'),
              fp_line(h + 0.11, -h - 0.11, h + 0.11, -1.25, 'F.SilkS'), fp_line(h + 0.11, 1.25, h + 0.11, h + 0.11, 'F.SilkS'),
              fp_line(-p - 0.7, -h - 0.5, -p + 0.7, -h - 0.5, 'F.SilkS', 0.3),
              fp_rect(-4.8, -h - 0.25, 4.8, h + 0.25, 'F.CrtYd', 0.05),
              fp_text('${REFERENCE}', 0, 0, 'F.Fab', 1.0, 0.15),
              model(MODEL + 'L_Shielded_Adjustable_7.4x7.4mm_P2.20x4.65mm.wrl')]
    name = 'L_Shielded_Adjustable_7.4x7.4mm_P2.20x4.65mm'
    write_fp(name, footprint(
        name, '7 mm class shielded adjustable coil (IFT style): pins 1-3 at 2.2 mm in one row, 4 and 5 opposite the outer '
        'ones 4.65 mm away, the can\'s two lugs SH 7.1 mm apart on the centre line; silver can 7.4 mm square with a '
        'slotted core, 8.0 mm tall (height assumed). As fitted on the Hitachi JA00292 CD drive board (Sega Super Prologue '
        '21): the joints MEASURED on one solder-side photo (+/-0.4) and rounded, can size from the chip-side photo; no data '
        'sheet seen, so pitch and rows may be a nominal 2.0 / 2.5 grid. Drills and pads chosen here.',
        'coil inductor IFT shielded adjustable 7mm can slotted core 5 pin', 'through_hole', items, -h - 1.4, h + 1.4))


card_edge_plug_2x70_fp()
btob_2x35_fp()
sip9_flat_fp()
xh_s3b_revnum_fp()
sip22_row_fp()
pinsocket_2x19_ab_fp()
dsub_ra_fp(25, True)
dsub_ra_fp(9, False)
jst_zh_b15b_fp()
box_header_2x19_ab_fp()
dsub_ra_fp(9, True, edge=7.96, board='gu-2826',
           fitted='As fitted at CN920 of the Sega Super Prologue 21 GU-2826-1 card: the board-lock forks (25.03 mm apart) and '
                  'the board edge MEASURED on a board photo (+/-0.5 mm); the pins are hidden under the housing and placed in '
                  "line with the locks as on the GU-2825-3 card's D-subs (ASSUMED)")
rca_single_sidelug_fp()
mdin4_reartab_fp()
filter_4pin_block_fp()
outline_silk_nopads_fp()
rca_2x1_stacked_black_fp()
relay_nec_ea2_fp()
adjustable_3x_block_fp()
meter_holder_3x11_fp()
saturn_socket_fp()
sdip_m24_fp()
ffc_1x20_tht_staggered_fp()
coil_7mm_adjustable_fp()
# JA00292 IC601: 14 leads a side at 0.65 mm on a 10 x 10 mm body; the lead span reads as the 52-lead MO-112 PQFP's
# (13.2 mm) on the close-up photo, so KiCad's MO112AC1_PQFP-52 land (pads 1.75 x 0.4 at +/-6.475) carries the 56 leads
qfp_footprint('QFP-56_10x10mm_P0.65mm', 14, 14, 0.65, 10.0, 10.0, 6.475, 6.475, 1.75, 0.4,
              'QFP-56, 10 x 10 mm body, 0.65 mm pitch, 14 leads a side, about 13.2 mm over the leads. Land as KiCad '
              'MO112AC1_PQFP-52_10x10mm_P0.65mm (pads 1.75 x 0.4 at +/-6.475) with one more lead a side. As fitted on the '
              'Hitachi JA00292 CD drive board of the Sega Super Prologue 21 (IC601, unmarked): lead count and span MEASURED '
              'on a close-up photo; body 2.0 mm on 0.15 assumed (MO-112 class).',
              'QFP QFP-56 10x10 0.65mm', 'QFP-56_10x10mm_P0.65mm')
# JA00292 IC501: ROHM SSOP-A16 class, 0.8 mm (ROHM short-form catalogue: SSOP-A16, 0.8 mm pitch, 6.6 mm long, 6.2 mm over
# the leads, 1.61 mm max); the photo reads 8 leads a side at 0.8, a body 6.4 x 4.4 mm and 6.6 mm toe to toe
so_footprint('SSOP-16_4.4x6.6mm_P0.8mm', 16, 4.4, 6.6, 2.85, 1.45, 0.5, 0.8,
             'SSOP-16, 4.4 x 6.6 mm body, 0.8 mm pitch, 6.2 mm over the leads, 1.61 mm max (ROHM SSOP-A16 class: pitch, '
             'length, span and height from the ROHM short-form package catalogue; 4.4 mm width and 0.36 mm leads as ROHM '
             'SSOP-A practice, confirmed on a photo of IC501 of the Hitachi JA00292 CD drive board). Pads chosen here.',
             'SSOP SSOP-16 SSOP-A16 ROHM 0.8mm', 'SSOP-16_4.4x6.6mm_P0.8mm')

# SP21 Phylon modem board (SKC-1000, rev A2A): its controller's land, line-side parts and long SO lands
plcc_footprint('PLCC-44_16.6x16.6mm_P1.27mm_LongPads', 11, 16.59, 8.3, 2.3, 0.65,
               'PLCC-44 (JEDEC MO-047, 16.6 mm body) with pads 2.3 x 0.65 mm centred +/-8.3 mm: the stock IPC inner pad '
               'ends, the outer ends at +/-9.45 mm where the bright lead fillets of IC12 stop on the Sega Super Prologue 21 '
               'Phylon modem board (photo measurement, ~0.6 mm beyond the stock land). 3D: that board\'s Signetics P80C32.',
               'PLCC PLCC-44 J-lead long pads signetics 80C32 sega sp21', 'PLCC-44_16.6x16.6mm_Signetics_P80C32IBAA')
gdt_3electrode_fp()
modular_jack_6p6c_127_fp()
# One long-pad SO land that takes 3.9 mm (JEDEC SOIC) and 5.3 mm (EIAJ SOP) bodies alike, as the Phylon modem board uses
# for both: pads ~3.6 mm long reaching ~12.0 mm outside to outside (mean of six chips read on the board photo, 11.2-13.0).
# The 3D model is KiCad's 3.9 mm SOIC; a 5.3 mm body (tbd's SOP-14_5.3x10.3mm) is set per part.
for _n, _l, _soic in ((8, 4.9, 'SOIC-8_3.9x4.9mm_P1.27mm'), (14, 8.65, 'SOIC-14_3.9x8.7mm_P1.27mm'),
                      (16, 9.9, 'SOIC-16_3.9x9.9mm_P1.27mm')):
    so_footprint(f'SO-{_n}_3.9-5.3mm_P1.27mm_LongPads', _n, 3.9, _l, 4.2, 3.6, 0.6, 1.27,
                 f'SO-{_n}, 1.27 mm pitch, one land for 3.9 mm (SOIC) and 5.3 mm (EIAJ SOP) bodies: pads 3.6 x 0.6 mm '
                 'centred +/-4.2 mm (2.4 to 6.0 mm off the centre line, 12.0 mm outside to outside). As on the Phylon modem '
                 'board of the Sega Super Prologue 21 (SKC-1000), where one pattern carries both body widths; MEASURED on a '
                 'board photo (pad length ~3.6, span 11.2-13.0 over six chips). 3D: KiCad\'s 3.9 mm SOIC.',
                 f'SO SOIC SOP SO{_n} long pads 1.27mm sega sp21', None,
                 model_path=f'${{KICAD9_3DMODEL_DIR}}/Package_SO.3dshapes/{_soic}.step')

# Pericom PT8A2514A toaster controller, DIP-8 (datasheet PT0271-2, 2012-03-28: pins page 2, package page 6 = JEDEC MS-001 BA)
symbols.append(box_symbol(
    'PT8A2514A', 'U',
    [('1', '~{DEFROST}', 'bidirectional'), ('2', '~{REHEAT}', 'bidirectional'), ('3', 'BAGEL', 'bidirectional'),
     ('4', 'VCC', 'power_in')],
    [('8', 'GND', 'power_in'), ('7', 'CX', 'open_collector'), ('6', 'OSC', 'bidirectional'), ('5', 'RX', 'open_emitter')],
    'Package_DIP:DIP-8_W7.62mm', 'https://www.diodes.com/assets/Datasheets/PT8A2514A.pdf',
    'Pericom PT8A2514A (PT8A2514APE) toaster controller, DIP-8: 30 s to 10 min timer set by an external R/C (8.192 kHz at '
    '47 kohm and 3.3 nF gives 30 s), with defrost, reheat and bagel functions; 3.5-5.5 V. DEFROST and REHEAT are active low '
    'and interlocked, BAGEL is active high and independent; each is both key input and LED / relay output. RX shorts to VCC '
    'in reheat, CX to GND in defrost.',
    'toaster timer controller pericom bagel defrost reheat', 'DIP*W7.62mm*'))

# HS-11036 press-fit heat sink: a plain bagel (DS-HS-11036 rev A, docs/datasheets/HS-11036.pdf). 110 mm outside, 30 mm hole,
# 36 mm tall, pressed or thermally epoxied onto a package. The part itself has no pins; the _Thermal symbol is for simulation
# only (volts = deg C, amps = watts) and stays off the board and the BOM.
BAGEL_FP = 'Heatsink_Bagel_HS-11036_D110mm_H36mm'
BAGEL_LIFT = 3.68                  # model height: the top of KiCad's DIP body


def bagel_symbol(name, thermal):
    desc = ('Thermal model of the HS-11036 bagel heat sink for SPICE: T_MNT mounting surface, T_A ambient; volts are degrees C, '
            'amps are watts. Simulation only, not on the board.' if thermal else
            'Press-fit heat sink, plain bagel, 110 x 110 x 36 mm, 336 C/W typical from a 10 mm contact in still air (calculated). '
            'Pressed or thermally epoxied onto the package; no pins. Thermal simulation: HS-11036_Thermal.')
    props = [prop('Reference', 'HS', 6.35, 1.27, justify='left'), prop('Value', name, 6.35, -1.27, justify='left'),
             prop('Footprint', '' if thermal else 'tbd:' + BAGEL_FP, 0, -8.89, hide=True),
             prop('Datasheet', '${TBD_KICAD_DIR}/docs/datasheets/HS-11036.pdf', 0, -11.43, hide=True),
             prop('Description', desc, 0, -13.97, hide=True),
             prop('ki_keywords', 'heatsink heat sink press-fit bagel bakery thermal', 0, 0, hide=True)]
    pins = []
    if thermal:
        props += [prop('Sim.Library', '${TBD_KICAD_DIR}/lib/spice/HS-11036.lib', 0, 0, hide=True),
                  prop('Sim.Name', 'HS-11036', 0, 0, hide=True), prop('Sim.Device', 'SUBCKT', 0, 0, hide=True),
                  prop('Sim.Pins', '1=T_MNT 2=T_A', 0, 0, hide=True)]
        pins = [pin('1', 'T_MNT', 'passive', 0, -7.62, 90), pin('2', 'T_A', 'passive', 0, 7.62, 270)]
    else:
        props.append(prop('ki_fp_filters', 'Heatsink_Bagel*', 0, 0, hide=True))
    g = [f'(circle (center 0 0) (radius {r}) (stroke (width 0.254) (type default)) (fill (type {fill})))'
         for r, fill in (('5.08', 'background'), ('1.397', 'none'))]
    flags = '(exclude_from_sim no) (in_bom no) (on_board no)' if thermal else '(exclude_from_sim yes) (in_bom yes) (on_board yes)'
    return ('(symbol "%s" (pin_names (offset 0.254)) %s\n\t%s\n'
            '\t(symbol "%s_0_1" %s)\n\t(symbol "%s_1_1"\n\t\t%s\n\t)\n\t(embedded_fonts no)\n)'
            % (name, flags, '\n\t'.join(props), name, ' '.join(g), name, '\n\t\t'.join(pins)))


symbols.append(bagel_symbol('HS-11036', False))
symbols.append(bagel_symbol('HS-11036_Thermal', True))
# The origin is the contact, so the footprint drops straight onto the cooled part; the ring hangs over to -X (rotate to
# aim it). It rides above the board, so no courtyard and nothing on silk: parts may sit under it without DRC complaints.
write_fp(BAGEL_FP, footprint(
    BAGEL_FP, 'HS-11036 press-fit heat sink (plain bagel), 110 mm outside, 30 mm hole, 36 mm tall (DS-HS-11036 rev A). Origin = '
    'centre of the 10 mm contact: place it on the centre of the package to cool. No pads; no courtyard, since it overhangs its '
    'neighbours: check their height by eye. The 3D model is lifted %.2f mm, the top of a DIP; change the model Z offset for '
    'other packages.' % BAGEL_LIFT,
    'heatsink heat sink press-fit bagel HS-11036', 'exclude_from_pos_files allow_missing_courtyard',
    [fp_circle(-35, 0, 55, 'F.Fab', 0.1), fp_circle(-35, 0, 15, 'F.Fab', 0.1), fp_circle(0, 0, 5, 'F.Fab', 0.1),
     fp_text('${REFERENCE}', -35, 0, 'F.Fab'), model(MODEL + BAGEL_FP + '.wrl', (-35, 0, BAGEL_LIFT))], -7, 7)
    .replace('"Reference" "REF**" (at 0 -7 0) (layer "F.SilkS")', '"Reference" "REF**" (at 0 -7 0) (layer "F.Fab")'))

# ---------------------------------------------------------------- write sym
os.makedirs(LIB, exist_ok=True)
with open(os.path.join(LIB, LIBNAME + '.kicad_sym'), 'w') as fh:
    fh.write('(kicad_symbol_lib (version 20241209) (generator "tbd-kicad") (generator_version "9.0")\n')
    for s in symbols:
        fh.write('\t' + s.replace('\n', '\n\t') + '\n')
    fh.write(')\n')
print('symbols:', len(symbols))
print('footprints:', sorted(os.listdir(PRETTY)))
