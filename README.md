# tbd-kicad

**English** | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

This is where the KiCad parts from all of my projects end up, whether that's a weekend ESP32 build or reverse engineering
an entire 1990s karaoke machine. Working these parts out takes a lot of time (and a fair bit of compute), so if sharing
them saves you from doing it all over again, that's rad.

So it's a mixed bag: dev boards, displays, audio modules, breakouts, connectors, old Roland, BOSS, Sega and Denon chips,
and at least one bagel. A big chunk comes from researching the Sega Super Prologue 21, but you don't need one for it to
be useful. Many of the same chips turn up in other gear, so if you're repairing or studying a Roland sound module - the
part you need may already be here.

You'll find symbols, footprints and 3D models for KiCad 9, plus notes on where the dimensions came from. For a few custom
chips with no public datasheet, I've included best-effort ones. Some measurements come straight from a manufacturer's
drawing and others from a photo, so check the notes before you order boards.

Everything here is generated from Python scripts, so a measurement fix rebuilds the whole library consistently. Use
it under CC-BY-SA 4.0 with the KiCad library exception: designs made with it are yours, no attribution needed on boards.

![The letters TBD in tinted glass, filled with parts from the library](docs/images/tbd-kicad-letters.png)

## Getting started

You need KiCad 9 or newer. Open its Symbol Editor and Footprint Editor once before you start, so that it sets up its
library lists, then close KiCad.

**1. Download the library.** Put it somewhere it can stay, because KiCad reads the parts straight from that folder:

```
git clone --depth 1 https://github.com/tbdtechpro/tbd-kicad.git
cd tbd-kicad
```

No git? Use the green **Code** button above, pick **Download ZIP** and unzip it.

**2. Run the installer** for your system from that folder:

| System | Shell | Command |
|---|---|---|
| Linux, macOS | bash | `./install.sh` |
| Linux, macOS | zsh | `./install.zsh` |
| Windows | PowerShell | `powershell -ExecutionPolicy Bypass -File .\install.ps1` |

It finds KiCad and opens a little prompt. Type `1` to install:

```
tbd-kicad> 1

This will set up KiCad 9.0 to use the library in:
    /home/you/tbd-kicad
Keep that folder where it is: KiCad reads the parts from it.
Go ahead? [Y/n] y

  ok    library files are here
  ok    path variable TBD_KICAD_DIR
  ok    symbol library
  ok    footprint library
Installed. In KiCad, search for 'tbd' when you add a part.
```

**3. Open KiCad** and search for `tbd` when you add a symbol or a footprint.

The other commands at the prompt:

| Command | What it does |
|---|---|
| `status` | checks what is set up |
| `update` | downloads the latest parts (if you cloned with git) |
| `uninstall` | takes the library back out of KiCad |
| `use 9.0` | picks a KiCad version, if you have several |
| `help`, `quit` | |

You can also skip the prompt, for example `./install.sh install --yes` (in PowerShell, `.\install.ps1 install -Yes`).
The installer only adds one path variable and one row in each of KiCad's two library lists, and it saves a backup next to
every file it changes. On Linux and macOS it needs `python3` or `jq`.

