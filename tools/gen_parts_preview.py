"""Generate projects/parts-preview: a mock PCB that places every library part not used by teensy-panel, so the
footprints and 3D models can be looked at in the KiCad 3D viewer. The small modules sit on the ProtoSupplies PSB-1
grid (pad 1 on a grid hole, no nets); the large boards sit beside it. Run: python3 tools/gen_parts_preview.py"""
import os, shutil, json, re
import pcbnew

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'projects', 'parts-preview')
LIB = os.path.join(ROOT, 'lib', 'tbd.pretty')
STOCK = '/usr/share/kicad/footprints/Module.pretty'
MODEL = '${TBD_KICAD_DIR}/lib/3d/'          # set TBD_KICAD_DIR to the checkout in Preferences > Configure Paths
os.makedirs(OUT, exist_ok=True)
PCB = os.path.join(OUT, 'parts-preview.kicad_pcb')
board = pcbnew.NewBoard(PCB)
mm = pcbnew.FromMM


def add(lib, name, ref, rot=0, nick='tbd', model=None):
    fp = pcbnew.FootprintLoad(lib, name)
    fp.SetFPID(pcbnew.LIB_ID(nick, name))
    fp.SetReference(ref)
    board.Add(fp)
    fp.SetOrientationDegrees(rot)
    if model:
        m = pcbnew.FP_3DMODEL()
        m.m_Filename = model
        fp.Models().push_back(m)
    return fp


def centre_at(fp, cx, cy):
    bb = fp.GetBoundingBox(False, False)
    c = bb.GetCenter()
    fp.Move(pcbnew.VECTOR2I(mm(cx) - c.x, mm(cy) - c.y))


def pad_at(fp, num, x, y):
    p = fp.FindPadByNumber(str(num)).GetPosition()
    fp.Move(pcbnew.VECTOR2I(mm(x) - p.x, mm(y) - p.y))


# board outline 370 x 150
rect = pcbnew.PCB_SHAPE(board)
rect.SetShape(pcbnew.SHAPE_T_RECT)
rect.SetStart(pcbnew.VECTOR2I(mm(0), mm(0)))
rect.SetEnd(pcbnew.VECTOR2I(mm(370), mm(150)))
rect.SetLayer(pcbnew.Edge_Cuts)
rect.SetWidth(mm(0.1))
board.Add(rect)

# PSB-1 carrier and the modules plugged into its grid
PSB = (60.0, 75.0)
def grid(c, r):
    return PSB[0] + (c - 18.5) * 2.54, PSB[1] + (r - 18.5) * 2.54
# the PSB-1 is a separate board: show it as its STEP model on 6 mm standoffs instead of copper on this board
STANDOFF = 6.0
RAISED = ['PB1']                                  # footprints whose models are lifted by STANDOFF after saving
psb = pcbnew.FOOTPRINT(board); psb.SetFPID(pcbnew.LIB_ID('tbd', 'ProtoSupplies_PSB-1_Model')); psb.SetReference('PB1'); psb.SetValue('ProtoSupplies PSB-1')
board.Add(psb); psb.SetPosition(pcbnew.VECTOR2I(mm(PSB[0]), mm(PSB[1])))
# the library STEP is board-only; for the preview export a copy with pads, tracks and silkscreen next to the project
# (24 MB, kept out of git, rebuilt here when missing)
DETAIL = os.path.join(OUT, 'ProtoSupplies_PSB-1_detail.step')
if not os.path.exists(DETAIL):
    import subprocess
    subprocess.run(['kicad-cli', 'pcb', 'export', 'step', '--subst-models', '--no-dnp', '--include-pads', '--include-tracks',
                    '--include-silkscreen', '--fuse-shapes', '--user-origin', '100x100mm', '-f', '-o', DETAIL,
                    os.path.join(ROOT, 'projects', 'psb-1', 'psb-1-bare.kicad_pcb')], check=True,
                   env=dict(os.environ, TBD_KICAD_DIR=ROOT))
m = pcbnew.FP_3DMODEL(); m.m_Filename = '${KIPRJMOD}/ProtoSupplies_PSB-1_detail.step'
m.m_Offset = pcbnew.VECTOR3D(0.0, 0.0, 0.0)          # exported with --user-origin at the board centre (sheet 100, 100)
psb.Models().push_back(m)
psb.Reference().SetVisible(False); psb.Value().SetVisible(False)
for sx in (-1, 1):
    for sy in (-1, 1):
        so = add(LIB, 'Standoff_M3_H6mm', 'H%d' % (len(board.GetFootprints())), 0)
        centre_at(so, PSB[0] + sx * 45.72, PSB[1] + sy * 45.72); so.Reference().SetVisible(False)
for name, ref, num, c, r, rot in (('RP2040-Zero', 'U2', 1, 13, 7, 0),
                                  ('Beetle_RP2350_DFR1188_THT', 'U1', 1, 21, 7, 0),
                                  ('Adafruit_TXB0104_Breakout', 'U3', 1, 13, 18, 0),
                                  ('Adafruit_BSS138_Level_Shifter', 'U4', 1, 21, 18, 0),
                                  ('Adafruit_PCM510x_I2S_DAC', 'U5', 1, 14, 33, 0),
                                  ('Jack_3.5mm_Kycon_STX-3120-3B_Horizontal', 'J1', 1, 34, 30, 180)):
    fp = add(LIB, name, ref, rot); pad_at(fp, num, *grid(c, r))
    RAISED.append(ref)                                # the module sits on the raised PSB-1

# larger boards beside it
esp = add(LIB, 'ESP32-S3-DevKitC-1', 'A1', 90); centre_at(esp, 165, 24)
tft = add(LIB, 'TFT_2.8in_ILI9341_SPI_MSP2806', 'DS1'); centre_at(tft, 222, 82)
rpw = add(LIB, 'RP2350B-Plus-W', 'U6'); centre_at(rpw, 263, 48)
oled = add(LIB, 'OLED_1.5in_SH1107_128x128_I2C', 'DS2'); centre_at(oled, 270, 112)
for name, ref, x in (('TRRS_3.5mm_Jack_Breakout', 'J2', 18), ('WS2812_RGB_LED_Module', 'D1', 38), ('MicroSD_Card_Module_SPI_3V3', 'J3', 61),
                     ('USB-C_Breakout_16P_6pin', 'J4', 87), ('SW_Push_6x6mm_2pin_P5.08mm', 'SW1', 103)):
    centre_at(add(LIB, name, ref), x, 137)
sds = add(LIB, 'DIN-5_180deg_SameSky_SDS-50J', 'J5', 180); centre_at(sds, 182, 112)        # opening toward +Y (the board edge)
usb = add(LIB, 'USB_A_CUI_UJ2-AH-4-TH_Horizontal', 'J6', 180); centre_at(usb, 182, 136)
fb = add(LIB, 'FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm', 'FB1'); centre_at(fb, 268, 146)
for name, ref, x, y, rot in (('Banana_CalTest_CT3151V1_Vertical', 'J7', 196, 139, 0), ('TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm', 'J8', 216, 138, 0),
                             ('Fuse_Bourns_MF-R110', 'F1', 236, 138, 0), ('FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm', 'FB2', 222, 147, 0),
                             ('TipJack_Johnson_105-075x_Horizontal_P10.16mm', 'J9', 242, 147, 0),
                             ('L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914', 'L1', 206, 148, 90),
                             ('Speaker_SameSky_CMS-160925-078S', 'LS1', 283, 50, 90)):
    centre_at(add(LIB, name, ref, rot), x, y)
uno = add(LIB, 'MIDI_Shield_K194725ASJH', 'A2'); centre_at(uno, 158, 100)
logo = add(LIB, 'Logo_TBD_Full_40mm', 'G1'); centre_at(logo, 222, 18)
star = add(LIB, 'Logo_Star_10mm', 'G2'); centre_at(star, 362, 143)
oled2 = add(LIB, 'OLED_2.42in_SSD1309_128x64_I2C', 'DS3'); centre_at(oled2, 330, 50)
shrike = add(LIB, 'Shrike-lite', 'U6', 0); centre_at(shrike, 318, 108)
pam = add(LIB, 'Adafruit_PAM8302_Mono_Amplifier', 'U7'); centre_at(pam, 350, 100)
for name, ref, x, y, rot in (('IDC-Header_2x10_P2.54mm_Vertical_AdamTech_BHR-20-VUA', 'J10', 350, 84, 90),
                             ('IDC-Header_2x06_P2.54mm_Vertical_AdamTech_BHR-12-VUA', 'J11', 350, 118, 90),
                             ('Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal', 'J12', 126, 139, 0),
                             ('BarrelJack_SameSky_PJ-102AH_Horizontal', 'J13', 150, 139, 0),
                             ('C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2', 'C1', 160, 146, 0)):
    centre_at(add(LIB, name, ref, rot), x, y)