To set it up yourself instead, see [Installing by hand](#installing-by-hand).

## Parts

### Development boards

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| PJRC Teensy 4.1 | `Teensy_4.1` | `Teensy41` | STEP + coloured VRML | XenGi library (exact) |
| Espressif ESP32-S3-DevKitC-1 (and N16R8 clones) | `ESP32-S3-DevKitC-1` | `ESP32-S3-DevKitC-1` | VRML + STEP | Espressif library (exact) |
| Vicharak Shrike-lite v1 r0.5 (RP2040 + Renesas ForgeFPGA SLG47910) | `Shrike-lite` | `Shrike-lite` | VRML + STEP (from the vendor STEP) | vendor KiCad board, CERN OHL (exact) |
| DFRobot Beetle RP2350 (DFR1188) | `Beetle_RP2350_DFR1188` | `Beetle_RP2350_DFR1188_THT`, `_SMD` | VRML + STEP (THT) | DFRobot CAD (exact) |
| Waveshare RP2040-Zero form factor | `RP2040-Zero` | `RP2040-Zero` | VRML + STEP | Waveshare drawing (edge pins exact, back pads approx.) |
| Waveshare RP2350B-Plus-W (Pico 2 W form factor, RP2350B) | `RP2350B-Plus-W` | `RP2350B-Plus-W` | VRML + STEP | Waveshare drawing + board (pins exact, back pads +/-0.3 mm) |

---

### Displays

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| 2.8" ILI9341 SPI TFT, 14-pin (lcdwiki MSP2806/MSP2807) | `TFT_2.8in_ILI9341_SPI_MSP2806` | same | VRML + STEP | lcdwiki drawing (exact) |
| 1.5" SH1107 128x128 OLED, I2C 4-pin (HiLetgo / GME128128-01-IIC) | `OLED_1.5in_SH1107_128x128_I2C` | same | VRML + STEP | calipers (PCB, holes, header, glass) |
| 2.42" SSD1309 128x64 OLED, I2C 5-pin (lcdwiki MC242GX) | `OLED_2.42in_SSD1309_128x64_I2C` | same | VRML + STEP | lcdwiki size drawing (exact) |
| 1.28" round GC9A01 IPS, 7-pin | `GC9A01_Round_1.28in_7pin` | same | VRML + STEP | header exact, outline from photos |

---

### Audio

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Adafruit PCM5102 / PCM5100 I2S DAC (6250 / 6251) | `Adafruit_PCM510x_I2S_DAC` | same | VRML + STEP | Adafruit EagleCAD (exact) |
| Lonely Binary TK103 PCM5102A I2S DAC (right-angle header) | `TK103_PCM5102A_I2S_DAC` | `TK103_Module_RA_Header` | vendor STEP, see note | vendor STEP (exact) |
| Kycon STX-3120-3B 3.5 mm stereo jack (Adafruit 1699) | `AudioJack_3.5mm_STX-3120-3B` | `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal` | VRML + STEP | Kycon drawing (exact) |
| Adafruit PAM8302A 2.5 W class-D mono amplifier (2130) | `Adafruit_PAM8302_Mono_Amplifier` | same | VRML + STEP | Adafruit EagleCAD (exact) |
| Arduino UNO MIDI shield (3x DIN-5, 6N138, marking K194725ASJH) | `MIDI_Shield_DIN5x3_6N138` | `MIDI_Shield_K194725ASJH` | VRML + STEP (from `projects/midi-shield`) | UNO 6+6/8+8 header pattern (exact), parts from photos and calipers |

---

### Breakouts and modules

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Adafruit TXB0104 bi-directional level shifter (1875) | `Adafruit_TXB0104_Level_Shifter` | `Adafruit_TXB0104_Breakout` | VRML + STEP | Adafruit EagleCAD (exact) |
| Adafruit BSS138 4-channel I2C-safe level shifter (757) | `Adafruit_BSS138_4ch_Level_Shifter` | `Adafruit_BSS138_Level_Shifter` | VRML + STEP | Adafruit EagleCAD (exact) |
| KY-040 rotary encoder module (right-angle header) | `KY-040_Rotary_Encoder_Module` | `KY-040_Module_RA_Header` | VRML + STEP | header exact, board from photos |
| ProtoSupplies 3.5 mm TRRS jack breakout | `TRRS_3.5mm_Jack_Breakout` | same | VRML + STEP | listing size, photos |
| ProtoSupplies WS2812 RGB LED module | `WS2812_RGB_LED_Module` | same | VRML + STEP | listing size, photos |
| ProtoSupplies MicroSD card module (3.3 V, SPI) | `MicroSD_Card_Module_SPI_3V3` | same | VRML + STEP | listing size, photos |
| Teansic USB-C female breakout, 16-pin receptacle, 6-pin header | `USB-C_Breakout_16P_6pin` | same | VRML + STEP | listing size, photos |

---

### Connectors and switches

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| DIN-5 180° PCB socket (as on the MIDI shield) | stock `Connector:DIN-5_180degree` | `DIN-5_180deg_PCB_Socket` | VRML + STEP (converted CAD model) | pin spacing by calipers, lugs from photos |
| Same Sky (CUI) SDS-50J DIN-5 180° receptacle | stock `Connector:DIN-5_180degree` | `DIN-5_180deg_SameSky_SDS-50J` | VRML + STEP (converted CAD model) | SDS-J datasheet (exact) |
| CUI UJ2-AH-4-TH USB 2.0 type A receptacle, horizontal | stock `Connector:USB_A` | `USB_A_CUI_UJ2-AH-4-TH_Horizontal` | VRML + STEP | vendor PCB pattern (exact), shell height nominal |
| Fair-Rite 2743001112 bead on lead, axial 7.62 mm | stock `Device:FerriteBead` | `FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm` | VRML + STEP | Fair-Rite data sheet (exact) |
| Cal Test CT3151V1 4 mm safety banana jack, vertical PCB | stock `Connector:Conn_01x01` or `TestPoint` | `Banana_CalTest_CT3151V1_Vertical` | VRML + STEP | Cal Test drawing (exact) |
| Johnson / Cinch 105-075x tip jack, horizontal PCB | stock `Connector:TestPoint` | `TipJack_Johnson_105-075x_Horizontal_P10.16mm` | VRML + STEP | pins from the TBD100x100t board, drawing on request only |
| Bourns MF-R110 radial PPTC | stock `Device:Polyfuse` | `Fuse_Bourns_MF-R110` | VRML + STEP | Bourns datasheet (exact) |
| API Delevan 4211R-29 axial ferrite bead | stock `Device:FerriteBead` | `FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm` | VRML + STEP | listing dimensions |
| Same Sky (CUI) TB001-500-04 screw terminal block, 5 mm | stock `Connector:Screw_Terminal_01x04` | `TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm` | VRML + STEP | TB001-500 datasheet (exact) |
| Bourns RLB0914 radial power inductor (e.g. RLB0914-100KL 10 µH) | stock `Device:L` | `L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914` | VRML + STEP | Bourns RLB datasheet (exact) |
| Adam Tech BHR-12-VUA / BHR-20-VUA shrouded box headers (2x06, 2x10) | stock `Connector_Generic:Conn_02x06_Odd_Even`, `Conn_02x10_Odd_Even` | `IDC-Header_2x06_P2.54mm_Vertical_AdamTech_BHR-12-VUA`, `..._2x10_..._BHR-20-VUA` | VRML + STEP | Adam Tech drawing (exact); stock `IDC-Header_2xNN_P2.54mm_Vertical` matches within 0.1 mm |
| Neutrik NMJ6HCD2 1/4" switched stereo jack, horizontal | stock `Connector_Audio:AudioJack3_Switch` (or `AudioJack3`) | `Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal` | VRML + STEP | Neutrik drawing ST-NMJ6HCD2 (exact); stock footprint of the same name matches |
| Same Sky (CUI) PJ-102AH 2.0 mm DC barrel jack | stock `Connector:Barrel_Jack_Switch` | `BarrelJack_SameSky_PJ-102AH_Horizontal` | VRML + STEP | Same Sky drawing (exact); stock `BarrelJack_CUI_PJ-102AH_Horizontal` matches, pad 1 = centre pin |
| WIMA MKS2 1.0 µF 63 V PET film capacitor (MKS2C041001F00KO), 5 mm | stock `Device:C` | `C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2` | VRML + STEP | WIMA MKS 2 datasheet (exact, 7.2 x 5.0 x 10.0 mm) |
| Same Sky CMS-160925-078S-67 micro speaker, 16 x 9 x 2.5 mm, spring contacts | stock `Device:Speaker` | `Speaker_SameSky_CMS-160925-078S` | VRML + STEP (from the vendor STEP) | Same Sky datasheet (exact) |
| SPDT slide switch, 2.5 mm pitch with lugs (as on the MIDI shield) | stock `Switch:SW_SPDT` | `SW_Slide_SPDT_P2.5mm_Lugs` | VRML + STEP | pitch and lugs from photos |
| Miniature 6 x 6 mm tactile pushbutton, 2 leads on 5.08 mm (ProtoSupplies 10-pack) | stock `Switch:SW_Push` | `SW_Push_6x6mm_2pin_P5.08mm` | VRML + STEP | listing dimensions |
| JST XH / PH vertical headers with coloured housings (red, orange, green, blue, black, yellow; the SP21 harmony, DSP and 01-SE boards), a grey 2x17 IDC box header (02-SE CN4) and a red 2x19 2.0 mm pin header (main board CN202) | stock `Connector_Generic:Conn_01xNN` | stock `Connector_JST:JST_XH_…_Vertical`, `JST_PH_…_Vertical`, `PinHeader_2x19_P2.00mm_Vertical`; set the 3D model to `${TBD_KICAD_DIR}/lib/3d/<stock name>_<Colour>.wrl` | VRML + STEP: the stock model, housing recoloured | KiCad library (exact) |

---

### Optocouplers

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Sharp PC900V OPIC photocoupler (MIDI in) | `PC900V` | stock `Package_DIP:DIP-6_W7.62mm` | stock | Sharp drawing (exact) |
| Toshiba TLP2962 15 MBd photocoupler | `TLP2962` | stock `Package_DIP:DIP-8_W7.62mm` | stock | Toshiba drawing (exact) |

---

### Sega Super Prologue 21 harmony board (Roland 01-HR-SE) ICs

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Roland RSP2 custom audio DSP (Ricoh RF5C332), 100-pin QFP, best-effort | `RF5C332` (unit A signals, B power) | `QFP-100_14x20mm_P0.65mm_RF5C332` | stock PQFP body | pins from the Roland VS-880EX service notes; body 14 x 20 mm, 0.65 mm pitch inferred from photos; own datasheet in `docs/datasheets/` |
| Roland ESP2 custom effects DSP (Toshiba TC170C140AF-003), 144-pin QFP, best-effort | `TC170C140AF-003` (unit A signals, B power) | `QFP-144_28x28mm_P0.65mm_TC170C140AF-003` | stock PQFP body | pins from two VS-880EX drawings; body 28 x 28 mm, 0.65 mm pitch inferred from photos; own datasheet in `docs/datasheets/` |
| Hitachi H8/3040 microcontroller (HD6433040F, FP-100B) | `HD6433040F` | stock `Package_QFP:LQFP-100_14x14mm_P0.5mm` | stock | H8/3040 hardware manual (exact); the real body is 2.7 mm thick |
| Mitsubishi M51953AFP reset IC, SOP-8 8P2S-A | `M51953AFP` | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | Renesas datasheet (exact); the footprint also fits the NEC uPC4570G2 and Mitsubishi M5218AFP op-amps |
| Panasonic MN41C4256ASJ 256K x 4 DRAM, SOJ-20 in 26 positions | `MN41C4256ASJ` | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | Panasonic datasheet (exact) |
| NEC uPD63200GS 18-bit audio DAC, SOP-16 300 mil | `uPD63200GS` | stock `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` | stock | NEC datasheet (body 5.6 mm, 0.3 mm wider than the stock outline, same span) |
| AKM AK5345-VS 16-bit stereo audio ADC, SOP-28, best-effort | `AK5345-VS` | stock `Package_SO:SOIC-28W_7.5x18.7mm_P1.27mm` | stock | no AK5345 datasheet exists online; pin map taken from its 18-bit sibling AK5340-VS (inferred), package from the AKM catalogue |
| Toshiba TC7WU04F triple unbuffered inverter, SOP8-P-1.27 | `TC7WU04F` | `SOP-8_3.1x5.0mm_P1.27mm` | VRML + STEP | Toshiba datasheet (exact) |
| Toshiba TC74HC00AF quad NAND, EIAJ SOP-14 5.3 mm | stock `74xx:74HC00` | `SOP-14_5.3x10.3mm_P1.27mm` | VRML + STEP | Toshiba datasheet (exact) |
| NEC uPC4570G2 / Mitsubishi M5218AFP dual op-amps, SOP-8 4.4 mm | stock dual op-amp with the standard pinout, e.g. `Amplifier_Operational:NJM4580` | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | NEC and Mitsubishi datasheets (exact) |
| Seiko Epson SG-531P / SG-531PH oscillator surface-mounted with formed leads | stock `Oscillator:SG-531` | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads` | VRML + STEP | Epson datasheet (body, lead positions exact); lead reach from a board photo |
| ST M27C512-10F1 UV EPROM in FDIP28W, the 600 mil windowed ceramic DIP (IC3, in a socket) | stock `Memory_EPROM:27C512` | stock `Package_DIP:DIP-28_W15.24mm`, `_Socket`; body `CERDIP-28_W15.24mm_Window_M27C512` in the stock DIP-28 model's frame, to stack on the socket at its height | VRML + STEP: two-part ceramic, quartz window showing the die | ST datasheet (FDIP28W, exact); lid markings and layout from a board photo |

---

### Sega Super Prologue 21 DSP board ICs

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Roland/BOSS LSP effects DSP (Fujitsu MB87837, R15239206), 80-pin QFP, best-effort | `MB87837` (unit A signals, B power) | `QFP-80_14x20mm_P0.8mm_MB87837` | VRML + STEP, marked as on the board | pins from the Roland SC-8820 / SC-88Pro service notes; body 14 x 20 mm, 0.8 mm pitch measured on a photo, height assumed; own datasheet in `docs/datasheets/` |
| BOSS R00671467 = Hitachi H8/336 (HD6433368L07F) in FP-80A, best-effort pack | `R00671467` (unit A signals, B power) | `QFP-80_14x14mm_P0.65mm_FP-80A_R00671467` | VRML + STEP: 2.7 mm FP-80A body, marked | Hitachi H8/338 series manual (pins and FP-80A exact); own datasheet in `docs/datasheets/` |
| Sanyo LC7886M 18/16-bit stereo audio ADC, MFP-24 | `LC7886M` | `SOP-24_8.4x15.8mm_P1.27mm` | VRML + STEP | Sanyo datasheet EN 3510A (exact) |
| NEC uPD6376GS 16-bit stereo audio DAC, SOP-16 300 mil | `uPD6376GS` | stock `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` | stock | NEC datasheet (same P16GM-50-300B body as the uPD63200GS) |
| Sharp LH64256BK-70 256K x 4 DRAM, SOJ-26/20 | `LH64256BK-70` (derived from `MN41C4256ASJ`) | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | Sharp datasheet (same part and package as the MN41C4256ASJ; Sharp numbers all 26 positions, mapping in the symbol description) |
| Seiko Epson SG-531P 33.8688 MHz (768 x 44.1 kHz), formed leads | stock `Oscillator:SG-531` | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads`; set the 3D model to `Oscillator_SG-531P_SMD_33.8688MHz.wrl` | VRML + STEP | as the 50 MHz model, marking changed |

---

### Sega Super Prologue 21 sound module board (Roland 01-SE, SC-88 core) ICs

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Roland XP tone generator (Fujitsu MBCS30109B, R15239239), 160-pin QFP, best-effort | `MBCS30109` (unit A signals, B power) | `QFP-160_28x28mm_P0.65mm_MBCS30109` | VRML + STEP, marked as on the board | pins from the Roland SC-88 and G-800 service notes; body 28 x 28 mm inferred from a photo, height assumed; own datasheet in `docs/datasheets/` |
| Roland gate array (NEC uPD65622GF-138-3B9, R00349690), 80-pin QFP, best-effort | `uPD65622GF-138` (unit A signals, B power) | `QFP-80_14x20mm_P0.8mm_uPD65622GF-138` | VRML + STEP, marked | pins from the SC-88 service notes; NEC P80GF-80-3B9 package (exact); own datasheet in `docs/datasheets/` |
| Hitachi H8/510 microcontroller (HD6415108F10, FP-112; 01-SE IC15, SC-88 CPU) | `HD6415108F` | `QFP-112_20x20mm_P0.65mm_Hitachi_FP-112` | VRML + STEP, marked as on the board | H8/510 hardware manual (pins and FP-112 exact); stock PQFP-112 pads end short of the lead tips, so the EIAJ land is used |
| NEC uPD23C16000 16 Mbit mask ROM, SOP-44 600 mil (01-SE wave ROMs IC4/6/7/8, marked D23C16000JGX) | `uPD23C16000GX` | `SOP-44_13.2x27.8mm_P1.27mm` | VRML + STEP; IC8 variant `SOP-44_13.2x27.8mm_D23C16000JGX-238` | NEC uPD23C16000W / L data sheets (exact; the J version is undocumented, same pin-out assumed) |
| 42-pin DIP socket, 600 mil, open frame (01-SE IC10, IC11, IC13) | (with the part) | stock `Package_DIP:DIP-42_W15.24mm_Socket`; set the 3D model to `DIP-42_W15.24mm_Socket_Open.wrl` | VRML + STEP | modelled on KiCad's DIP-28 socket (the stock DIP-42 "socket" model is a chip body) |
| Toshiba TC574200D-10 4M UV EPROM, windowed CERDIP-40 600 mil (01-SE IC10, in the 42-pin socket) | none (the socket carries the schematic pins; chip pin N sits in hole N+1) | (in the socket) `CERDIP-40_W15.24mm_Window_TC574200D` as a second model at offset (0, -2.54, 4) | VRML + STEP: two-part ceramic, quartz window, lid marking | Toshiba outline drawing WDIP40-P-600B (exact); marking from a board photo |
| EIAJ 300 mil SOP-20, 5.3 mm body (01-SE IC12, the audio D/A) | (with the part's symbol) | `SOP-20_5.3x12.6mm_P1.27mm` | VRML + STEP | pitch and 8.3 mm lead span from a board photo; body typical EIAJ, not measured |
| 4-resistor gull-wing chip network, 8 leads at 1.27 mm, 1.9 x 6.1 mm body (01-SE RA1-RA6), maker unknown | stock `Device:R_Pack04` | `R_Array_GullWing_4x_1.9x6.1mm_P1.27mm` | VRML + STEP | ESTIMATED from a board photo |

---

### Sega Super Prologue 21 sound module board (Roland 02-SE) ICs

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Roland R00677245 'RHR-2342' = Fujitsu MB87B105PF, second-source XP (02-SE IC5), 160-pin QFP, best-effort | `R00677245` (unit A signals, B power) | `QFP-160_28x28mm_P0.65mm_R00677245` | VRML + STEP, marked as on the board | XP pinout, per the Roland G-800 service notes; land as the XP's; own datasheet in `docs/datasheets/` |

---

### Sega Super Prologue 21 I/O unit (Denon GU-2902-2) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Fujitsu MB89371A(H) dual USART (two 8251A channels), 48-pin QFP | `MB89371A` | `QFP-48_12x12mm_P0.8mm_MB89371A` | VRML + STEP, marked as on the board | pins from an MB89371APF IC sheet; package Fujitsu FPT-48P-M16 (matches the board, not named by any source) |
| 2 stacked RCA jacks, right angle (CN921) | stock `Connector:Conn_Coaxial` x2 or a 3-pin connector | `RCA_Jack_2x1_Stacked_SameSky_RCJ-22_Horizontal` | VRML + STEP | Same Sky RCJ-22 drawing (exact) |
| 2 x 2 RCA jacks, right angle (CN923) | (as above) | `RCA_Jack_2x2_Stacked_Switchcraft_PJRAS2X2S01_Horizontal` | VRML + STEP (black, as on the board) | Switchcraft Bulletin 535 (exact) |
| 4-pin mini-DIN (S-video), right angle, shielded (CN922, CN924 as two) | stock `Connector:Mini-DIN-4` | `MiniDIN-4_SameSky_MD-40SM_Horizontal` | VRML + STEP | Same Sky MD-40SM pre-2022 layout (exact) |
| 8-pin DIN socket (CN925 stand-in) | stock `Connector:DIN-8` | `DIN-8_262deg_SameSky_SDS-80J` | VRML + STEP | Same Sky SDS-J datasheet (exact) |
| 128K x 8 SRAMs in a 525 mil SOP-32 (Samsung KM681000BLG, Toshiba TC518129CFWL, Epson SRM20100LM on the GU-2824-3) | (part symbol) | `SOP-32_11.3x20.5mm_P1.27mm` | VRML + STEP, plain and three marked | stock pads; body typical 525 mil |
| 3D bodies for stock footprints that ship none: JST PHD B28B-PHDSS (vertical) and S26B-PHDSS (side entry), and a shielded 6-position modular jack on `RJ12_Amphenol_54601-x06_Horizontal` | | stock footprints; set the model (`JST_PHD_...`, `RJ11_6P_Shielded_17.6x17.0x15mm`) | VRML + STEP | JST PHD catalogue (exact); the jack to the board photo (estimated) |
| Marked bodies for stock footprints: H8/3003 (FP-112; lot 6A3 from the GU-2902-2, `_4J1` from the GU-2824-3), MB89363BH (`PQFP-80_14x20mm_P0.8mm`), CAT28C64BP (`DIP-28_W15.24mm`), windowed TMS27C010A in a DIP-32 socket | | (stock or library footprint; set the model) | VRML + STEP | Hitachi, Fujitsu FPT-80P-M06 (candidate), Catalyst and TI drawings; markings from the board photo |
| Labelled and marked ROM bodies from the Super Prologue 21 boards, 19 in all: the harmony, sound, I/O, ROM card, modem and BIOS chips | | (stock or library footprint; set the model, listed in `docs/components.md`) | VRML + STEP | labels redrawn in plain type from board photos, maker emblems left off |

---

### Sega Super Prologue 21 main board (837-11814) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| CN1, the unpopulated cartridge slot: 2 x 67 at 1.0 mm in four staggered columns, 8 mm key gap, mounting holes and slots | (connector symbol) | `Sega_Cartridge_Slot_2x67_P1.00mm_Staggered_SP21_CN1` | | measured on a board photo (hole grid rms 0.02 / 0.06 mm); pads estimated |
| CN11, an unpopulated 100-hole footprint: 2 x 50 at 1.0 mm in four columns 1.5 mm apart, two keyhole cut-outs | (connector symbol) | `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11` | | measured on a board photo; pads estimated |
| Sega 315-5746 (Saturn clock PLL), 28 leads and 6 tabs, about 7 x 7 mm | (part symbol) | `QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746` | VRML + STEP, marked | ESTIMATED from a board photo; no drawing exists |
| Hitachi TTP-50D 400 mil TSOP-II-50 (HM5241605TT17S, IC3 / IC4 / IC11) | (part symbol) | `TSOP-II-50_10.16x20.95mm_P0.8mm_Hitachi_TTP-50D` | VRML + STEP, plain and marked | Hitachi HM5241605 data sheets (exact); KiCad TSOP-II pads |
| Hitachi CP-40DA 400 mil SOJ-40 (HM514270CJ7 IC19; Hyundai HY514260B JC-70 IC31 / IC32 / IC38) | (part symbol) | `SOJ-40_10.16x25.8mm_P1.27mm_Hitachi_CP-40DA` | VRML + STEP, plain and two marked | Hitachi HM514270C sheet (exact), Hyundai JC within it; KiCad SOJ pads |
| Epson SG-615P SMD oscillator (X201 19.6608 MHz, X202 8.0000 MHz) | stock `Oscillator:SG-615` | `Oscillator_SeikoEpson_SG-615P` | VRML + STEP, plain and two marked | Epson catalogue (exact, with Epson's land) |
| Hitachi FP-64 / FP-64B QFP-64 14 x 20 (HD404920FS = Sega SMPC 315-5744, IC9, measures as FP-64) | (part symbol) | `QFP-64_14x20mm_P1.0mm_Hitachi_FP-64`, `..._FP-64B` | VRML + STEP, plain; the 315-5744 marked on FP-64 | Hitachi data book #U76 (exact); FP-64 chosen by the lead span on the board photo |
| 3M MDR 102-series 50-position right-angle shielded receptacle (half-pitch; CN501 / CN502 candidate) | stock `Connector_Generic:Conn_02x25_Odd_Even` | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` | VRML + STEP (simplified) | 3M TS-0531-B (exact); the board's own tails not seen |
| Orange 3-terminal SMD EMI filters (EM2-EM35) | stock `Device:Filter_EMI_C` | `Filter_EMI_3Pin_SMD_P2.50mm_SP21` | VRML + STEP | ESTIMATED from the photo; part not identified |
| Marked bodies for stock footprints: Sega 315-5688 / 315-5883 / 315-5890-02 / 315-5687 (YMF292-F) / 315-5778, mask ROMs MPR-17450A (DIP-42) and MPR-17149/50/51 (SOP-44), Hitachi SH-2 HD6417095 (FP-144J), SH-1 HD6437097F (FP-112), YGR019B (FP-168), LSI L64111QC-30, WD33C93BJM (PLCC-44), Sony CXD1175AM / CXA1645M (SOP-24P-L01) | | (stock or library footprint; set the model) | VRML + STEP | Hitachi, Renesas and Sony drawings where they exist, typical EIAJ / JEDEC sizes for the Sega customs; markings from the board photo |
| 3D bodies for stock footprints whose models this KiCad install lacks: JST PHD B18B (vertical), S16B / S18B (side entry); JST VH B2P-VH (natural and orange); a plain DIP-18; a 2 x 25 latched IDC box header on `IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical`; marked MC68EC000FN12 on `PLCC-68_24.2x24.2mm_P1.27mm` and Sharp PQ30RV21 on `TO-220-4_Horizontal_TabDown` | | stock footprints; set the model (same name as the stock model, or `PLCC-68_24.2x24.2mm_MC68EC000FN12`, `TO-220-4_Horizontal_TabDown_PQ30RV21`) | VRML + STEP | JST PHD catalogue (exact); JEDEC PLCC and TO-220 typical; the latch header generic; markings from the board photo |

---

### Sega Super Prologue 21 TDK modem (EAAB0711-3 / P150 B) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Rockwell C39R/U modem controller (C4000-13, U14), PLCC-84 | (part symbol) | `PLCC-84_29.3x29.3mm_P1.27mm_LongPads` | VRML + STEP, marked as on the board without the maker's emblem | JEDEC MO-047 body; pads lengthened to the solder fillets measured on a board photo |
| Rockwell RC144DPi modem data pump (R6645-20, U15), PLCC-68 | (part symbol) | `PLCC-68_24.2x24.2mm_P1.27mm_LongPads` | VRML + STEP, marked as on the board | as above |
| TDK A10-01 line transformer, SMD, 10 gull-wing feet (T1) | (part symbol) | `Transformer_TDK_A10-01_SMD-10_P2.54mm` | VRML + STEP, marked | ESTIMATED from a board photo (feet measured; heights estimated) |
| Marked bodies for the modem's SOPs: Hitachi HD74HC08FP (5J1T; U3 and two more) and HD74HC00FP (5G1T) on `SOP-14_5.3x10.3mm_P1.27mm`, Samsung KM62256CLG-7L (U10) on stock `SOP-28_8.4x18.16mm_P1.27mm`, Atmel AT24C02N (U8) on `SOP-8_4.4x5.0mm_P1.27mm` | | (library or stock footprint; set the model) | VRML + STEP | typical EIAJ / JEDEC bodies; markings from the board photo |
| 3D bodies for stand-in footprints: KDK 35.251 MHz crystal (Y1, on `Oscillator_SMD_Fordahl_DFAS11-4Pin_7.0x5.0mm`), KDS 9.830 MHz crystal (Y2, on `..._SeikoEpson_SG8002JC-4Pin_10.5x5.0mm`), dark-grey unshielded 6P4C jack (J3 / J4, on `RJ25_Wayconn_MJEA-660X1_Horizontal`), blue sealed box (Z1, on `Relay_SPDT_Omron_G6E`) | | stock footprints; set the model (`Crystal_SMD_KDK_35.251_OnDFAS11`, `Crystal_SMD_KDS_9.830_OnSG8002JC`, `ModularJack_6P4C_Unshielded_DarkGrey_OnMJEA-660X1`, `Relay_Box_Blue_7.4x14.2x10mm_OnG6E`) | VRML + STEP | ESTIMATED from a board photo |

---

### Sega Super Prologue 21 main board A (837-11135 'SATURN FOR KARAOKE') parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| CN1, a black card-edge socket: 70 contacts a wall at 1.27 mm (140 in all) over 72 positions with a centre key, tails in four staggered rows | (connector symbol) | `CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey` | VRML + STEP | positions, key and the front tail row measured on a board photo; the hidden tail rows assumed, pads estimated |
| Marked bodies for this board's lots on the 837-11814's packages: Sega 315-5690 (VDP2, PQFP-160), 315-5688 9502, 315-5687 9501 (YMF292-F), 315-5778 9503, 315-5744 5A3 (FP-64), MC68EC000FN12 0F90A (PLCC-68), Panasonic MN414270SJ-08 (SOJ-40), NEC uPD4502161G5-A12 (TSOP-II-50), HM5241605TT17S with the lot line unread, Epson SRM20257LLM on stock `SOP-28_8.4x18.16mm_P1.27mm` | | (stock or library footprint; set the model) | VRML + STEP | packages as the 837-11814's; markings from a 5.4 px/mm board photo, unread characters left off |
| Plain bodies: a 54.8 mm plastic DIP-42 with two ejector dimples (IC7), PQFP-168 and FP-144J (IC10, IC1 / IC2), the 315-5746 PLL (IC20) | | (stock or library footprint; set the model) | VRML + STEP | as the marked bodies; the DIP-42 length from the photo |

---

### Sega Super Prologue 21 GU-2825-1 SCSI / MPEG-audio card (Denon, A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| B401, a black card-edge plug straddling the board edge: the mate of the 837-11135's CN1, 70 contacts a face at 1.27 mm over 72 positions with a centre key, SMD pads on both faces numbered as the socket's | (connector symbol) | `CardEdge_Plug_2x70_P1.27mm_Straddle_CentreKey` | VRML + STEP | positions and key measured on a board photo; the pads lie under the housing and are estimated |
| CN702A, a black vertical 2 x 35 board-to-board connector at 1.27 mm (the mate of the GU-2825-2's CN702B) | (connector symbol) | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` (below); set the model `BtoB_2x35_P1.27mm_Vertical_Housing_Black` | VRML + STEP | the tail row and housing from the photo, matching CN702B's; its top not seen |
| CN12A, a brown top-entry 2 x 19 socket at 2.0 mm (the same part as the GU-2825-3's CN12B), and the empty row of 22 holes at 1.778 mm in front of it | (connector symbol) | `PinSocket_2x19_P2.00mm_Vertical_AB` and `SIP-22_P1.778mm` (below) | VRML + STEP (`PinSocket_2x19_P2.00mm_Vertical_Brown`) | the openings, 19 a row at 2.0 mm, from the photo; the 22 holes are a separate site, one seen open |
| CN17A, an orange JST ZH B15B-ZR (15 circuits, 1.5 mm, top entry; KiCad ships up to B12B) | (connector symbol) | `JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical` | VRML + STEP | KiCad's ZH pads and outline extended to 15; JST's 5.6 mm mounting height |
| CN705, a brown shrouded 2 x 19 header at 2.0 mm, pads A1-A19 / B1-B19 with A1 at the right as the silkscreen | (connector symbol) | `BoxHeader_2x19_P2.00mm_Vertical_AB` | VRML + STEP | pin rows and shroud from the photo, height estimated |
| CN9A, a black 2 x 25 ejector-latch header at 2.54 mm (the SCSI bus), 14 mm tall | (connector symbol) | stock `IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical`; set the model `IDC-Header_2x25_P2.54mm_Latch_Vertical_H14_Black` | VRML + STEP | pitch, rows, height, width and the three wall slots from the photo's parallax; latches drawn closed |
| Marked bodies for this card's lots on the 837-11814's packages: WD33C93BJM 9432 E (PLCC-44), L64111QC MAD-UD2 (QFP-100, no '-30'), MB89371AH 9421 Z44 (QFP-48), MB89363BH 9442 K19 (QFP-80, 0.8 mm), SG-615P 19.6608 / 8.0000 MHz lot 4440A, Sony CXD1175AM with the lot line unread and a plain Sony SOP-24; Toshiba TC74ACT541F 9443H on the tbd `SOP-20_5.3x12.6mm_P1.27mm`, National 74ACTQ543 P47AB on stock `SOIC-24W_7.5x15.4mm_P1.27mm`, Hitachi HD74AC138FP / AC04FP / AC08FP lot 4G1T on stock `SOIC-16W_5.3x10.2mm` and tbd `SOP-14_5.3x10.3mm` | | (stock or library footprint; set the model) | VRML + STEP | packages as the 837-11814's or the makers' typical; markings from a 16 px/mm board photo, unread characters left off |

---

### Sega Super Prologue 21 GU-2825-2 ROM card (Denon, A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| CN702B, a black vertical 2 x 35 board-to-board socket at 1.27 mm (to the GU-2825-1's CN702A), tails at 2.54 mm staggered in four rows | (connector symbol) | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` | VRML + STEP (`BtoB_2x35_P1.27mm_Vertical_Socket_Black`) | contact pitch and rows, the visible tail row and the housing from both cards' photos; the three hidden tail rows assumed |
| RAX1 / RAX2, blue SIP-9 resistor networks at 1.778 mm (0.07 in) lying flat | (resistor-network symbol) | `R_Array_SIP9_P1.778mm_Flat` | VRML + STEP | pitch, pin row and body from the photo; pins hidden under a capacitor counted from the body length |
| CN911, a red 3-way 2.5 mm side-entry header whose board numbers it the other way round from JST's S3B-XH-A | (connector symbol) | `JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal_ReverseNumbered` | stock S3B-XH-A model | KiCad's S3B-XH-A land with the pads numbered 3-2-1 |
| Bodies for this card: Hitachi HD74HC541FP 4F2T (SOP-20), a plain Toshiba SOP-20, TC74ACT541F with the lot partly read and HD74AC138FP with the lot unread on tbd / stock lands; stand-in bodies for its two-terminal black part (X703, on `Crystal_SMD_HC49-SD`), black moulded capacitors (on `CP_EIA-7343-31_Kemet-D`), moulded inductors (on `L_2010_5025Metric` / `L_1812_4532Metric`) and a brown tubular filter (on tbd's `Filter_EMI_3Pin_SMD_P2.50mm_SP21`) | | (library or stock footprint; set the model) | VRML + STEP | markings and sizes from a ~17 px/mm board photo; unread characters left off |

---

### Sega Super Prologue 21 GU-2825-3 rear card (Denon, A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| CN12B, a brown top-entry 2 x 19 socket at 2.0 mm, pads A1-A19 / B1-B19 as its silkscreen | (connector symbol) | `PinSocket_2x19_P2.00mm_Vertical_AB` | VRML + STEP (`PinSocket_2x19_P2.00mm_Vertical_Brown`) | 19 openings a row and the housing from the photo, height estimated |
| IC67, an empty single row of 22 plated holes at 1.778 mm (0.07 in) | (part symbol) | `SIP-22_P1.778mm` | none (empty site) | holes, pitch and outline from the photo |
| CN18, a DB-25 socket, and CN19, a DE-9 plug, right angle, board locks in line with the rear pin row, front row 6.5 mm from the board edge | (connector symbol) | `DSUB-25_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm`, `DSUB-9_Pins_..._EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm` | VRML + STEP | locks, board edge and the end pin numbers from the photo; pin grid, flange and shell standard |
| CN707 / CN708, half-pitch 50 right-angle receptacles with riveted foot plates and an open-top insulator | (connector symbol) | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` (above); set the model `Connector_HalfPitch50_RA_OpenTop_OnMDR102-50` | VRML + STEP | rivet spacing (46.4 / 46.8) and the two rear tail rows from the photo match the 3M land; flange at the board edge, 6.8 mm ahead of the rivets |
| Bodies for this card: Maxim MAX202CSE with the date code unread (on stock `SOIC-16_3.9x9.9mm_P1.27mm`), a black SMA diode marked 'B72' (on `D_SMA`), a white 6.3 x 2.5 mm SMD fuse (on `Fuse_2920_7451Metric`, which ships no model) and a black standing SIP-11 network (on `R_Array_SIP11`) | | stock footprints; set the model (`SOIC-16_3.9x9.9mm_MAX202CSE_DateUnread`, `D_SMA_B72`, `Fuse_SMD_White_6.3x2.5mm_OnFuse_2920`, `R_Array_SIP11_Standing_Black`) | VRML + STEP | sizes, colours and markings from the photo |

---

### Sega Super Prologue 21 GU-2826-1 video card (Denon, A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| CN921A / B and CN923A-D, single right-angle RCA jacks (black), centre contact at the rear, one ground lug at the side | (connector symbol) | `RCA_Jack_Single_Horizontal_SideLug` | VRML + STEP (`RCA_Jack_Single_Horizontal_SideLug_Black`) | centre-contact holes, lug blades and housings from the photo with the parallax taken out; heights estimated |
| CN922, a mini-DIN 4 whose shield is grounded by a tab at the rear, soldered in an L of copper | (connector symbol) | `MiniDIN-4_Horizontal_RearTab` | VRML + STEP (`MiniDIN-4_Horizontal_RearTab_Black`) | the L from the photo; pins and shield legs hidden, taken from the MD-40SM |
| CN920, a DE-9 socket, right angle, board locks 7.96 mm from the board edge | (connector symbol) | `DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset5.12mm_Housed_MountingHolesOffset7.96mm` | VRML + STEP | locks and board edge from the photo; pin rows assumed in line with the locks, as on the GU-2825-3 |
| LF901 / LF902, brown 4-terminal block filters | (part symbol) | `Filter_4Pin_Block_P5.00x3.50mm` | VRML + STEP (`Filter_4Pin_Block_Brown_7.0x5.2mm`) | body and one lead row from the photo, the other row estimated; part not identified |
| IC901, a silkscreen outline with no land (nothing fitted) | | `Outline_Silk_3.3x8.0mm_NoPads` | none | outline from the photo |
| Bodies for this card: red-brown dipped film capacitors bent over flat (on stock `C_Rect_L7.0mm_W3.5mm_P5.00mm`), a rounded dipped capacitor tipped off its `C_Disc_D5.0mm_W2.5mm_P2.50mm` land, bare wire links (on the stock `R_Axial_DIN..._P5.08` to `P20.32mm` lands) | | stock footprints; set the model (`C_Film_Dipped_RedBrown_BentFlat_OnC_Rect_P5.00mm`, `..._BentFlat_Lean_OnC_Rect_P5.00mm`, `C_Dipped_RedBrown_BentFlat_OnC_Disc_P2.50mm`, `Jumper_Wire_Bare_OnR_Axial_P5.08mm` ... `P20.32mm`) | VRML + STEP | positions and sizes from the photo with the parallax taken out |

---

### Sega Super Prologue 21 GU-2831-1 mixing board (Denon, A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| JK001 / JK004 / JK005 / JKX1 / JKX2, stacked RCA pairs (black, 18.0 x 13.5 x 27.5 mm) | (connector symbol) | `RCA_Jack_2x1_Stacked_Horizontal_Black_18.0x13.5mm` | VRML + STEP | housing, height and rear lugs from the photo; pins hidden, the RCJ-22's kept |
| Bodies for this board: Toshiba TC9273F-004 (on stock `SOP-28_8.4x18.16mm_P1.27mm`, which fits the 450 mil SOP28-P-450-1.27), the green key-control jack (on tbd's `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal`), blue-grey level pots with slotted shafts (on stock `Potentiometer_Alps_RK09K_Single_Horizontal`), a blue piano DIP switch (on stock `SW_DIP_SPSTx08_Piano_10.8x21.88mm_W7.62mm_P2.54mm`) | | stock or library footprints; set the model (`SOP-28_8.4x18.16mm_TC9273F-004_LotUnread`, `Jack_3.5mm_Green_OnSTX-3120-3B`, `Potentiometer_BlueGrey_SlottedShaft_OnRK09K`, `SW_DIP_SPSTx08_Piano_Blue`) | VRML + STEP | TC9273F from the Toshiba data sheet with the marking from the photo; the rest sized and coloured from the photo, pins the lands' |
| Body for the GU-2825-3's IC64: Hitachi HD74HC14FP lot 4F2T (on tbd's `SOP-14_5.3x10.3mm_P1.27mm`) | | set the model `SOP-14_5.3x10.3mm_HD74HC14FP_4F2T` | VRML + STEP | marking read on the GU-2831-1's in-situ photo, where the card lies over it |

---

### Sega Super Prologue 21 GU-2821-2 front-plate board (Denon, A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| RL301, an NEC EA2-12 DPDT signal relay (orange) | (relay symbol) | `Relay_DPDT_NEC_EA2` | VRML + STEP (`Relay_DPDT_NEC_EA2-12_Orange`) | NEC TOKIN EA2 data sheet (August 2002); colour and marking from the photo |
| LF011 and its twin, green 3-section blocks with slotted dark-grey adjusters (adjustable LC filters INFERRED) | (part symbol) | `Filter_Adjustable_3x_Block_8.4x26.2mm_P8.40mm` | VRML + STEP (`Filter_Adjustable_3x_Block_Green_8.4x26.2x12mm`) | body, height and adjusters from the photo; pins hidden, assumed; part not identified |

---

### Sega Super Prologue 21 GU-2831-3 front volume board (Denon, A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Bodies for this board: teal '103B' front pots with metal D shafts and blue '103B' trimmers in bent-metal frames with knurled shafts (both on stock `Potentiometer_Alps_RK09K_Single_Horizontal`), the cream / blue latching push switch with its spring (on stock `SW_Push_2P1T_Toggle_CK_PVA1xxH1xxxxxxV2`), the metal slide switch with two holes in its case (on stock `SW_E-Switch_EG1224_SPDT_Angled`), orange-brown dipped beads (on stock `R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal`) | | stock footprints; set the model (`Potentiometer_Teal_103B_DShaft_OnRK09K`, `Potentiometer_Blue_103B_KnurledShaft_Framed_OnRK09K`, `SW_Push_Latching_CreamBlue_Spring_OnPVA1`, `SW_Slide_Metal_TwoHoles_OnEG1224`, `Bead_Dipped_OrangeBrown_L7.0mm_OnR_Axial_P7.62mm`) | VRML + STEP | sizes, colours and markings from the photo; pins the lands' |

---

### Sega Super Prologue 21 Yamaha XR650 DC-DC module (A build) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Bodies for this module: the Yamaha PCD-2012 'DC-DC CONVERTER' brick with its label (on stock `Converter_DCDC_TRACO_THN30-xxxx_THT`, pins hidden), the black '151' drum inductor (on stock `L_Bourns_SDR0604`, which ships no model), and MiniMELF parts in the photo's colours (black and glass diodes on `D_MiniMELF`, tan resistors on `R_MiniMELF_MMA-0204`) | | stock footprints; set the model (`Converter_DCDC_Yamaha_PCD-2012_OnTHN30`, `L_Drum_Black_D5.6mm_151_OnSDR0604`, `D_MiniMELF_Black`, `D_MiniMELF_Glass`, `R_MiniMELF_Tan`) | VRML + STEP | sizes, colours and markings from the photo; the brick's height and pins assumed |
| Retrofit bodies: an insulated black wire loop (GU-2831-1 JWX1, on stock `R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal`) and a blue D5 x 11 can bent over flat (GU-2825-1 C1X8, on stock `CP_Radial_D5.0mm_P2.50mm`) | | stock footprints; set the model (`Jumper_Wire_Insulated_Loop_Black_OnR_Axial_P5.08mm`, `CP_Blue_D5.0x11mm_LyingFlat_OnCP_Radial_D5.0mm_P2.50mm`) | VRML + STEP | from the boards' photos |

---

### Sega Super Prologue 21 A-build 838-10834 CD daughterboard, power unit and 'Saturn PSU' parts

Simple bodies from soft 800 px photos.

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| 838-10834: the 2 x 50 1.0 mm drive slot with its bracket (on tbd's `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11`), a plain 2 x 50 0.8 mm board-to-board body (on stock `Samtec_ERF8-050-XX.X-DV_2x50_P0.8mm_Socket`), a plain FP-112 with a round maker logo (on tbd's Hitachi FP-112 land) | | library or stock footprints; set the model (`Sega_Slot_2x50_P1.00mm_Black_Bracket`, `Samtec_ERF8-050_Plug_Plain_Black`, `QFP-112_20x20mm_Hitachi_FP-112_RoundLogo`) | VRML + STEP | sizes from the photo |
| Power unit: a black 10.6 x 25 x 14.7 relay (on stock `Relay_SPDT_Omron_G2RL-1`), an olive varistor disc bent over the edge (on `RV_Disc_D15.5mm_W5.4mm_P7.5mm`), black and white VH bodies with only the fitted pins (on the stock VH lands), a black flanged 2-pin connector (on `JST_VH_B2P3-VH`), orange dipped capacitors lying flat or bent over and a tan resistor standing with a green sleeve | | stock footprints; set the model (`Relay_Black_10.6x25x14.7mm_OnG2RL-1`, `Varistor_Olive_D18mm_Bent_OnRV_Disc_P7.5mm`, `JST_VH_B5P-VH_1x05_P3.96mm_Vertical_Black_Pins135`, `JST_VH_B2P3-VH_1x02_P7.92mm_Vertical_Black` / `_White`, `JST_VH_B4P-VH_1x04_P3.96mm_Vertical_White_Pins14`, `Connector_2Pin_Flanged_Black_OnB2P3-VH`, `C_Dipped_Orange_Flat_OnC_Disc_P5.00mm`, `C_Disc_Orange_BentOver_OnC_Disc_P5.00mm`, `R_Axial_Upright_Tan_GreenSleeve_OnP2.54mm`) | VRML + STEP | sizes and colours from the photos |
| Saturn PSU: a vertical split-bobbin line choke (on stock Bourns 8100), the yellow-taped transformer (on stock Wuerth 750343373), the small bent L heatsink and the Z-shaped bent plate (on stock AAVID TO-263 / Stonecold HS-132 lands as placed), a blue Y disc lying flat | | stock footprints; set the model (`Choke_SplitBobbin_Yellow_OnBourns_8100`, `Transformer_YellowTape_22.5x17.5mm_OnWuerth_750343373`, `Heatsink_Bent_L_Small_OnAAVID_573300D00010G`, `Heatsink_Bent_Z_Plate_OnStonecold_HS-132`, `C_Disc_Blue_Flat_OnC_Disc_P5.00mm`) | VRML + STEP | sizes from the photo; the heatsinks built for the survey's placement |

---

### Sega Super Prologue 21 B-build Denon GU-2902-1 display unit parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| `Denon_GU-2902-1_Meter_LED_Holder_3x11`: the black 3 x 11 meter LED holder, 67.4 x 40.8 x 9.7 mm, as a body-only part (no pads) whose 3D body carries the LED domes in its windows | | `Denon_GU-2902-1_Meter_LED_Holder_3x11` | VRML + STEP | outline and windows from a video frame, mapped to board level |
| Rectangular LED light bars 21.3 x 6.2 x 5 mm, green, red and pale green (on stock `LED_Rectangular_W7.62mm_H4.55mm_P5.08mm_R3`), and a 3-digit 0.56-inch red 7-segment module 37.8 x 19 x 8 mm (on stock `CA56-12EWA`, turned 90) | | stock footprints; set the model (`LED_LightBar_21.3x6.2x5mm_Green_OnRect7.62x4.55` / `_Red_` / `_PaleGreen_`, `Display_7Seg_3Digit_0.56in_37.8x19x8mm_Red_OnCA56-12`) | VRML + STEP | sizes and colours from the photo |

---

### Sega Saturn controller socket (as fitted on the Sega Super Prologue 21 SKC-1000 pad-port board)

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Saturn controller socket, 9 contacts at 2.0 mm, right angle, two shield tabs `SH`; the model is one socket, and `Sega_Saturn_Controller_Socket_Pair_P45.2mm` draws the two-socket moulding on the first socket of a pair | | `Sega_Saturn_Controller_Socket_1x09_P2.00mm_Horizontal` | VRML + STEP | pitch, tabs, mouth and board edge measured on photos; drills and pads chosen here |

---

### Sega Super Prologue 21 CD drive board (Hitachi JA00292 'MECHA PWB') parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| ROHM BA6798S 4-channel BTL CD driver, SDIP-M24 with heat-sink fin (1.778 mm, rows 15.24, two 4.2 mm fin holes) | | `SDIP-24_W15.24mm_P1.778mm_ROHM_SDIP-M24` | VRML + STEP, marked | data sheet; fin holes and marking from board photos |
| QFP-56, 10 x 10 mm, 0.65 mm (plain, pin-1 dimple) | | `QFP-56_10x10mm_P0.65mm` | VRML + STEP | lead count and span from a close-up photo; land as KiCad's MO-112 PQFP-52 |
| SSOP-16, 4.4 x 6.6 mm, 0.8 mm (ROHM SSOP-A16 class) | | `SSOP-16_4.4x6.6mm_P0.8mm` | VRML + STEP | ROHM package catalogue and a board photo |
| Flat-cable socket, 20 contacts at 1.0 mm in two staggered THT rows, pale grey | | `FFC_1x20_P1.00mm_THT_Staggered_Horizontal` | VRML + STEP | measured on photos; height assumed |
| 7 mm shielded adjustable coil, pins 3 + 2 and two can lugs `SH` | | `L_Shielded_Adjustable_7.4x7.4mm_P2.20x4.65mm` | VRML + STEP | joints measured on one photo; height assumed |
| White upright side-adjust trimmers marked 23L / 24T (on stock `Potentiometer_Runtron_RM-063_Horizontal`), a Hitachi FP-64A QFP-64 with the round emblem (on stock `PQFP-64_14x14mm_P0.8mm`), a brown dipped flat-lying part (on stock `C_Disc_D7.5mm_W2.5mm_P5.00mm`), a beige 16-way 1.0 mm FFC connector (on stock `TE_1-84952-6_1x16-1MP_P1.0mm_Horizontal`) | | stock footprints; set the model (`Trimmer_6mm_Upright_White_23L_OnRM-063` / `_24T_`, `QFP-64_14x14mm_Hitachi_FP-64A_RoundLogo`, `CP_Dipped_Brown_8.5x3.2mm_Flat_OnC_Disc_P5.00mm`, `FFC_1x16_P1.00mm_Beige_OnTE_1-84952-6`) | VRML + STEP | sizes and colours from the photos |

---

### Sega Super Prologue 21 Phylon modem board (SKC-1000) parts

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| PLCC-44 with long pads (outer ends at ±9.45 mm); body: Signetics P80C32IBAA with its print | | `PLCC-44_16.6x16.6mm_P1.27mm_LongPads` | VRML + STEP, marked | pad ends and marking measured on a board photo |
| Phylon 0202 and PHY115P-2 in PLCC-68 (on `PLCC-68_24.2x24.2mm_P1.27mm_LongPads`) | | set the model (`PLCC-68_24.2x24.2mm_Phylon_0202`, `PLCC-68_24.2x24.2mm_Phylon_PHY115P-2`) | VRML + STEP, marked | markings measured on a board photo |
| Three-electrode gas discharge arrester, Ø8 x 13 mm, lying flat, three leads at 5.0 mm | | `GDT_3Electrode_D8.0mm_L13.0mm_P5.00mm_Horizontal` | VRML + STEP | body measured on photos; leads inferred |
| 6-position side-entry modular jack, PCB pins at 1.27 mm in two rows 2.54 apart, grey, 13 mm tall | | `ModularJack_6P6C_Horizontal_P1.27mm_Staggered` | VRML + STEP | pitch from the board's pin legends; body measured on photos |
| One SO land for 3.9 and 5.3 mm bodies: 8, 14 and 16 pins, pads 3.6 mm long, 12.0 mm outside to outside | | `SO-8_3.9-5.3mm_P1.27mm_LongPads`, `SO-14_...`, `SO-16_...` | stock SOIC | measured on a board photo |
| 2.0 mm side-entry headers with top windows, 13-way beige and 6-way white (on stock JST PH S-type), an EI-30 line transformer lying flat with a copper band (on stock `Transformer_CHK_EI30-2VA_1xSec`), a red dipped film capacitor (on stock `C_Rect_L18.0mm_W5.0mm_P15.00mm_FKS3_FKP3`), a dark green disc varistor (on stock `RV_Disc_D12mm_W5mm_P7.5mm`), a yellow dipped bead (on stock `R_0805_2012Metric`) | | stock footprints; set the model (`Header_1x13_P2.00mm_SideEntry_Windowed_Beige_OnJST_PH_S13B`, `Header_1x06_..._White_OnJST_PH_S6B`, `Transformer_EI30_LyingFlat_CopperBand_OnCHK_EI30-2VA`, `C_Film_Dipped_Red_18x4.5x12.5mm_OnC_Rect_P15.00mm`, `Varistor_Disc_DarkGreen_D10mm_W3mm_OnRV_Disc_P7.5mm`, `Bead_Dipped_Yellow_D3.6mm_Leaded_OnR_0805`) | VRML + STEP | sizes and colours from the photos |

---

### Bagel Related

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| Pericom PT8A2514A toaster controller (timer, defrost, reheat, bagel), DIP-8 | `PT8A2514A` | stock `Package_DIP:DIP-8_W7.62mm` | stock | Pericom datasheet (exact) |
| HS-11036 press-fit heat sink: a plain bagel, 110 x 36 mm | `HS-11036`; `HS-11036_Thermal` for SPICE | `Heatsink_Bagel_HS-11036_D110mm_H36mm` | coloured VRML + STEP | own datasheet in `docs/datasheets/` (nominal envelope) |

---

### Covered by stock KiCad

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| APMemory APS6404L / ESP-PSRAM64H 8 MB QSPI PSRAM (Teensy 4.1 add-on) | stock `Memory_RAM:APS6404L-SQRx-SN` | stock `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` | stock | datasheet (SOP-8 150 mil) |
| TI SN74AHCT125N quad bus buffer | stock `74xx:74AHCT125` | stock `Package_DIP:DIP-14_W7.62mm` | stock | datasheet |
| onsemi H11L1M Schmitt-trigger optocoupler | stock `Isolator:H11L1` | stock `Package_DIP:DIP-6_W7.62mm` | stock | datasheet |
| Recom R-78E5.0-0.5 switching regulator, SIP-3 | stock `Regulator_Switching:R-78E5.0-0.5` | stock `Converter_DCDC:Converter_DCDC_RECOM_R-78E-0.5_THT` | stock | datasheet |
| Same Sky SJ1-3523N 3.5 mm stereo jack | stock `Connector_Audio:AudioJack3` | stock `Connector_Audio:Jack_3.5mm_CUI_SJ1-3523N_Horizontal` | stock | datasheet |
| TE 2485264-2 (14) and 1-2199298-1 (6) DIP sockets | (with the IC) | stock `Package_DIP:DIP-14_W7.62mm_Socket`, `DIP-6_W7.62mm_Socket` | stock | TE drawings |
| Lite-On LTL-4221N / LTL-4231N 3 mm LEDs | stock `Device:LED` | stock `LED_THT:LED_D3.0mm` | stock | datasheet (T-1) |
| Yageo MFR-25 1/4 W metal film resistors | stock `Device:R` | stock `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal` | stock | |
| Vishay K104K15X7RF5TL2 0.1 µF 2.5 mm MLCC | stock `Device:C` | stock `Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm` | stock | K series datasheet |
| Würth 61304011121 / 61302011821 headers, Samtec SSW-122-01-T-S socket | stock `Connector_Generic:Conn_01xNN` | stock `PinHeader_1x40`, `PinSocket_1x20`, `PinSocket_1x22` | stock | datasheets |
| 3M N2516-6002RB 2x8 box header | stock `Connector_Generic:Conn_02x08_Odd_Even` | stock `Connector_IDC:IDC-Header_2x08_P2.54mm_Vertical` | stock | |
| Panasonic EEU-FC1J470 (47 µF 63 V, 8 x 11.5, 3.5 mm) and EEU-FC1H220 (22 µF 50 V, 5 x 11, 2 mm) | stock `Device:C_Polarized` | stock `Capacitor_THT:CP_Radial_D8.0mm_P3.50mm`, `CP_Radial_D5.0mm_P2.00mm` | stock | distributor data |
| Rohm DTA114E / DTC114E digital transistors, Toshiba 2SA1162 / 2SC2712 (harmony board Q2-Q9, markings read, not verified) | stock `Transistor_BJT:DTA114E`, `DTC114E`, `Device:Q_PNP_BEC` / `Q_NPN_BEC` | stock `Package_TO_SOT_SMD:SOT-23`, `SC-59` | stock | marking codes |
| Shrouded wire-to-board headers (harmony board CN7-CN17, PH4P): about 2.5 and 2.0 mm pitch, not measured | stock `Connector_Generic:Conn_01xNN` | stock `Connector_JST:JST_XH_BnB-XH-A_1xNN_P2.50mm_Vertical`, `JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical` as candidates | stock | pitch estimated from photos |

---

### Prototyping boards

| Part | Symbol | Footprint | 3D | Geometry source |
|---|---|---|---|---|
| ElectroCookie full-size solderable breadboard PCB | (mechanical) | `ElectroCookie_Breadboard_Full` | | vendor drawing (exact), rails from photos |
| ProtoSupplies PSB-1 MCU proto board with DC input | (mechanical) | `ProtoSupplies_PSB-1`, `ProtoSupplies_PSB-1_DCKit` | board STEP (bare / with kit); the DCKit carrier shows the kit parts | vendor drawing, CAD renders, the board itself |
| PSB-1 pieces used to redraw the board | | `ProtoSupplies_PSB-1_Grid`, `PSB-1_Header_2x20_Breakout`, `PSB-1_Header_2x10_Staggered_Breakout` | | same |
| M3 hex standoff, 6 mm (mechanical, used in the parts preview) | (mechanical) | `Standoff_M3_H6mm` | VRML + STEP | nominal |

Also included: silkscreen logo footprints in two sizes each (`Logo_TBD_*`, `Logo_Star_*`), filled polygons on F.SilkS
with no pads, made by `tools/gen_logos.py` from a PNG. Point the script at your own artwork to make more.

`docs/components.md` describes each part, lists the source of every dimension, and flags what is still only estimated.

## Installing by hand

The installer in [Getting started](#getting-started) does all of this for you.

Requires KiCad 9.0 (the files use the 9.0 formats).

1. Clone or download this repository somewhere permanent, for example `~/kicad/tbd-kicad`.
2. In KiCad, open *Preferences > Configure Paths* and add a variable `TBD_KICAD_DIR` whose value is that directory.
   The footprints reference their 3D models as `${TBD_KICAD_DIR}/lib/3d/...`, so without it the models do not show.
   The best-effort datasheets in `docs/datasheets/` are linked from their symbols through the same variable.
   Japanese (`_ja`), French (`_fr`) and Spanish (`_es`) machine translations sit beside them; the English edition prevails.
3. *Preferences > Manage Symbol Libraries*, Global tab: add `${TBD_KICAD_DIR}/lib/tbd.kicad_sym` with nickname `tbd`.
4. *Preferences > Manage Footprint Libraries*, Global tab: add `${TBD_KICAD_DIR}/lib/tbd.pretty` with nickname `tbd`.

Keep the nickname `tbd`: every symbol's Footprint field is pre-filled as `tbd:<footprint>`, so placing a symbol gives you
the footprint and 3D model with no further assignment. To use the library in a single project instead of globally,
copy `projects/teensy-panel/sym-lib-table` and `fp-lib-table` next to your project file and edit the paths.

Not using a path variable? Add the libraries by absolute path and run a find-and-replace of `${TBD_KICAD_DIR}` in
`lib/tbd.pretty/*.kicad_mod`; nothing else in the repository depends on it.

## Conventions

- **Pin numbers follow the module's silkscreen or vendor drawing**, counted the way you would read the board (the
  Teensy and ESP32 symbols keep their upstream numbering). Pin names are the names printed on the module.
- **Modules with right-angle headers** (KY-040, TK103) have a *carrier* footprint: a 1xN row of holes with the module
  standing perpendicular on the -Y side. The 3D model shows the module standing.
- **Modules with straight headers** are modelled sitting on soldered male headers, board 2.54 mm above the carrier.
- **Prototyping boards** name their pads after the net they belong to (`L12` for strip holes A-E of row 12 on the
  ElectroCookie, `G`, `V1`-`V7`, `VIN`, `a7` on the PSB-1), so every hole of a strip or rail carries the same pad
  number. The copper lines in those footprints are decoration for the 3D view; KiCad 9 does not treat same-numbered
  pads as connected, so add board-level tracks along the strips if you want the ratsnest to understand the board
  (`projects/teensy-panel` shows how).
- **Mounting holes** are non-plated unless the vendor board plates them (Adafruit's are plated).
- **Logo footprints** are board-only, excluded from the BOM and position files; flip them for the back side.

## How accurate is it

Exact means the geometry comes from vendor CAD, a dimensioned drawing or a STEP file; those parts are safe to drill from.
Items measured from photos (GC9A01 outline and holes, KY-040 board size, RP2040-Zero back pads, ElectroCookie rail
length, the PSB-1 input-section component positions) are close but should be checked with calipers before a panel is
cut. The PSB-1 footprints keep the seven V bus columns as separate nets because the vendor renders show them as
separate copper; measure your board and set `V_COMMON = True` in `tools/psb1_geometry.py` if they are joined.

If you find an error, open an issue with a measurement or a drawing and it gets fixed in the generator.

## Example projects

- **`projects/teensy-panel`**: a Teensy 4.1 front panel (round display, encoder, I2S DAC) built on the ElectroCookie
  board. The PCB is a build guide rather than a fab file: sockets, modules and every jumper wire routed hole-to-hole and
  rendered as 22 AWG wire in the 3D viewer, with a wiring map (`WIRING.md`) and cut list (`WIRES.md`).
- **`projects/parts-preview`**: the board pictured below, every other part placed for a look in the 3D viewer;
  the PSB-1 sits on 6 mm standoffs as a separate board with the small breakouts plugged into it.
- **`projects/midi-shield`**: the K194725ASJH Arduino MIDI shield redrawn: schematic (6N138 input, TX output, THRU,
  upload switch, reset, D2-D13 and A0-A5 broken out to the proto rows), a routed two-layer layout in the true top-view frame, and the source of the
  `MIDI_Shield_K194725ASJH` footprint and `lib/3d/MIDI_Shield_K194725ASJH.step`. Also adds the DIN-5 socket and
  slide switch footprints it is built from.
- **`projects/psb-1`**: the ProtoSupplies PSB-1 itself redrawn in KiCad: schematic of the DC-input section and headers,
  the full layout with every bus, strip and breakout trace, and two board files, `psb-1.kicad_pcb` with the component
  kit fitted and `psb-1-bare.kicad_pcb` as sold. `lib/3d/ProtoSupplies_PSB-1*.step` are exported from them.

![All parts placed on a preview board](docs/images/parts-preview.png)

![teensy-panel in the 3D viewer](docs/images/teensy-panel.png)

![midi-shield in the 3D viewer](docs/images/midi-shield.png)

## Layout and regenerating

```
install.sh, .zsh, .ps1    the installers
lib/tbd.kicad_sym         all symbols                   <- tools/gen_lib.py
lib/tbd.pretty/           all footprints                <- tools/gen_lib.py, tools/gen_logos.py
lib/3d/                   VRML + STEP bodies            <- tools/build_models.py (FreeCAD); Teensy STEP from XenGi;
                                                           *_<Colour> <- tools/colour_stock_models.py (KiCad's models)
lib/spice/                simulation models
lib/vendor/               upstream files the generator reads, with their licences
artwork/                  logo sources and logos.json; rom-bodies/ holds the labelled ROM specs
docs/components.md        part reference and dimension sources
projects/                 example projects              <- tools/gen_teensy_panel.py, gen_parts_preview.py, gen_psb1.py
tools/                    the generators (Python 3, KiCad's pcbnew module for the projects, FreeCAD for the models)
```

```
python3 tools/gen_lib.py                        # symbols and footprints
freecad.cmd tools/build_models.py               # 3D bodies (run from a path FreeCAD can read; snap builds cannot see /tmp)
EPROM_LABEL=<spec.json> freecad.cmd tools/build_models.py    # one chip body from a spec: a labelled EPROM or a ROM's own lot marking (artwork/rom-bodies/)
blender -b --factory-startup -P tools/build_bagel.py    # the HS-11036 bagel: VRML, .blend and picture (Blender 5)
python3 tools/colour_stock_models.py           # coloured-housing copies of stock JST, IDC and pin-header models (variants listed in it)
python3 tools/gen_logos.py artwork/logos.json   # logo footprints (needs potrace)
python3 tools/gen_teensy_panel.py               # projects/teensy-panel
python3 tools/gen_parts_preview.py              # projects/parts-preview
python3 tools/gen_psb1.py                       # projects/psb-1 (geometry shared with gen_lib.py in tools/psb1_geometry.py)
python3 -I tools/eagle_dump.py <board.brd>      # pads, outline and nets of an EagleCAD board, for new parts
```

Adding a part means adding a block to `gen_lib.py` (symbol pin list, pad coordinates, outline) and, if you want a body,
a builder in `build_models.py`. Checks used before committing: `kicad-cli sym export svg`, `kicad-cli fp export svg`,
`kicad-cli sch erc` on the example schematic and `kicad-cli pcb render` on the example boards.

## Vendor files

Redistributable upstream sources live in `lib/vendor/`: XenGi's Teensy library (MIT), Espressif's KiCad library
(CC-BY-SA 4.0, converted from the KiCad 10 format) and Adafruit's EagleCAD boards (CC-BY-SA 3.0). Vendor files
and documentation without clear redistribution terms are not duplicated here; `docs/components.md` says where they came
from. That is why the TK103 footprint has no 3D model.

## Licence

Library content CC-BY-SA 4.0 with the KiCad library exception, tools MIT, vendored items under their own terms.
See `LICENSE.md`.