# harmony-board ICs: the two Roland custom chips, the EIAJ small-outline packages and the formed-lead oscillator
for name, ref, x, y, rot in (('QFP-144_28x28mm_P0.65mm_TC170C140AF-003', 'U13', 135, 55, 0),
                             ('QFP-100_14x20mm_P0.65mm_RF5C332', 'U8', 312, 15, 0),
                             ('SOJ-20-26_7.62x17.15mm_P1.27mm', 'U9', 331, 14, 0),
                             ('SOP-14_5.3x10.3mm_P1.27mm', 'U10', 342, 14, 0),
                             ('SOP-8_4.4x5.0mm_P1.27mm', 'U11', 352, 9, 0),
                             ('SOP-8_3.1x5.0mm_P1.27mm', 'U12', 352, 20, 0),
                             ('Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads', 'X1', 363, 14, 90)):
    centre_at(add(LIB, name, ref, rot), x, y)
# DSP-board ICs, in the free strip above the PSB-1: the BOSS LSP, the BOSS H8/336 (FP-80A) and the Sanyo MFP-24
for name, ref, x, y, rot in (('QFP-80_14x20mm_P0.8mm_MB87837', 'U14', 20, 12.5, 90),
                             ('QFP-80_14x14mm_P0.65mm_FP-80A_R00671467', 'U15', 48, 12.5, 0),
                             ('SOP-24_8.4x15.8mm_P1.27mm', 'U16', 70, 12.5, 90),
                             ('QFP-80_14x20mm_P0.8mm_uPD65622GF-138', 'U17', 100, 12.5, 90)):
    centre_at(add(LIB, name, ref, rot), x, y)
# (the 28 x 28 mm MBCS30109 has no free 33 mm square on this board and is left out)
# kicad-cli pcb render leaves out the 3D models of footprints flagged SMD, so for this mock board every footprint is
# flagged through-hole (the library footprints themselves keep their real attribute)
for fp in board.GetFootprints():
    fp.SetAttributes(pcbnew.FP_THROUGH_HOLE)
board.Save(PCB)
# lift the 3D models of the PSB-1 and the modules on it (the swig wrapper does not expose the model offsets)
text = open(PCB).read()
def lift(block):
    return re.sub(r'\(model (.*?)\(offset\s*\(xyz\s+([-\d.]+)\s+([-\d.]+)\s+([-\d.]+)\s*\)',
                  lambda m: f'(model {m.group(1)}(offset (xyz {m.group(2)} {m.group(3)} {float(m.group(4)) + STANDOFF:g})', block, flags=re.S)
parts = re.split(r'(?=\n\t\(footprint )', text)
for i, blk in enumerate(parts):
    m = re.search(r'\(property "Reference" "([^"]+)"', blk)
    if m and m.group(1) in RAISED:
        parts[i] = lift(blk)
open(PCB, 'w').write(''.join(parts))

# project file and library tables (same layout as teensy-panel)
src = os.path.join(ROOT, 'projects', 'teensy-panel')
for t in ('sym-lib-table', 'fp-lib-table'):
    shutil.copy(os.path.join(src, t), os.path.join(OUT, t))
pro = json.load(open(os.path.join(src, 'teensy-panel.kicad_pro')))
pro['meta']['filename'] = 'parts-preview.kicad_pro'
json.dump(pro, open(os.path.join(OUT, 'parts-preview.kicad_pro'), 'w'), indent=2)
print('wrote', PCB, 'footprints:', len(board.GetFootprints()))
