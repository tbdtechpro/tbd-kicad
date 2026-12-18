# Component reference

Everything in `lib/tbd.kicad_sym` and `lib/tbd.pretty/`, with the source of every
dimension and what is still unverified. Regenerate the library with `python3 tools/gen_lib.py`.

| Part | Symbol | Footprint | Geometry confidence |
|---|---|---|---|
| Teensy 4.1 | `Teensy_4.1` (67 pins) | `Teensy41` + STEP | exact (XenGi libraries, MIT) |
| DFRobot Beetle RP2350 | `Beetle_RP2350_DFR1188` | `Beetle_RP2350_DFR1188_THT`, `_SMD` | exact (pad pitch/rows from DFRobot CAD V1.0, redrawn) |
| 2.8" ILI9341 SPI TFT | `TFT_2.8in_ILI9341_SPI_MSP2806` | `TFT_2.8in_ILI9341_SPI_MSP2806` | exact (lcdwiki MSP2806_Size.pdf) |
| 1.5" SH1107 OLED I2C | `OLED_1.5in_SH1107_128x128_I2C` | `OLED_1.5in_SH1107_128x128_I2C` + VRML/STEP | PCB, holes, header, glass by calipers |
| 2.42" SSD1309 OLED I2C | `OLED_2.42in_SSD1309_128x64_I2C` | `OLED_2.42in_SSD1309_128x64_I2C` + VRML/STEP | exact (lcdwiki MC242GX size drawing) |
| Vicharak Shrike-lite | `Shrike-lite` | `Shrike-lite` + VRML/STEP | exact (vendor KiCad board) |
| 1.28" round GC9A01, 7-pin | `GC9A01_Round_1.28in_7pin` | `GC9A01_Round_1.28in_7pin` | header exact, outline approximate |
| KY-040 encoder module | `KY-040_Rotary_Encoder_Module` | `KY-040_Module_RA_Header` | header exact, module size approximate |
| ProtoSupplies TRRS jack breakout | `TRRS_3.5mm_Jack_Breakout` | same + VRML/STEP | PCB size from the listing, header and jack from photos |
| ProtoSupplies WS2812 LED module | `WS2812_RGB_LED_Module` | same + VRML/STEP | PCB size from the listing, headers and holes from photos |
| ProtoSupplies MicroSD module | `MicroSD_Card_Module_SPI_3V3` | same + VRML/STEP | PCB size from the listing, header and holes from photos |
| Teansic USB-C breakout | `USB-C_Breakout_16P_6pin` | same + VRML/STEP | PCB size from the listing, header, holes and receptacle from photos |
| 6 mm 2-lead tactile pushbutton | stock `Switch:SW_Push` | `SW_Push_6x6mm_2pin_P5.08mm` + VRML/STEP | body and lead spacing from the listing |
| Same Sky SDS-50J DIN-5 receptacle | stock `Connector:DIN-5_180degree` | `DIN-5_180deg_SameSky_SDS-50J` + VRML/STEP | exact (SDS-J datasheet) |
| CUI UJ2-AH-4-TH USB-A receptacle | stock `Connector:USB_A` | `USB_A_CUI_UJ2-AH-4-TH_Horizontal` + VRML/STEP | pattern exact (vendor data), shell height nominal |
| Fair-Rite 2743001112 bead on lead | stock `Device:FerriteBead` | `FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm` + VRML/STEP | exact (data sheet) |
| Cal Test CT3151V1 banana jack | stock `Connector:Conn_01x01` | `Banana_CalTest_CT3151V1_Vertical` + VRML/STEP | exact (Cal Test drawing) |
| Johnson 105-075x tip jack | stock `Connector:TestPoint` | `TipJack_Johnson_105-075x_Horizontal_P10.16mm` + VRML/STEP | pins from the 2020 board, unverified |
| Bourns MF-R110 PPTC | stock `Device:Polyfuse` | `Fuse_Bourns_MF-R110` + VRML/STEP | exact (datasheet) |
| Delevan 4211R-29 bead | stock `Device:FerriteBead` | `FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm` + VRML/STEP | body from listing |
| Same Sky TB001-500-04 terminal block | stock `Connector:Screw_Terminal_01x04` | `TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm` + VRML/STEP | exact (datasheet) |
| Bourns RLB0914 radial inductor | stock `Device:L` | `L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914` + VRML/STEP | exact (RLB datasheet) |
| Adam Tech BHR-12/20-VUA box headers | stock `Connector_Generic:Conn_02xNN_Odd_Even` | `IDC-Header_2x06/2x10_P2.54mm_Vertical_AdamTech_BHR-xx-VUA` + VRML/STEP | exact (Adam Tech drawing) |
| Neutrik NMJ6HCD2 1/4" jack | stock `Connector_Audio:AudioJack3_Switch` | `Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal` + VRML/STEP | exact (Neutrik ST-NMJ6HCD2) |
| Same Sky PJ-102AH barrel jack | stock `Connector:Barrel_Jack_Switch` | `BarrelJack_SameSky_PJ-102AH_Horizontal` + VRML/STEP | exact (Same Sky drawing) |
| WIMA MKS2 1.0 µF 63 V film cap | stock `Device:C` | `C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2` + VRML/STEP | exact (WIMA datasheet) |
| Same Sky CMS-160925-078S speaker | stock `Device:Speaker` | `Speaker_SameSky_CMS-160925-078S` + vendor STEP | exact (datasheet) |
| APS6404L 8 MB PSRAM | stock `Memory_RAM:APS6404L-SQRx-SN` | stock `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` | datasheet |
| RP2040-Zero form factor | `RP2040-Zero` | `RP2040-Zero` | edge pins exact (Waveshare drawing), back pads approximate |
| ESP32-S3-DevKitC-1 | `ESP32-S3-DevKitC-1` | `ESP32-S3-DevKitC-1` | exact (Espressif library, CC-BY-SA 4.0) |
| Waveshare RP2350B-Plus-W | `RP2350B-Plus-W` | `RP2350B-Plus-W` + VRML/STEP | pins exact (Waveshare drawing), back pads from photos |
| TK103 PCM5102A I2S DAC | `TK103_PCM5102A_I2S_DAC` | `TK103_Module_RA_Header` + STEP | exact (vendor STEP) |
| MIDI shield (K194725ASJH) | `MIDI_Shield_DIN5x3_6N138` | `MIDI_Shield_K194725ASJH` + STEP | header pattern exact (UNO), parts placed from photos/calipers |
| DIN-5 PCB socket (MIDI shield) | stock `Connector:DIN-5_180degree` | `DIN-5_180deg_PCB_Socket` + VRML/STEP | pin spacing from calipers, lugs and body from photos |
| SPDT slide switch, 2.5 mm (MIDI shield) | stock `Switch:SW_SPDT` | `SW_Slide_SPDT_P2.5mm_Lugs` + VRML/STEP | pitch and lug spacing from photos |
| ElectroCookie full breadboard | none (mechanical) | `ElectroCookie_Breadboard_Full` | outline/holes exact, rail length approximate |
| Adafruit PCM510x I2S DAC | `Adafruit_PCM510x_I2S_DAC` | `Adafruit_PCM510x_I2S_DAC` + VRML/STEP | exact (Adafruit EagleCAD board) |
| Adafruit TXB0104 breakout | `Adafruit_TXB0104_Level_Shifter` | `Adafruit_TXB0104_Breakout` + VRML/STEP | exact (Adafruit EagleCAD board) |
| Adafruit BSS138 4-ch level shifter | `Adafruit_BSS138_4ch_Level_Shifter` | `Adafruit_BSS138_Level_Shifter` + VRML/STEP | exact (Adafruit EagleCAD board) |
| Adafruit PAM8302 mono amplifier | `Adafruit_PAM8302_Mono_Amplifier` | `Adafruit_PAM8302_Mono_Amplifier` + VRML/STEP | exact (Adafruit EagleCAD board) |
| Kycon STX-3120-3B 3.5 mm jack | `AudioJack_3.5mm_STX-3120-3B` | `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal` + VRML/STEP | exact (Kycon drawing) |
| Sharp PC900V photocoupler | `PC900V` | stock `Package_DIP:DIP-6_W7.62mm` | exact (Sharp drawing) |
| Toshiba TLP2962 photocoupler | `TLP2962` | stock `Package_DIP:DIP-8_W7.62mm` | exact (Toshiba drawing) |
| ProtoSupplies PSB-1 proto board | none (mechanical) | `ProtoSupplies_PSB-1`, `_DCKit`, `_Grid`, `PSB-1_Header_*` + STEP | outline/holes/grid exact, input-section parts +/-0.15 mm, V-rail continuity unverified |
| Roland RSP2 / Ricoh RF5C332 (best-effort) | `RF5C332` | `QFP-100_14x20mm_P0.65mm_RF5C332` + stock PQFP STEP | pins KNOWN (VS-880EX service notes); body 14 x 20 mm, 0.65 mm pitch INFERRED from photos; pin types INFERRED |
| Roland ESP2 / Toshiba TC170C140AF-003 (best-effort) | `TC170C140AF-003` | `QFP-144_28x28mm_P0.65mm_TC170C140AF-003` + stock PQFP STEP | pins KNOWN (two VS-880EX drawings); body 28 x 28 mm, 0.65 mm pitch INFERRED; pin types INFERRED |
| Hitachi H8/3040 HD6433040F | `HD6433040F` | stock `Package_QFP:LQFP-100_14x14mm_P0.5mm` | exact (H8/3040 manual Table 1-2, Fig. F-1) |
| Mitsubishi M51953AFP reset IC | `M51953AFP` | `SOP-8_4.4x5.0mm_P1.27mm` + VRML/STEP | exact (Renesas REJ03D0776-0200) |
| Panasonic MN41C4256ASJ DRAM | `MN41C4256ASJ` | `SOJ-20-26_7.62x17.15mm_P1.27mm` + VRML/STEP | exact (Panasonic datasheet page 22) |
| NEC uPD63200GS audio DAC | `uPD63200GS` | stock `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` | exact pins (NEC S10300JJ2V0DS00); body 5.6 vs 5.3 mm |
| Toshiba TC7WU04F inverter | `TC7WU04F` | `SOP-8_3.1x5.0mm_P1.27mm` + VRML/STEP | exact (Toshiba 2009-09-30) |
| AKM AK5345-VS audio ADC (best-effort) | `AK5345-VS` | stock `Package_SO:SOIC-28W_7.5x18.7mm_P1.27mm` | pin map INFERRED from the AK5340-VS sibling; package from the AKM catalogue |
| Toshiba TC74HC00AF EIAJ SOP-14 | stock `74xx:74HC00` | `SOP-14_5.3x10.3mm_P1.27mm` + VRML/STEP | exact (Toshiba 2026-04-21) |
| Epson SG-531P oscillator, formed leads | stock `Oscillator:SG-531` | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads` + VRML/STEP | body and lead positions exact (Epson); lead reach from a photo |

Redistributable vendored sources live in `lib/vendor/` (Teensy: MIT; Espressif: CC-BY-SA 4.0; Adafruit EagleCAD boards: CC-BY-SA 3.0); 3D models in `lib/3d/`. Vendor documents and models without redistribution terms (DFRobot CAD/PDFs, lcdwiki drawing, Waveshare images, Lonely Binary guide and STEP) stay in the private overlay repo and are only linked here. Footprints reference models as
`${TBD_KICAD_DIR}/lib/3d/...`; set the `TBD_KICAD_DIR` path variable to the checkout (Preferences > Configure Paths).

## Teensy 4.1 (PJRC)

- i.MX RT1062, Cortex-M7 600 MHz, 8 MB flash, micro SD, USB host and device, Ethernet PHY, bottom pads for
  PSRAM and flash. 3.3 V logic, pins are not 5 V tolerant. 3.3 V regulator output rated 250 mA.
- Board 60.96 x 17.78 mm (2.4 x 0.7 in). Two rows of 24 pins at 2.54 mm, rows 15.24 mm (0.6 in) apart.
- Symbol/footprint numbering (XenGi): pins 1-24 are the left column with USB at the top (1 = GND, 2 = D0 ...
  15 = 3V3, 16-24 = D24-D32); pins 25-48 are the right column from the SD end upward (25 = D33 ... 34 = GND,
  35 = D13 ... 46 = 3V3, 47 = GND, 48 = VIN); 49 = VUSB; 50-54 = VBAT/3V3/GND/PROGRAM/ON_OFF; 55-59 USB host;
  60-65 Ethernet; 66-67 USB device D-/D+.
- Pins 46 (3V3) and 47 (GND) are typed power output so they drive the power nets in ERC.
- The XenGi STEP is uncoloured (two fused solids). `tools/build_models.py` writes `Teensy_4.1_Assembly.wrl`
  coloured by face height (board green, parts black, USB and SD shells silver); the footprint references the
  `.wrl` and KiCad substitutes the `.step` on STEP export.
- References: PJRC pinout cards 11a/11b, Teensy 4.1 schematic and dimension drawings (pjrc.com), NXP IMXRT1060 RM/CEC/errata.

## DFRobot Beetle RP2350 (DFR1188)

- RP2350A, USB-C, TP4057 LiPo charger with BAT pad, RT9080 3.3 V LDO, BOOT and RST buttons, user LED on GPIO 25.
  20.5 x 25 mm, 1.0 mm PCB.
- Pads (DFRobot CAD): 1-8 left column top to bottom = GND, 3V3, GPIO0, 1, 4, 5, 8, 9; 9-16 right column bottom
  to top = GPIO16, 18, 19, 26, 27, VCC, GND, BAT. VCC is the USB 5 V rail.
- DFRobot's "datasheet" download is Raspberry Pi's RP2350 chip datasheet, not a board document. Wiki: https://wiki.dfrobot.com/SKU_DFR1188_Beetle_RP2350

## 2.8" ILI9341 SPI TFT (DIANN listing; lcdwiki MSP2806 no-touch / MSP2807 touch)

- 240 x 320, ILI9341V, 4-wire SPI, 5 V or 3.3 V supply (onboard LDO), 3.3 V logic. micro SD socket on SPI.
- PCB 50.00 x 86.00 mm. Holes 3.2 mm (4.7 mm ring) on a 44.00 x 76.08 mm pattern, 3.00 mm from the top and
  side edges. 14-pin header J2 2.00 mm from the bottom edge, pin 1 (VCC) 8.49 mm from the left edge. 4-pin SD
  header J4 6.40 mm from the top edge, centred. LCD glass 50.0 x 69.2 starting 9.30 mm from the top; active area
  43.2 x 57.6.
- Pins: 1 VCC, 2 GND, 3 CS, 4 RESET, 5 DC, 6 SDI(MOSI), 7 SCK, 8 LED, 9 SDO(MISO), 10 T_CLK, 11 T_CS, 12 T_DIN,
  13 T_DO, 14 T_IRQ; 15 SD_CS, 16 SD_MOSI, 17 SD_MISO, 18 SD_SCK. The no-touch board keeps the touch pins on
  the header with the XPT2046 unpopulated.
- The 2.4" module (lcdwiki MSP2402) is the smaller sibling: 42.72 x 77.18 mm, same pinout.

## 1.28" round GC9A01, 7-pin (Teyleten Robot listing)

- 240 x 240 IPS, GC9A01, 4-wire SPI, 3.3 V. Pins: 1 VCC, 2 GND, 3 SCL, 4 SDA, 5 DC, 6 CS, 7 RST
  (VCC has the square pad). Silkscreen note: R8 pulls CS low so CS and RST may be left unconnected.
- Footprint: header exact (2.54 mm, pin 1 at x = -7.62). Round outline dia 37.5 mm, tab 27 x 7.5 mm, M2 holes
  at +/-11.5 mm from the header centre are estimates from photos and listings (38 x 45.5 mm overall).
  **Measure the module before cutting a panel.**
- 3D model `lib/3d/GC9A01_Round_1.28in_7pin.wrl/.step` (built by `tools/build_models.py`): PCB, glass, 7-pin
  male header underneath; same estimates as the footprint.

## KY-040 rotary encoder module

- EC11-style encoder with push switch, 10 k pull-ups on CLK and DT to "+", SW shorts to GND when pressed.
  5-pin right-angle header: 1 GND, 2 +, 3 SW, 4 DT, 5 CLK (numbering is ours; the module has no numbers).
- The footprint is a carrier: a 1x5 pin row where the module plugs in, standing perpendicular on the -Y side.
  Module PCB about 26 x 19 mm (listings disagree; not measured).
- 3D model `lib/3d/KY-040_Module.wrl/.step` is built by `tools/build_models.py` from those estimates: board, EC11
  body, bushing, 6 mm shaft, right-angle pins. Knob not modelled.

## RP2040-Zero form factor (QIQIAZI board)

- Your board is an RP2040 (4 MB flash, WS2812 on GP16, USB-C, BOOT/RESET). The listing image that came with it
  shows an RP2350A sibling; the footprint is the same either way.
- 18.00 x 23.50 mm, R1 corners (Waveshare drawing): side columns 15.24 mm apart starting 1.59 mm below the top
  edge; bottom row ends 3.92 mm from the right edge. Pins 1-9 left (5V, GND, 3V3, GP29, 28, 27, 26, 15, 14),
  10-14 bottom (GP13..GP9), 15-23 right bottom-up (GP8..GP0).
- Back solder pads 24-33 (GND, GP25..GP17) are placed from a photo at 2.0 mm pitch: approximate.

## Waveshare RP2350B-Plus-W

- RP2350B (dual Cortex-M33 / Hazard3 at 150 MHz, 520 KB SRAM), 16 MB W25Q128 flash, Raspberry Pi Radio Module 2
  (Wi-Fi 4, BT 5.2) on GP36 WL_ON, GP37 WL_D, GP38 WL_CS, GP39 WL_CLK, USB-C, BOOT and RESET buttons, ME6217 3.3 V
  LDO (CE on 3V3_EN, pulled to VSYS), MBR230 Schottky from VBUS to VSYS, VSYS sense on GP46 via a FET divider,
  VBUS detect through the radio module's GPIO2. LED2 (red) on GP23, LED1 (red) on the radio module's WL_GPIO0.
  PSRAM footprint on the back is unpopulated, CS on GP47. 41 GPIO on pads: GP0-22 and GP40-42 (ADC0-2) on the
  40-pin Pico 2 W edge pattern, GP24-35 and GP43-45 on 15 back pads. No SWD pads. All from the Waveshare schematic.
- Pin 1-40 names follow the Pico 2 W except pins 31/32/34 = GP40/GP41/GP42 (RP2350B puts the ADC on GP40-47).
  Back pads are pins 41-55 in GPIO order (41 = GP24 ... 52 = GP35, 53-55 = GP43-45).
- Geometry: 21.00 x 51.00 mm board (Waveshare drawing; calipers 51.0), pins at 2.54 mm pitch in rows 17.78 mm apart,
  first pin 1.25 mm from the top edge; USB-C 8.95 mm wide, 1.3 mm proud; radio module 16.0 mm wide with the antenna
  end 4.92 mm past the bottom edge on the drawing, 5.7 mm by calipers (the footprint uses 5.7). Back pads 1.5 mm
  square on a 2.54 mm grid centred on the board, three rows about 0.5 mm below pins 24/23/22, read from photos
  (private overlay `reference/photos/rp2350b-plus-w/`): +/-0.3 mm. Front-frame column order, left to right:
  GP24-26, GP27-29, GP30-32, GP33-35, GP43-45 (top to bottom within a column).
- 3D body from `tools/build_models.py`: board, castellations, headers, USB-C, buttons, LDO, RP2350B, crystal, the
  radio module with its antenna overhang, flash and PSRAM site and the labelled pads on the back.

## ESP32-S3-DevKitC-1 "Gold Edition" N16R8

- ESP32-S3-WROOM-1 N16R8 (16 MB flash, 8 MB octal PSRAM), CH340K UART USB-C and native USB-C, WS2812 on
  GPIO 48, AMS1117-3.3. 2 x 22 pins at 2.54 mm, rows 22.86 mm apart, board 62.74 x 25.40 mm.
- GPIO 35-37 are taken by the octal PSRAM; GPIO 0/3/45/46 are strapping pins.
- Symbol and footprint are Espressif's (CC-BY-SA 4.0), converted from the KiCad 10 file format.

## Lonely Binary TK103 I2S DAC

- TI PCM5102A, 112 dB, line level 2.1 V RMS on a 3.5 mm jack, 3.0-3.6 V supply only. PLL locks to BCK, so no
  MCLK: use 16-bit slots at 32 kHz and up or 32-bit slots at 16 kHz. XSMT pulled high by 10 k on board; a
  GPIO driving it low mutes with a ramp.
- Pins (right-angle header): 1 GND, 2 3V3, 3 BCK, 4 DIN, 5 LRCK, 6 XSMT.
- From the vendor STEP (lonelybinary.com, kept in the private overlay as `lib/3d/TK103_PCM5102A.step`): board 22.37 x 30.37 mm, R3 corners; header holes 0.9 mm at 2.54 mm pitch centred,
  5.39 mm above the bottom edge; two 4.8 mm openings 3.2 mm in from each side at mid-height; jack centred on
  the top edge, 6 mm wide, protruding 1.5 mm.
- The standing 3D model in `TK103_Module_RA_Header` was checked with `kicad-cli pcb render`: pins through the pads, board edge on the carrier, 3.4-5 mm from the pin row.

## MIDI shield (board marking K194725ASJH)

- Arduino UNO shield: three 5-pin DIN (IN, OUT, THRU), 6N138 optocoupler on the input, slide switch that
  disconnects MIDI IN from D0/RX so sketches can still be uploaded, reset button, prototyping rows.
- Symbol pin numbers match KiCad's `Arduino_UNO_R3` symbol and `Module:Arduino_UNO_R3*` footprints.
- `MIDI_Shield_K194725ASJH` is the whole shield as a stacked module: the older 6+6 / 8+8 UNO header pattern (28
  pins: RESET..VIN, A0-A5, AREF/GND/D13-D8, D7-D0; no NC, IOREF, SDA or SCL) numbered as in the stock
  `Arduino_UNO_R3` footprint, drawn as the real top view (R3 power-pin-1 position at the origin, digital header toward
  -Y, USB end toward -X, board 57.2 x 53 mm from calipers). KiCad's stock `Module:Arduino_UNO_R3*` footprint is the
  mirror image of the board seen from above (digital header at +Y), which is why the shield no longer uses it. The
  VRML/STEP are exported from `projects/midi-shield` with the shield's pins 8.5 mm below its PCB, so the model sits
  on an 8.5 mm female header on the host.
- `projects/midi-shield` is the shield itself: schematic (`tools/gen_midi_shield.py`, geometry in
  `tools/midi_geometry.py`) and a routed layout (Freerouting). Sockets: IN and OUT open toward the USB-end edge,
  THRU toward the power/analog edge with its face just inboard of the analog header. The proto rows along the far
  edge are a header breakout: the inner row P4 = D2-D7, P5 = D8-D13, P6 = A0-A5 (traces read from the back-side
  photo, pin 1 of each row at the digital-header end), P10/P9/P7 and the outer P8 row are free holes. All six
  resistors read 221 (220 R). Part positions were rectified from photos through the header pads (about 0.5 mm);
  resistor roles (R1/R5 THRU pull-ups, R6 output pull-up) and the unused 6N138 pin 7 are from the usual circuit
  and are flagged for a meter check.
- Footprints `DIN-5_180deg_PCB_Socket` (pin 2 at the origin, opening toward -Y, pins 14.5 mm behind the face, three
  shell lugs; the 3D model is converted by `tools/convert_din5_vrml.py` from a DIN-5 socket VRML in the user's CAD
  library: the housing is scaled from that part's 21.2 x 19 mm to the measured 18 x 15.5 mm with the face 14.5 mm
  ahead of the pin row, and the pins and lugs are redrawn at the footprint's pad positions) and `SW_Slide_SPDT_P2.5mm_Lugs` (actuator toward +Y; the 2.5 mm pitch is read from photos) are the
  parts the shield is built from.

## 1.5" SH1107 128x128 OLED, I2C (HiLetgo listing; board marking GME128128-01-IIC VER:2.0)

- Golden Morning's product page documents the 9-pin SPI variant (35.69 x 46.74 mm, drawing and pin table saved in the
  private repo); the I2C board on hand is a different PCB: 4-pin header (front silk SDA SCL GND VCC, back silk VCC GND
  SCL SDA = pins 1-4), four corner holes, boost converter on the back.
- Calipers: PCB 34.0 x 47.0 mm, glass 34.2 x 37.2 mm (overhangs the PCB 0.1 mm each side), 3 mm holes with the hole
  edge 1.2 mm from the side edge and 1.5 mm from the end edge (centres 2.7 / 3.0 mm in; the hole-to-hole spacing is
  the reliable figure, the panel cut varies), header centred with its body 0.15 mm below the top edge (pins 1.42 mm in).
- Footprint frame: front view, board centre at the origin, pin 1 (VCC) at the right, glass starting 4.1 mm below the
  top edge (photo), active area 26.86 mm square centred 20.5 mm below the top edge.

## Small breakouts (ProtoSupplies TRRS jack, WS2812, MicroSD; Teansic USB-C) and the 2-lead pushbutton

- All four breakouts: front view, board centre at the origin, header pins on a 2.54 mm pitch 1.3 mm inside the edge
  they sit on. Only the PCB length and width come from the listings; header position along the edge, holes and the
  connector body are read from the product photos (about 0.5 mm) and are worth a caliper check before a tight fit.
- TRRS (14 x 18): 1x4 header on the left edge, TIP at the bottom and SLEEVE at the top; PJ-320A-style jack opening on
  the top edge. XKB's PJ-320A drawing is in the private repo.
- WS2812 (18 x 13): input header 5V/DI/GND on the left edge, output header 5V/DO/GND on the right, both in the lower
  half; 2.2 mm holes at the top corners; 5050 LED in the middle.
- MicroSD (20 x 18): 1x6 header 3V3/CS/MOSI/CLK/MISO/GND on the left edge (top to bottom), 2.2 mm holes beside it,
  push-in slot opening to the right; an inserted card adds 7 mm. 3.3 V only, 10 k pull-ups on the data lines.
- USB-C (12.7 x 21.6): 1x6 header VBUS/GND/CC1/D-/D+/CC2 along the top edge, receptacle under the first three pins
  opening on the bottom edge, 5.1 k pull-downs on CC1/CC2, 3.2 mm holes at the top-left (H1) and bottom-right (H2).
- Pushbutton: 6 x 6 x 5 mm body, two 6 mm leads on 5.08 mm centres drawn on the centre line (the body may sit offset
  on the real part); use the stock `Switch:SW_Push` symbol.
- The 8 MB PSRAM for the Teensy 4.1 (APS6404L-3SQR-SN / ESP-PSRAM64H) needs no library part: KiCad ships the
  `Memory_RAM:APS6404L-SQRx-SN` symbol and the SOP-8 150 mil footprint; the datasheet is in the private repo.

## Mouser order 282968441 (2026-11-13)

- `DIN-5_180deg_SameSky_SDS-50J`: the Same Sky (CUI Devices) SDS-50J, exact from the SDS-J datasheet: pins 1/3 at
  +/-7.5 mm with pin 2 at the origin, 4/5 at +/-5 mm 2.5 mm further from the face, two 2.4 mm mounting lugs 5 mm and two
  ground pins 10 mm toward the face (unnumbered pads), face 12.5 mm ahead of the pin row, housing 20 x 21.1 x 15.8 mm.
  The 3D model is the same converted CAD socket as the shield's, scaled to these dimensions
  (`tools/convert_din5_vrml.py`). It is not the socket on the K194725ASJH shield, whose lugs sit differently.
- `USB_A_CUI_UJ2-AH-4-TH_Horizontal`: pins 1 VBUS, 2 D-, 3 D+, 4 GND at 0 / 2.5 / 4.5 / 7.0 mm, shell pegs (pad 5)
  2.3 mm holes 2.67 mm ahead on a 10 mm pitch, shell 13 x 15.3 mm opening toward -Y; the pattern comes from the
  vendor's PCB data, the 6.4 mm shell height is nominal.
- `FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm`: the Fair-Rite 2743001112 bead (3.5 x 4.45 mm on 22 AWG wire) laid
  axially on 7.62 mm; use `Device:FerriteBead`.
- Everything else on the order is covered by KiCad's own libraries (see the README table): SN74AHCT125N, H11L1M,
  TLP2962 (this library's symbol), R-78E5.0-0.5, SJ1-3523N, the TE DIP sockets, Lite-On 3 mm LEDs, MFR-25 resistors,
  the Vishay K-series 0.1 uF, Würth 2.54 mm headers and the Samtec SSW-122 socket strip. Datasheets, the order
  spreadsheet and the vendor library downloads (SamacSys terms: usable in designs, not redistributable) are in the
  private repo.

## TBD100x100t Eurorack test-bench power distribution board (2020 DipTrace design)

- The board (github tbdtechpro/TBD100x100t-Eurorack-Test-Bench-Power-Distribution) places its banana jacks and tip
  jacks as loose pads, so those footprints are new here; its BOM maps as follows.
- `Banana_CalTest_CT3151V1_Vertical`: Cal Test drawing CT3151 rev K sheet 3, four 1.6 mm pins on a diamond 2.38 mm
  from the centre (the board's pattern matches), 11.5 mm body, 13.4 mm flange, 19 mm tall. All four pads are pin 1.
- `TipJack_Johnson_105-075x_Horizontal_P10.16mm`: Cinch publishes the 105-075x PCB drawing only on request; the
  2020 board used two 1.5 mm holes 10.16 mm apart per jack and the listings give a 10.46 x 3.96 x 5.16 mm body, so the
  footprint follows those. The 105-1050 press-in drawing is in the private repo for reference. Verify before use.
- `Fuse_Bourns_MF-R110`: MF-R datasheet style 1, 8.9 x 14 mm disc 3 mm thick, 0.51 mm leads on 5.1 mm.
- `FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm`: Delevan 4211R-29, 3.51 x 13.84 mm from the distributor listing; the
  board used a 27.84 mm lead spacing.
- `TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm`: TB001-500 datasheet, 1.3 mm holes on 5.0 mm, 20 x 9 x 12.5 mm
  body with the pins 5 mm from the back. The -04BE (blue) is still listed as active at Mouser and Digi-Key.
- Rev 0.2 of that board (2026-11) adds a Bourns RLB0914-100KL filter inductor: `L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914`
  (8.7 mm dia, 12 mm tall, 0.65 mm leads on 5.0 mm; 10 uH, Q 50, SRF 20 MHz, 48 mOhm max, 2.7 A). Its other new parts are
  covered by stock KiCad: Panasonic EEU-FR1E102 (10 x 20 mm, 5.0 mm) on `CP_Radial_D10.0mm_P5.00mm`, EEU-FR1H470 (6.3 x 11.2,
  2.5 mm) on `CP_Radial_D6.3mm_P2.50mm`, TDK FG26X7R1E106KRT06 (5.5 x 6.0 x 3.5 mm, 5.0 mm) on `C_Disc_D6.0mm_W4.4mm_P5.00mm`,
  TDK FG28X7R1H104KNT06 (4.0 x 5.5 x 2.5 mm, 5.0 mm) on `C_Disc_D5.0mm_W2.5mm_P5.00mm`, 1N5822 on `D_DO-201AD_P12.70mm_Horizontal`,
  Keystone 5010/5011 on `TestPoint_Keystone_5010-5014_Multipurpose` (no stock 3D model), 3M N2516-6002RB on
  `IDC-Header_2x08_P2.54mm_Vertical` (3M drawing TS-0770: 27.64 mm shroud, centre polarizing slot on the odd-pin wall).
- Stock KiCad covers the 3M N2516-6002RB 2x8 box header and the Panasonic FC electrolytics (the board drew both
  capacitors on a 5.08 mm generic pattern; the actual parts are 8 x 11.5 mm on 3.5 mm and 5 x 11 mm on 2 mm).

## Bench board parts checked against maker drawings (2026-11-29)

Five parts from the th-sp21 audio bench board, each checked against the maker's own drawing and given a tbd footprint
and model. In every case the stock KiCad footprint the board already uses turned out to match the drawing, so the tbd
versions are drop-ins with the same pad numbers, origin and orientation; the drawings are in the private repo under
`reference/docs/datasheets/`.

- **Adafruit PAM8302 (2130)**: `Adafruit_PAM8302_Mono_Amplifier` is built from the Adafruit EagleCAD board itself (see
  its own section above), so the header order (GND VIN SD A- A+ from the bottom), the 3.5 mm terminal position and the
  2.2 mm holes are exact. The SD pull-up is R3, 10 k from SD to VIN on the board, so SD floats high and the pin only
  needs driving to shut the amplifier down.
- **Adam Tech BHR-12-VUA / BHR-20-VUA**: drawing BHR-XX-VUA gives shroud length A = 2.54 x N/2 + 7.60 mm (22.84 for
  2x06, 33.02 for 2x10), 8.80 mm wide, 9.10 mm tall, 4.50 mm key notch centred on the odd-pin wall, 0.64 mm square pins
  3.30 mm below the board, Ø1.02 holes. KiCad's `Connector_IDC:IDC-Header_2xNN_P2.54mm_Vertical` (drawn to 3M) is
  33.06 x 8.90 for 2x10 with its notch on the same wall, so it fits the Adam Tech part. The Adam Tech STEP (BHR-24-VUA)
  is in the private repo; the tbd models are generated.
- **Neutrik NMJ6HCD2**: drawing ST-NMJ6HCD2: T, R, S on 6.35 mm with S 4.0 mm from the flange face (R 10.35, T 16.7),
  TN RN SN 16.23 mm across, Ø1.4 holes, body 20.61 x 18.2 x 15.67 mm, axis 9.1 mm up, Ø11.4 panel hole. KiCad's
  `Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal` has exactly these pads and outline (T at the origin, bushing toward +x), so
  its T/R/S lettering is confirmed; the N pads are the normally-closed switch contacts and can stay open with the plain
  `AudioJack3` symbol.
- **Same Sky PJ-102AH**: the Same Sky drawing (rev 1.05) puts terminal 1, the centre pin, 0.7 mm from the rear face,
  terminal 2 (sleeve) 6.0 mm in front of it on the axis and terminal 3 (switch, closed to the sleeve with no plug)
  4.7 mm beside their midpoint; 1.6 mm holes, body 9.0 x 14.4 x 11.0 mm with the Ø6.5 opening 6.5 mm up. KiCad's
  `BarrelJack_CUI_PJ-102AH_Horizontal` (which cites an Adafruit sheet) has pad 1 at the origin 0.7 mm from the rear
  edge, pad 2 at +6.0 and pad 3 at (4.7, 3.0): the same part, so **pad 1 is the centre pin** and the plug enters from
  +y. Stock `Connector:Barrel_Jack` numbers 1 = centre, 2 = sleeve as well.
- **WIMA MKS2 1.0 µF 63 V (MKS2C041001F00KO)**: WIMA MKS 2 datasheet table, 63 VDC column: 1.0 µF is W 5.0 x H 10.0 x
  L 7.2 mm on PCM 5, Ø0.5 pins. KiCad's `Capacitor_THT:C_Rect_L7.2mm_W5.0mm_P5.00mm` is the right footprint (its
  model is a generic height); the tbd footprint adds the 10 mm body in the model and 0.8 mm drills.

## Same Sky CMS-160925-078S-67 micro speaker

- 16 x 9 x 2.5 mm rectangular micro speaker, 8 ohm, 0.7 W, IPX7 face, PEEK cone, spring-contact termination (the
  -078S variant; T = solder pads, L100/L100A/L100B = wire leads). Footprint `Speaker_SameSky_CMS-160925-078S`: long
  axis along X, the two recommended pads (2.4 x 0.9 mm, 3.1 mm apart, 7.45 mm from the centre) at the +X end, pad 1
  = (-), pad 2 = (+) as drawn in the datasheet's back view. The contacts are 1.2 x 0.8 mm, 3.8 mm free and 2.5 mm
  working height, so the speaker is held against the pads by its housing, not soldered.
- The 3D model is Same Sky's own STEP from their product page, kept in `lib/vendor/sameSky/` and re-exported upright by
  `tools/build_models.py` because KiCad's STEP reader does not load the file as delivered; the datasheet and the downloaded
  model packages are in the private repo.

## Vicharak Shrike-lite v1 r0.5 (RP2040 + Renesas ForgeFPGA SLG47910)

- Everything comes from the vendor's own KiCad design in github.com/vicharak-in/shrike (CERN OHL v1.2): 25.4 x 58.5 mm
  board with 2 mm corners, two 1x19 header rows 22.86 mm apart (breadboard friendly, fitted on the back), pin 1 (5V)
  11.11 mm below the USB-C end, a 2x6 PMOD site 1.69 / 4.23 mm above the far end that is not fitted, USB-C 0.9 mm proud
  of the top edge. The vendor board STEP is kept unmodified in `lib/vendor/vicharak/` with the licence and re-exported
  with the header rows added and the PMOD connector removed; the board STEP is 1.5 mm thick.
- Pin numbering: 1-19 left row (J2) and 20-38 right row (J4), both counted from the USB end, since the silkscreen
  carries names rather than numbers; P1-P12 are the PMOD pads in the vendor's pad order (columns from the J2 side,
  pad 1 nearest the board end). IOn = RP2040 GPIO, Fn = FPGA GPIO. IO14/IO15 are tied to F17/F18 through 0 ohm links
  and the vendor advises using only one side of each pair. LEDs: RP2040 GPIO4, FPGA GPIO16; 4 MB W25Q32JV flash.
- The repo's photos show r0.3/r0.4 boards with SWD pins where r0.5 has F0-F7; the library follows r0.5, the current
  design. Schematic PDF, pinout page and hardware overview are in the private repo.

## 2.42" SSD1309 128x64 OLED, I2C (lcdwiki / QDtech MC242GX V1.0)

- 72 x 43 mm PCB with 2.5 mm corners and four 3 mm holes on 68 x 39 mm; 5-pin header on the left edge 2.5 mm in,
  pins 15.15 mm (RES, top) to 25.31 mm (GND, bottom) below the top edge; iron frame 62.1 x 38.8 and panel 60.5 x 37
  centred, active area 55.01 x 27.49 mm starting 5.07 mm below the top edge; 12.39 mm total depth with the header,
  which sits on the back with its pins pointing away from the display. Everything from the lcdwiki size drawing
  (2023-08-11), so the footprint is exact; the model's back-side parts are placeholders.
- Pins: 1 GND, 2 VCC (3.3-5 V), 3 SCL, 4 SDA, 5 RES (header pin not fitted by default). I2C address 0x78 or 0x7A by
  the resistor on the back. Size drawing, schematic, user manual, module and panel specifications and the SSD1309
  datasheet are in the private repo; the 87 MB demo bundle was left in Downloads.

## ElectroCookie full-size breadboard PCB

- 172.7 x 52.1 mm. Row strips A-E and F-J, columns 1-63, 2.54 mm pitch, 7.62 mm across the centre gap. Two
  power rails per side. M3 centre holes at the column-1, column-32 and column-63 positions on the centre line;
  M2 corner holes 162.6 x 35.6 mm apart.
- Footprint pads: `L<n>` = holes A-E of row n (one net), `R<n>` = holes F-J, rails `T+`/`T-`/`B+`/`B-`
  (columns 0-64). Back-side copper reproduces the strip traces and the rail traces.
- Rail jumpers: two pads at each end on the centre line. The left end's pair is wired to the two outer (-) rails,
  the right end's pair to the two inner (+) rails; bridge a pair with solder to join left and right rails.
  Positions are read from photos (about 2.5 mm inside the M3 hole, 2.54 mm apart).
- Drawn horizontally (row 1 left, A at the bottom); rotate 270 in pcbnew for the vertical, row-1-up view.

## Adafruit PCM5102 / PCM5100 I2S DAC breakout (6250 / 6251)

- TI PCM5102A (112 dB) or PCM5100A (100 dB), pin-compatible boards. VIN 3.3-5 V through an AP2127 3.3 V LDO whose
  output is on the 3V pin; logic is 3.3 V only. I2S in on BCK/WSEL/DIN, MCK optional (PLL from BCK). Line-level
  Lout/Rout plus a PJ-332A 3.5 mm jack: not AC-coupled, 1 k load minimum, not for headphones. DE (de-emphasis),
  FIL (filter), MU (mute, pull low), FM (format, high = left-justified) have onboard 10 k pulls.
- Geometry from the Adafruit EagleCAD board (`lib/vendor/adafruit/PCM510x-I2S-DAC/`, CC-BY-SA): 30.48 x 20.32 mm,
  R2.54 corners, plated 2.5 mm holes at (+/-12.7, +/-7.62). 8-pin header VIN GND WSEL DIN BCK Lout G Rout at
  y = +7.62 (x = -8.89 ... +8.89), 6-pin header DE FIL MCK MU FM 3V at y = -7.62 (x = -6.35 ... +6.35), 1.0 mm drills.
  Jack body on the right edge, barrel 1.6 mm proud. Symbol pins are numbered 1-8 and 9-14 in that silkscreen order.
- 3D model built by `tools/build_models.py` (black PCB on headers, jack, chip, regulator).

## Adafruit TXB0104 bi-directional level shifter breakout (1875)

- TI TXB0104, auto direction sensing, LV 1.2-3.6 V, HV 1.7-5.5 V, OE pulled up on board. Not for I2C or any bus with
  pull-ups under 50 k.
- From the Adafruit EagleCAD board (`lib/vendor/adafruit/TXB0104-Breakout/`): 12.7 x 17.78 mm, R2.54 corners, two 1x6
  headers at x = +/-5.08, pins at y = -6.35 ... +6.35, 1.0 mm drills, no mounting hole. Left top to bottom LV A1 A2 A3
  A4 OE (pins 1-6), right HV B1 B2 B3 B4 GND (pins 7-12).

## Adafruit 4-channel BSS138 level shifter (757)

- Four BSS138 FETs with 10 k pull-ups to LV and HV (NXP AN10441 scheme): I2C-safe, LV down to 1.8 V, HV to 10 V,
  slow (SPI under about 2 MHz). The two GND pins are joined on the board.
- From the Adafruit EagleCAD board (`lib/vendor/adafruit/BSS138-4ch-Level-Shifter/`): 15.24 x 20.45 mm, headers at
  x = +/-5.08 with pins at y = -6.35 ... +6.35 (the header row centre is 10.16 mm above the bottom edge, 10.29 below
  the top). Left LV A1 A2 A3 A4 GND (1-6), right HV B1 B2 B3 B4 GND (7-12).

## Adafruit PAM8302 2.5 W class-D mono amplifier breakout (2130)

- Diodes PAM8302A filterless class-D mono amplifier, 2.0-5.5 V supply, 2.5 W into 4 ohm at 5 V (10 % THD), gain
  fixed at 24 dB in the chip with a 10 k volume trimmer ahead of it on the board. A+/A- go in through 1 uF so the input
  is fully differential; tie A- to GND for a single-ended source. SD is the shutdown input with a 10 k pull-up to VIN
  (pull low to shut down). The output is bridge-tied 250 kHz PWM straight to the speaker terminals: 4-8 ohm speaker
  only, never ground either output and never feed it to another amplifier or line input.
- From the Adafruit EagleCAD board (`lib/vendor/adafruit/PAM8302-Mono-Amplifier/`, CC-BY-SA 3.0): 24.13 x 15.24 mm,
  R2.54 corners. 1x5 header at x = -9.017 with pins at y = +5.08 ... -5.08, 1.0 mm drills: GND (pin 1, square,
  bottom), VIN, SD, A-, A+ (pin 5, top). 3.5 mm 2-pole screw terminal flush with the right edge, body 7.0 x 7.0 mm,
  pads 6 = "+" at (8.382, -1.673) and 7 = "-" at (8.382, +1.827), wires entering from the board edge. Plated 2.2 mm
  mounting holes at (9.525, +/-5.334). Trimmer top-left, PAM8302A MSOP-8 just below centre.
- 3D model built by `tools/build_models.py` (blue board on a 1x5 header, blue terminal block, trimmer, MSOP-8,
  passives) and checked against Adafruit's product photo. The PAM8302A datasheet and the Eagle schematic are in the
  private repo under `reference/docs/`.

## Kycon STX-3120-3B 3.5 mm stereo jack (Adafruit 1699)

- All-plastic right-angle jack, spring contacts, no switch pins (the 5B variant adds pins 3 and 4). Adafruit sells it
  as the "breadboard-friendly" jack: the 5.0 mm pin spacing fits 0.1" holes.
- From the Kycon drawing (STX3120.pdf, private overlay `reference/docs/`): body 12.0 wide, 10.0 tall, 14.1 deep of
  which 3.5 is the 6.8 mm bezel; plug hole 3.6 mm at 6.5 mm above the PCB. Pin 1 (sleeve) centred 3.0 mm behind the
  bezel; pins 2 (tip, left looking into the jack) and 5 (ring) 5.0 mm further back at +/-5.0 mm; pins 1.0 x 0.5 mm
  (1.1 mm drills). Footprint origin at pin 1, opening toward -Y; place it so the bezel clears the board edge.

## ProtoSupplies PSB-1 MCU proto board with DC input

- 102 x 102 mm FR-4, 1.6 mm, ENIG, 1.5 mm corner radius, four 3.5 mm holes on a 91.44 mm square (vendor dimension
  drawing). The 2.54 mm grid is 38 x 38 positions centred on the board; the holes sit half a pitch outside the outer
  rows/columns (checked on the vendor CAD renders and the board). 1.02 mm plated holes, 1.78 mm pads.
- Layout, from the CAD renders and photos of the board (private overlay `reference/photos/psb-1/`), column C / row R
  from 0 at the top-left, all in `tools/psb1_geometry.py`: 2x20 header at rows 0-1, columns 3-22 (pin 1 bottom-left,
  odd pins in row 1) with breakout pads in rows 2-3 (row 2 joins the odd pins straight down on the back, row 3 the
  even pins by a front-side trace swinging between the columns); staggered 2x10 header at columns 25-34 (even pins and
  their breakouts 1.27 mm to the right) with breakout rows 2-3; ground band (back-side trace) at row 4 and V band
  segments (front-side) at row 5, feed pad pairs at columns 3 8 15 22 29 34; V/G column pairs at C0/1, 5/6, 10/11,
  18/19, 26/27, 31/32, 36/37; 3-hole strips at C2-4, C7-9 (rows 6-24), C28-30, C33-35 (rows 6-33); 6-hole strips at
  C12-17 and C20-25 (rows 6-37); 2x2 VIN/V jumper at C9-10 rows 26-27 (top row = V of column 10, two shunts bridge
  VIN to it); VIN column at C10 rows 28-37.
- DC input section, bottom-left: P1 barrel jack on the GCT DCJ200-10-A pattern (centre pin 6.3 mm from the sleeve pin,
  switch pin 4.8 mm to the side; the stock KiCad footprint matches the slots on the board), J1 JST XH 2-pin (+ at the
  bottom), C1 100 uF at 2 mm pitch (+ at the bottom), C2 100 nF, R1 1 k at 10.16 mm, 3 mm LED. Nets from the vendor
  schematic. The LED anode is the upper pad: the back-side trace from R1 ends there, although the "+" silk sits by the
  lower pad. Positions +/-0.15 mm from the render.
- Library pieces: `ProtoSupplies_PSB-1` (full carrier, pads named by net, no 3D), `ProtoSupplies_PSB-1_DCKit` (same
  pads plus the stock 3D models of the kit parts in place), `ProtoSupplies_PSB-1_Grid` (grid only, no copper graphics,
  for the layout), `PSB-1_Header_2x20_Breakout` and `PSB-1_Header_2x10_Staggered_Breakout` (pin 1 at the origin).
  Pad names: `H1-H40`, `K1-K20`, `G`, `V1-V7` (left to right, the jumper feeds V3), `VIN`, `LED`, `a<row>`..`f<row>`
  (rows 1-38). Copper lines in the carrier footprints only illustrate the buses.
- `projects/psb-1` is the board redrawn: schematic (kit parts and headers, buses as labels), `psb-1.kicad_pcb` with the
  kit fitted and `psb-1-bare.kicad_pcb` with the kit parts DNP. All bus, strip, breakout and input traces are tracks;
  ERC is clean and DRC is clean apart from the jack and LED courtyards touching, as on the real board.
  `lib/3d/ProtoSupplies_PSB-1.step` (bare) and `ProtoSupplies_PSB-1_DCKit.step` are exported from the two boards.
- **Still unverified:** whether the seven V band segments are joined (drawn separate; `V_COMMON`), and whether the
  two pads of a feed pair sit on one copper strip (drawn separate; `FEED_PAIRS_JOINED` is reserved, not yet wired in).

## Sharp PC900V (PC900V0NSZXF) OPIC photocoupler

- IRED coupled to an OPIC detector with a built-in regulator and amplifier: digital open-collector output, "normal
  OFF" (output high with no LED current, low above the threshold IFHL of about 1.1 mA typ., 2 mA max), TTL/LSTTL
  compatible, VCC 3-15 V, IOL up to 16 mA at 0.4 V, tPHL/tPLH 2-6 us. 5 kVrms isolation. Sharp recommends 10 nF or
  more between VCC and GND close to the device and warns against taking any pin below GND.
- 6-pin DIP: body 7.12 x 6.5 mm, 7.62 mm row spacing, 2.54 mm pitch, 0.5 x 0.6 mm leads 2.9 mm long; pins 1 anode,
  2 cathode, 3 NC, 4 VO, 5 GND, 6 VCC (Sharp sheet D2-A05302EN, outline 1). Stock `Package_DIP:DIP-6_W7.62mm`
  matches; the SMT gull-wing variants (PC900V0NIPXF) use `Package_DIP:SMDIP-6_W9.53mm` instead.
- The symbol draws the LED, the isolation barrier and the inverting output; the NC pin sits on the bottom edge as
  type no-connect.

## Toshiba TLP2962 photocoupler

- IRED coupled to a high-speed photo-IC: inverting open-collector output (LED on = output low), 15 MBd typ., input
  threshold 5 mA max, VCC 2.7-5.5 V, 4 mA supply, internal Faraday shield (20 kV/us common-mode immunity), 5 kVrms
  isolation, -40 to 125 C. Toshiba asks for a 0.1 uF ceramic between pins 8 and 5 within 1 cm of the pins.
- 8-pin DIP 11-10C4S: body 9.66 x 6.4 mm, 7.62 mm row, 2.54 mm pitch, 0.5 x 0.25 mm leads; pins 2 anode, 3 cathode,
  5 GND, 6 VO, 8 VCC, 1/4/7 NC (Toshiba sheet rev 4.0, 2016-12-14). Stock `Package_DIP:DIP-8_W7.62mm` matches.

## Sega Super Prologue 21 harmony board (Roland 01-HR-SE), 2026-12-03

The harmony board is the Roland-made vocal-harmony card inside the Sega Super Prologue 21 karaoke machine. Its
143-row component list (`HarmonyBoard_components.csv` in the TechDocs harmony-board research folder) was gone
through part by part; this section records what the library gained from it, what stock KiCad already covered, and
what could not be added. Two editions of a best-effort datasheet exist for each Roland chip: the public one is in
`docs/datasheets/` here and is what the symbols link to; the private one (TechDocs paths, photo crops) stays in
TechDocs and is linked from tbd-kicad-private. The packs' `Photos/` folders (crops of third-party photos) are not
in either repository.

### Roland custom chips (own best-effort packs, `lib/best-effort/`)

No maker datasheet exists for either chip. The symbol, footprint, pinout CSV and PDF in `lib/best-effort/<chip>/`
and `docs/datasheets/` are our own compilations, written by `make_custom_ds.py` in the TechDocs harmony-board tools
from the Roland VS-880EX service notes; regenerate them there rather than editing the copies here. `gen_lib.py`
reads them unchanged, only re-pointing the footprint and datasheet fields.

- **RF5C332, Roland RSP2 (R00785101), Ricoh; IC12.** 100-pin QFP, 30/20/30/20 leads. Pin numbers and names KNOWN
  from the VS-880EX IC26 symbol (one drawing, so no cross-check). Audio I/O and processing hub: serial audio in
  (AIN*), out (DAD*), its own 16-bit memory bus (YD*/YA*/RAS*), a 16-bit host register port (MD*/MA*), the C-port
  link to the ESP2, clocks (YCK from a 50 MHz oscillator in the VS-880). VDD 27/45/66/95, GND 14/39/57/90/99. Body
  14 x 20 mm and 0.65 mm pitch INFERRED from photos against the 1.27 mm pitch of IC23; lead length and outline never
  measured, so the footprint is KiCad's `PQFP-100_14x20mm_P0.65mm` pads renamed and the 3D body is KiCad's generic
  PQFP STEP (`${KICAD9_3DMODEL_DIR}`), not a model of the real part. Pin electrical types INFERRED from names; supply
  probably 5 V (INFERRED).
- **TC170C140AF-003, Roland ESP2 (R00892556), Toshiba gate array; IC4.** 144-pin QFP. All 144 pin names KNOWN and
  identical in two independent VS-880EX drawings (IC28, IC703). Effects / pitch-shift DSP: 24-bit memory bus
  (ED0-23, EA0-9, RAS/CAS/WE), 8-bit host port (CD0-7, CA0-13, CS/RD/WR, INT0/1, RST1/2), serial audio in/out, TRS/TRR
  transfer ports to the RSP2, OSC in (67.7376 MHz on the harmony board). 33 power pins. Body 28 x 28 mm, 0.65 mm
  pitch INFERRED from photos; footprint = stock `PQFP-144_28x28mm_P0.65mm` pads renamed, generic PQFP 3D body.
- Both symbols have unit A (signals grouped by function) and unit B (power). Treat ERC results on them with care.

### Other ICs (maker datasheets in TechDocs unless noted)

- **IC1 Hitachi HD6433040F16, H8/3040** (64 KB mask ROM, 16 MHz): symbol `HD6433040F` from the H8/3040 Series
  Hardware Manual, Figure 1-2 and Table 1-2. Pin 1 top-left, counter-clockwise, as KiCad's QFP footprints. Names
  give the port and its alternate (`P10/A0`, `P63/~{AS}`...); which alternate is live depends on the mode pins
  MD2-0, set on the harmony board by the straps R100-R103/R114 (mapping unresolved). FP-100B: 14 x 14 mm body,
  0.5 mm pitch, 16.0 mm lead span (manual Fig. F-1), so stock `Package_QFP:LQFP-100_14x14mm_P0.5mm` is the land
  pattern; the real body is 2.7 mm thick, not the LQFP's 1.4 mm.
- **IC3 ST M27C512-10F1** 64K x 8 UV EPROM in FDIP28W (600 mil windowed ceramic), socketed: stock
  `Memory_EPROM:27C512` + `Package_DIP:DIP-28_W15.24mm` (`_Socket` for the socket). 3D body
  `lib/3d/CERDIP-28_W15.24mm_Window_M27C512` (datasheet Table 14 mid values: 36.9 x 13.2 mm, 0.9 mm above the
  seating plane, 4.25 mm thick, 7.11 mm window) in the stock `DIP-28_W15.24mm` model's frame (pin 1 at the origin,
  seating plane at z = 0), so it replaces that model at the same offset on the socket (z = 4.0 mm). On the board the
  window carries a paper label: see 'Labelled and marked ROM bodies' below.
- **IC7 Mitsubishi M51953AFP** reset IC: symbol `M51953AFP` from the Renesas M51953A/B datasheet (4 GND, 5 Cd,
  6 output, 7 VCC, 1/2/3/8 NC; 4.2 V typ. threshold, delay 0.34 us per pF on Cd). Package 8P2S-A (P-SOP8-4.4x5-1.27):
  body 5.0 x 4.4 mm, lead span HE 5.9-6.5 mm, pitch 1.27, lead 0.35-0.5, foot 0.2-0.6 mm, 1.9 mm max tall: footprint
  `SOP-8_4.4x5.0mm_P1.27mm` (pads +/-2.95, 1.7 x 0.6). Not a stock size (stock SOIC-8 is 3.9 mm, SOIC-8 5.3 x 5.3 the
  EIAJ 5.3 mm).
- **IC9 Panasonic MN41C4256ASJ-07** 256K x 4 DRAM, 70 ns: symbol `MN41C4256ASJ` from the Panasonic datasheet page 1
  (SOJ top view). Package SOJ026-P-0300A: 20 J-leads in 26 positions (5, gap of 4, 5 per side: 1.27 x 4, 5.08,
  1.27 x 4), body 17.15 x 7.62 mm, 8.4 mm over the leads, 3.5 mm tall, lead 0.45 wide, 6.8 mm between the J-bends
  (page 22): footprint `SOJ-20-26_7.62x17.15mm_P1.27mm` with the pad geometry of stock `SOJ-24_7.62x15.875mm`.
- **IC11 Toshiba TC7WU04F** triple unbuffered inverter (crystal oscillator for X6 22.5792 MHz with R11 1 M and
  C16/C17): symbol `TC7WU04F` from the Toshiba TC7WU04F/FU/FK datasheet (fetched 2026-12-03, kept in
  tbd-kicad-private): 1 1A, 2 3Y, 3 2A, 4 GND, 5 2Y, 6 3A, 7 1Y, 8 VCC. Package SOP8-P-1.27: body 5.0 x 3.1 mm,
  lead span 4.5 +0.3/-0.2, pitch 1.27, lead 0.35, 1.5 mm tall: footprint `SOP-8_3.1x5.0mm_P1.27mm`. The part was
  identified from its marking only (INFERRED in the component list).
- **IC13 AKM AK5345-VS** 16-bit 2-ch ADC: symbol `AK5345-VS`, BEST-EFFORT. No AK5345 datasheet exists anywhere
  reachable (AKM, alldatasheet, datasheetarchive, digchip, the ALSA and Arrow AKM archives; the Internet Archive was
  offline on 2026-12-03). The TechDocs file is an AKM catalogue page that names the AK5343 and AK5344 as compatible
  parts and the AKD5350 evaluation board: the AK5343/AK5344 have no datasheet online either, and the AKD5350 belongs
  to the AK5350, a 20-bit part in a 28-pin VSOP whose block diagram on that page gives a different pin order
  (AINR+/- 3/4, VREF 5, VA 6, AGND 7, AINL+/- 8/9, TST1-5 10-13/16-17, VD 14, DGND 15, PD 18, MCLK 19, SCLK 20, L/R 21,
  FSYNC 22, SDATA 23, CMODE 24, SMODE 25, VB 26). What alldatasheet does hold is a pin-reference page for the
  **AK5340-VS**, the 18-bit member of the same 28-pin SOP family (document 128449, "C-MOS 18-BIT 2 CHANNEL A/D
  CONVERTER"): 1 AINL+, 2 AINL-, 3 VREF in, 4 AVDD, 5 AGND, 6/7 NC, 8 TST1, 9 SEL18, 10 PD, 11 TST2, 12 CMODE,
  13 SMODE, 14 L/R, 15 SCLK, 16 SDATA, 17 FSYNC, 18 DVDD, 19 DGND, 20 CLK, 21 TST3, 22 TST4, 23 NC, 24 DVDD, 25 NC,
  26 VREF out, 27 AINR-, 28 AINR+. The symbol uses that map, INFERRED for the AK5345 (a 16-bit part looks like the
  AK5340 with SEL18 low); the pin-1 end and the power pins can be checked against the board photo once a sharper one
  exists. Package per the catalogue 28-pin SOP 7.5 x 18.7 x 2.2 mm: stock `Package_SO:SOIC-28W_7.5x18.7mm_P1.27mm`.
  The AK5340-VS page image is kept in tbd-kicad-private.
- **IC14 NEC uPD63200GS** 18-bit 2-ch audio DAC: symbol `uPD63200GS` from the Japanese datasheet S10300JJ2V0DS00
  page 2 (1 4/8fs SEL, 2 DGND, 3 16/18bit SEL, 4 DVDD, 5 AGND, 6 R.OUT, 7/8 AVDD, 9 R.REF, 10 L.REF, 11 L.OUT,
  12 AGND, 13 LRCK/WDCK, 14 LRSEL/RSI, 15 SI/LSI, 16 CLK). Package P16GM-50-300B-1 (page 17): 10.46 max x 5.6 mm
  body, lead span 7.7 +/-0.3, pitch 1.27, lead 0.40, foot 0.6, 1.8 mm tall. Stock `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm`
  has the same span and pitch with a 0.3 mm narrower body outline, so it is used instead of a new footprint.
- **IC15** unmarked SOT-89 (probably a small regulator): stock `Package_TO_SOT_SMD:SOT-89-3`, no symbol possible.
- **IC16, 17, 18, 21, 24 NEC uPC4570G2** and **IC20, 22 Mitsubishi M5218AFP** dual op-amps: standard 8-pin dual
  op-amp pinout (1 OUT1, 2 -IN1, 3 +IN1, 4 V-, 5 +IN2, 6 -IN2, 7 OUT2, 8 V+), so any stock dual op-amp symbol
  (`Amplifier_Operational:NJM4580`, `NE5532`...) serves. Packages: NEC G2 = P-LSOP8-4.4x5.2-1.27 "225 mil"
  (4.4 mm body, 5.72 mm nominal span) and Mitsubishi 8P2S-A: both fit `SOP-8_4.4x5.0mm_P1.27mm`.
- **IC23 Toshiba TC74HC00AF** quad NAND in the EIAJ SOP14-P-300-1.27A: body 10.3 x 5.3 mm, lead span 7.8 +/-0.3,
  pitch 1.27, lead 0.43, foot 0.8 +/-0.2, 1.9 mm max tall (Toshiba datasheet 2026-04-21, outline page). No stock
  footprint has this body (SOIC-14 is 3.9 mm, SOIC-14W 7.5 mm): footprint `SOP-14_5.3x10.3mm_P1.27mm` (pads
  +/-3.5, 1.9 x 0.6). Symbol: stock `74xx:74HC00`.
- **IC2 Sharp LH52B256N-70** SRAM: not fitted on the units examined (unit C only); its SOP-28 land pattern was
  not measured, so nothing was added.

### Oscillators, crystals and the formed-lead SG-531

- **X2 Epson SG-531PH C 50.0000M and X4 SG-531PTN C 67.7376M.** The Epson SG-51/531 datasheet shows the SG-531
  series as a half-size DIP oscillator (13.7 max x 6.6 x 5.3 mm max, four 0.51 mm leads on a 7.62 x 7.62 mm
  square at the DIP-8 corner positions 1 OE, 4 GND, 5 OUT, 8 VDD; "PH" is the 26-66.7 MHz grade, not a package).
  On the harmony board the leads are bent outward at the body base and the part is surface-mounted (photo
  IMG_1397, silkscreen 8 and 5 beside the pads). Footprint `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads`: pads
  1.2 x 2.4 mm centred 4.6 mm from the axis on the 7.62 mm pitch, reaching from just outside the body to about
  5.8 mm; the reach is estimated from the photo (the body and pin positions are datasheet values). Use the stock
  `Oscillator:SG-531` symbol. For the unmodified DIP part use stock `Oscillator:Oscillator_SeikoEpson_SG-8002DC`.
- **X1 16.000 MHz and X6 22.5792 MHz** moulded 2-terminal SMD crystals: size not measured, so no footprint was
  chosen; stock `Device:Crystal` with a `Crystal:Crystal_SMD_*` footprint once measured.

### Transistors, diodes, passives, connectors

- **Q2, Q3, Q8, Q9** marking codes 14 / 24 read as Rohm DTA114E / DTC114E digital transistors (unverified): stock
  `Transistor_BJT:DTA114E` / `DTC114E` with `Package_TO_SOT_SMD:SOT-23` or `SC-59`. **Q4, Q5** S-Mini codes read
  as Toshiba 2SA1162 / 2SC2712: stock `Device:Q_PNP_BEC` / `Q_NPN_BEC` with `SC-59`. **Q6, Q7, DA1, DA2** unknown.
- **RA4** 10 k resistor network, terminal count unresolved; **L6-L8, L12** SMD chokes, size not measured; chip
  resistors, ceramic and SMD electrolytic capacitors: sizes not measured (the mode straps are noted as 0603), so
  stock passives footprints once measured. Nothing to add for the 12 PCB-marking rows.
- **CN7, CN8, CN12, CN15, CN16, CN17** single-row shrouded wire-to-board headers, pitch about 2.5 mm (JST XH class:
  stock `Connector_JST:JST_XH_BnB-XH-A_1xNN_P2.50mm_Vertical` candidates); **CN10, PH4P** about 2.0 mm (JST PH:
  `JST_PH_B3B/B4B-PH-K`); **CN13, CN14** pitch not measured. Pitches are photo estimates, not measurements.
  Coloured housings (as on the board) are in `lib/3d/` as `<stock name>_<Colour>.{wrl,step}`, the stock model with the
  housing recoloured by `tools/colour_stock_models.py`: XH B3B in red, orange, green, blue, black and yellow, B4B black and
  yellow, B6B and B7B red, PH B4B and B6B red, and PH B8B and B9B orange (CN391 and CN420 on the 01-SE sound board,
  2.0 mm pitch, series not confirmed), and a grey `IDC-Header_2x17_P2.54mm_Vertical_Grey` (02-SE CN4). Keep the stock
  footprint and point its 3D model at the coloured file.
- **26-pin header** (2 x 13, not fitted), **TEST** 2-pin header, **IC3 socket**: stock
  `Connector_PinHeader_2.54mm:PinHeader_2x13_P2.54mm_Vertical`, `PinHeader_1x02`, `Package_DIP:DIP-28_W15.24mm_Socket`.

### Reference files

Public best-effort datasheets: `docs/datasheets/RF5C332_best-effort-datasheet_public.pdf`,
`TC170C140AF-003_best-effort-datasheet_public.pdf` (10 pages each; cite Roland documents by title, no local paths,
third-party photos credited but not embedded). tbd-kicad-private lists the TechDocs locations of the private
editions, the photo crops and the maker datasheets, and keeps the Toshiba TC7WU04F and Epson SG-531 PDFs fetched
for this work.

## Sega Super Prologue 21 DSP board, 2026-12-04

The DSP board pairs with the harmony board in early Super Prologue 21 units (the later Roland 02-SE board carries the
same effects core). It holds two identical effects channels, each a BOSS LSP (MB87837) with one 256K x 4 DRAM, an
LC7886M A/D and a SOP-16 D/A, and one H8/336 controller. The parts came from the DSP-board research handoff of
2026-12-04 (TechDocs). As for the harmony board, the two BOSS chips have
our own best-effort packs (public editions in `lib/best-effort/` and `docs/datasheets/`, private editions and photo
crops in TechDocs only); the 3D bodies of both are ours, with the package markings read on a board photo.

- **MB87837, Roland/BOSS LSP (R15239206), Fujitsu MB87837PF-G-BND; IC4, IC12.** 80-pin QFP, 24 leads on each long
  side and 16 on each short side, counter-clockwise. Pin names KNOWN from the SC-8820 IC4 drawing, which agrees pin for
  pin with the SC-88Pro IC28 drawing; types INFERRED. VDD 7/33/47/73, VSS 2/12/17/23/29/39/42/52/63/69. Body 14 x 20 mm
  and 0.8 mm pitch measured on the rectified board photo (0.82 mm over pins 1-24); footprint = stock
  `PQFP-80_14x20mm_P0.8mm` pads renamed (written by `make_mb87837_ds.py`). 3D `QFP-80_14x20mm_MB87837`: 23.2 x 17.2 mm
  over the leads as those pads assume, 2.7 mm body on 0.1 mm (height not measured; EIAJ value), printed
  BOSS / R15239206 / MB87837 / 9447 K00 as on this board (the 02-SE parts read lot 9516 K03).
- **R00671467, BOSS mask-ROM H8/336 (Hitachi HD6433368L07F); IC18.** Silicon and pin-out are standard H8/336: names
  KNOWN from the H8/338 series manual (ADE-602-039B rev 3), Figure 1.4 and Table 1.2 (mode 3, single-chip). FP-80A
  (Figure E.3): 14 x 14 mm, 20 leads a side at 0.65 mm, 17.2 +/-0.3 mm span, leads 0.32 wide with a 0.8 mm foot,
  2.70 mm body on 0.10 mm, 3.05 mm max; KiCad's `PQFP-80_14x14mm_P0.65mm` pads (+/-8.125, 1.75 long) fit it, and that
  stock footprint has no 3D model, so `QFP-80_14x14mm_FP-80A_R00671467` is built here, printed BOSS / R00671467 /
  6433368L07F / 5A1 / JAPAN. Pack by `make_r00671467_ds.py`.
- **LC7886M, Sanyo; IC3, IC11.** 18/16-bit 2-channel A/D. Pins and functions from data sheet EN 3510A pages 3-4. The
  MFP-24 drawing (3155M24VL, page 1) gives a 15.8 x 8.4 mm body, 12.0 mm over the lead tips with 0.9 mm feet (the
  10.2 mm figure is between the heels, not the span), 1.27 mm pitch, 0.4 mm leads, 2.2 mm body on 0.1 mm, 2.5 mm max.
  New footprint `SOP-24_8.4x15.8mm_P1.27mm`: pads 1.9 x 0.6 centred 5.55 mm from the axis (4.6-6.5 mm, the foot at
  5.1-6.0 mm). No stock footprint has this 8.4 mm body.
- **uPD6376GS, NEC; IC6, IC14 (INFERRED: markings unread; the 02-SE's IC37/IC44 read D6376).** 16-bit 2-channel D/A.
  Pins from data sheet S12799EJ6V0DS00 pages 3-4: pin 3 NC; pin 1 selects time-division (low/open, 100k pull-down) or
  separate L/R serial inputs (high). Package P16GM-50-300B-6 (page 15) is the uPD63200GS body, so stock
  `SOIC-16W_5.3x10.2mm_P1.27mm` again.
- **LH64256BK-70, Sharp; IC5, IC13.** Same part as the MN41C4256ASJ (256K x 4, 70 ns, 512 cycles / 8 ms) in the same
  SOJ026-P-0300 body. Sharp's data sheet numbers the 26 positions (1-5, 9-18, 22-26) where Panasonic numbers the 20
  leads; the functions sit on the same leads, so `LH64256BK-70` is a derived symbol of `MN41C4256ASJ` on the 20-numbered
  `SOJ-20-26` footprint, with the number mapping in its description.
- **XT1, SG-531 class 33.8688 MHz (768 x 44.1 kHz); marking not visible on this board, the 02-SE's X1 reads Epson
  SG-531PH C 33.8688 M with formed leads.** Same footprint as the harmony board's oscillators; the 3D variant
  `Oscillator_SG-531P_SMD_33.8688MHz` differs from the 50 MHz model only in its marking. Set it as the footprint's model.
- Others on the board already in the library or stock: M51953AFP (IC17), M5218AFP op-amps on `SOP-8_4.4x5.0mm`, the
  16.000 MHz HC-49/U crystal (stock), JST XH/PH headers (coloured housings above). IC19 (SOT-89 class), IC23 (SOP-14)
  and IC24 (SOP-8) are unread.

## Sega Super Prologue 21 sound module board (Roland 01-SE), 2026-12-04

The 01-SE is the SP21's tone generator: a Roland SC-88 Sound Canvas core (H8/510 host, the XP tone generator with four
wave ROMs and two effect DRAMs, a gate array for bus glue). Its two Roland custom chips have our own best-effort packs,
written by `make_01se_custom_ds.py` in the TechDocs 01-SE research tools from the Roland SC-88 service notes (public
editions in `lib/best-effort/` and `docs/datasheets/`; private editions and photo crops in TechDocs only). The 3D bodies
are ours, with the markings read on the ConsoleMods board photo. The board's other parts (H8/510 in FP-112, SOP-44 wave
ROMs, the ROM sockets, the SOP-20 D/A, connectors) are still being surveyed.

- **MBCS30109, Roland XP (15239239), Fujitsu MBCS30109B; IC3 (SC-88 IC15).** PCM tone generator with reverb, chorus,
  TVA and TVF in one chip. 160-pin QFP, 40 leads a side at 0.65 mm, counter-clockwise from pin 1 at the lower left with
  the marking upright. Pin names from the SC-88 circuit diagram (service notes p13); the wave-address pins 62-65 and
  82-86 and the CD1/CD7 pair (35/38), which the SC-88 scan could not settle, come from the clearer Roland G-800 service
  notes (Jul 1995, p15), so all 160 are KNOWN. The G-800 draws the XP as one symbol for MBCS30109B (R15239239) and
  MB87B105PF (R00677245). Body 28 x 28 mm INFERRED (about 26 mm on a perspective photo); footprint = stock
  `PQFP-160_28x28mm_P0.65mm` pads renamed. 3D `QFP-160_28x28mm_MBCS30109`: 31.2 mm over the leads as those pads assume,
  3.2 mm body on 0.25 mm (assumed, not measured), printed Roland / R15239239 / MBCS30109B / 9443 E50 with the three
  mould marks and the pin-1 dot where the photo shows them.
- **uPD65622GF-138, Roland gate array (00349690), NEC; IC9 (SC-88 IC27, SC-88Pro IC2).** Chip selects /CS0-7, interrupt
  merge, LCD/LED/switch scan (unused on the 01-SE, which has no panel). Pin names KNOWN from the SC-88 diagram; types
  INFERRED; the 01-SE part is identified from a faint marking (R00349690, D65622GF138), so INFERRED. Package NEC
  P80GF-80-3B9 (drawing in the NEC uPD75P308 user manual): 14 x 20 mm body, 23.6 +/-0.4 x 17.6 +/-0.4 mm over the leads,
  0.8 mm pitch, 0.35 mm leads with a 0.8 +/-0.2 mm foot, 2.7 mm body on 0.1 mm, 3.0 mm max. KiCad's
  `PQFP-80_14x20mm_P0.8mm` pads (+/-8.125 and +/-11.125, 1.75 long) cover those feet, so the footprint is those pads
  renamed. 3D `QFP-80_14x20mm_uPD65622GF-138` printed Roland / R00349690 / D65622GF138; the lot lines under the part
  number are unreadable and left off. Pin 1 assumed at the lower left with the marking upright, as on the other Roland
  chips (the photo does not show it).
- **IC15, Hitachi H8/510 (HD6415108F10), host CPU.** Pins from the H8/510 Hardware Manual (datasheetarchive copy, no
  document number on it), Figure 1-2 and Table 1-2; VCC 55/88/108 and VSS 3/20/37/46/64/81/97/100 agree with the SC-88
  service notes. Symbol `HD6415108F` names port first (`P10/D0`, `P20/A16`, `P30/~{WAIT}`) as for the H8/3040; pins 4-11
  and 38-45 change between port and bus by mode (MD2-0). The manual's Table 1-3 gives TMRI as pin 62; its figure and
  Table 1-2 put it on 58, which is used. FP-112 (Figure F-1): 20 x 20 mm, 23.2 +/-0.3 mm over the leads, 0.65 mm pitch,
  0.30 mm leads, 0.8 mm foot, 2.70 mm body on 0.1 mm, 3.05 mm max. KiCad's `PQFP-112_20x20mm_P0.65mm` pads end at 11.5 mm,
  short of the 11.6 mm lead tips, so `QFP-112_20x20mm_P0.65mm_Hitachi_FP-112` uses the EIAJ land of `PQFP-80_14x14mm`
  (FP-80A, same lead form) moved out for the 20 mm body: pads 1.75 x 0.4 at +/-11.125 mm, same numbering. 3D printed
  H8/510 / 4F3 R / HD6415108F10 / JAPAN after the board photo (pin 1 at the lower left with the text upright), the Hitachi
  emblem drawn as two plain rings.
- **IC4, IC6, IC7, IC8: NEC uPD23C16000 wave ROMs**, marked D23C16000JGX-2xx (IC8: Roland R00234434 D23C16000JGX-238;
  the SC-88's four are -235 to -238). Pin-out from the uPD23C16000W data sheet M10447EJ3V1DS00 (5 V, 120 ns) page 2,
  identical in the uPD23C16000L sheet M12525EJ3V0DS00; no sheet for the J version was found, so the same pin-out is
  assumed. Outputs are O0-O15; pin 31 is O15 or, in byte mode (WORD/~BYTE low), the address A-1; pin 14's polarity
  (~OE, OE or don't care) is a mask option. P44GX-50-600A-3: 27.83 x 13.24 mm body, 16.04 mm over the leads, 0.42 mm
  leads, 0.8 mm foot, 2.7 mm on 0.15 mm, 3.0 mm max. `SOP-44_13.2x27.8mm_P1.27mm` has KiCad's SOP-44_13.3x28.2mm pads
  (whose stock 3D model is not shipped) with our body; `SOP-44_13.2x27.8mm_D23C16000JGX-238` is the IC8 body marked
  Roland / R00234434 / D23C16000JGX-238 (the lot line under it is unreadable and left off).
- **IC10, IC11, IC13: 42-pin DIP sockets, 600 mil** (IC10 silk '8M, 4M ROM', IC11 'WAVE', IC13 3M brand, the last two
  empty). Stock `Package_DIP:DIP-42_W15.24mm_Socket` fits, but its 3D model is a DIP-42 chip body, so
  `DIP-42_W15.24mm_Socket_Open` is an open frame on the outline of KiCad's DIP-28 socket model (17.78 mm wide, rails
  4.0 mm tall with a contact in each hole, low end bars, two cross ribs), the same frame as the stock model.
- **IC10: Toshiba TC574200D-10** (4M UV EPROM, 256K x 16 / 512K x 8, 100 ns), a windowed CERDIP-40 seated with holes 1
  and 42 empty: chip pin N is in socket hole N+1 (photo survey). `CERDIP-40_W15.24mm_Window_TC574200D` from Toshiba's
  outline drawing WDIP40-P-600B (TC574200D-10 sheet A-161; the 1990 Non-Volatile Memories data book has the same
  numbers): ceramic 52.07 x 14.66 mm, 5.55 mm overall on a 1.2 mm standoff, 18.00 x 7.00 mm rounded-rectangle window
  centred, 1.3 mm shoulders, 0.46 x 0.25 mm pins 3.2 mm long, pin 1 1.91 mm from the end; the lid/base split and lead
  height are scaled from the drawing. Lid marking TOSHIBA / TC574200D-10 / JAPAN 9502EBK / VPP 12.5V across the notch
  end, after the board photo; the window shows a die with four cell arrays. In the stock DIP-40 frame: add it to the
  socket footprint as a second model at offset (0, -2.54, 4.0). The board's copy has a paper label over the window;
  see 'Labelled and marked ROM bodies' below. Pin-out (Toshiba sheet): 1 A17,
  2-9 A7-A0, 10 ~CE, 11 VSS, 12 ~OE, 13-28 D0/D8 ... D7 interleaved, 21 VCC, 29 D15/A-1, 30 VSS, 31 ~BYTE/VPP,
  32-40 A16-A8.
- **IC1, IC2: Panasonic MN41C4256ASJ-07** (marking confirmed): `MN41C4256ASJ` on `SOJ-20-26_7.62x17.15mm_P1.27mm`. The
  photo's gull-wing look is parallax (one lead row hidden under the body); the data sheet's page 22 shows the SOJ.
- **X1 20.000 MHz, X2 24.576 MHz: KDS moulded SMD crystals** (about 4.4 x 10.5 and 4.2 x 8.9 mm), no part number or
  drawing: stock `Crystal_SMD_HC49-SD` stays as an approximate stand-in.
- **IC12, audio D/A: unmarked brown SOP-20** (the SC-88 circuit has a Burr-Brown PCM69AU here, but that is a 7.5 mm
  SOIC and this part's lead tips are about 8.3 mm apart on the photo, so the part is not confirmed). Footprint
  `SOP-20_5.3x12.6mm_P1.27mm`: EIAJ 300 mil SOP with the pads of `SOP-14_5.3x10.3mm` (centres +/-3.5 mm, 1.9 long),
  which take 7.6-8.4 mm spans; body 5.3 x 12.6 x 1.8 mm typical EIAJ values, not measured.
- **RA1-RA6: 4-resistor chip networks**, maker not identified: gull-wing, body about 1.9 x 6.1 mm, 4 convex leads a
  side at about 1.3 mm (1.27 taken), about 5.0 mm tip to tip, lands centred 4.0-4.1 mm apart (rectified photo, about
  +/-0.7 %). Footprint `R_Array_GullWing_4x_1.9x6.1mm_P1.27mm`, ESTIMATED: pads 1.4 x 0.7 mm centred +/-2.05 mm.
  Symbol stock `Device:R_Pack04` (elements 1-8, 2-7, 3-6, 4-5).
- **CN391, CN420**: orange 2.0 mm pitch housings, 8 and 9 ways: stock JST PH footprints with the orange models above.

## Sega Super Prologue 21 sound module board (Roland 02-SE), 2026-12-04

The 02-SE, in the later SKC-1000C, puts the 01-SE's tone generator core and the DSP board's two effects channels on one
board. Most of its parts are already here (MB87837, R00671467, LC7886M, LH64256BK-70, the 33.8688 MHz SG-531, the H8/510,
the gate array, the SOP-44 and SOP-20 footprints, the gull-wing resistor networks). New for it:

- **IC5: Roland R00677245 'RHR-2342' = Fujitsu MB87B105PF**, printed Roland / R00677245 / RHR-2342 / 9531 Z54: the
  Roland-listed alternative to the XP MBCS30109B (G-800 service notes p15: one XP-CHIP symbol for both; p26: '00677245 I.C.
  MB87B105PF (or MBCS30109B)'), so the XP's pin map holds. 160-pin QFP with the XP's land (lead rows about 30.5 mm apart
  mid-lead, tips about 31.2 mm on the iFixRetro photo; the same corner silkscreen numbers). Pack by
  `make_02se_custom_ds.py`. `QFP-160_28x28mm_P0.65mm_R00677245` = stock PQFP-160 pads
  with our marked 28 x 28 x 3.2 mm body (thickness assumed, as for the XP).
- **IC1-IC4: NEC D23C16026 wave ROMs** (or 16020; suffix unsettled), Roland R00891856 / ...878 / ...8?? / ...923, -318 to
  -321. Neither suffix is in NEC's 1995 selection guide (which lists the 16000W, 16000LW and 16040A), so the pin-out is
  unverified; `uPD23C16000GX` on `SOP-44_13.2x27.8mm_P1.27mm` is the stand-in, and pin 14's polarity is a mask option anyway.
- **CN4: grey 2x17 box header**: stock `Connector_IDC:IDC-Header_2x17_P2.54mm_Vertical` with the grey model from
  `tools/colour_stock_models.py`. The board's silkscreen numbers one row 1-17 rather than odd/even; that is a schematic
  mapping (stock `Conn_02x17_Top_Bottom` or a pin-number map), not a different part.
- **CN2, CN3, CN5, CN6: white 2.0 mm side-entry headers**, about 7.6 mm deep: consistent with JST PH side-entry (S{n}B-PH-K,
  stock footprints `JST_PH_S{n}B-PH-K_1x{n}_P2.00mm_Horizontal`, whose outline is 8.6 mm including the part behind the pins).
  Roland's silkscreen '1' at the right-hand end means its numbering runs opposite to JST's, so keep the body facing the way
  the photo shows and map the pin numbers in the schematic rather than turning the footprint.

## Sega Super Prologue 21 I/O unit (Denon GU-2902-2, SKC-1000C), 2026-12-04

The I/O unit carries the SP21's CPU (H8/3003), serial and parallel I/O and the rear-panel jacks. Its photos (iFixRetro,
third-party) were used only to read markings and layouts; the jack identities come from the SP21 panel survey. Package
and connector drawings were collected from maker documents where one exists; stand-ins are named as such.

- **IC423, Fujitsu MB89371AH dual USART.** Pin table from an "MB89371APF" IC sheet (an equipment maker's, IL00D,
  pp.1-2); its I/O column contradicts its own signal list for pins 23 (DSR2) and 37 (DTR1), and the list is used. Active
  levels are not printed (the 8251 equivalents are active low). No source names the package: Fujitsu FPT-48P-M16 (12 x 12
  mm, 0.8 mm pitch, 17.2 mm span with 1.8 mm feet, 2.70 mm max; drawing F48026S-1C-1 in the MB89170 data sheet) matches the
  board, where the 12 mm body's feet reach about 2.5 mm past it on long lands. `QFP-48_12x12mm_P0.8mm_MB89371A`: pads
  3.0 x 0.5 mm centred 7.9 mm out (the feet sit 6.8-8.6 mm out). No stock KiCad footprint has this package.
- **IC422, Fujitsu MB89363BH** (dual 8255-class PPI): stock `PQFP-80_14x20mm_P0.8mm` with the model
  `QFP-80_14x20mm_MB89363BH`, built to Fujitsu FPT-80P-M06 (14 x 20 mm, 23.9 x 17.9 mm over the leads; the candidate
  package, not named by a source), marked as on the board.
- **IC421, Hitachi H8/3003**: the FP-112 footprint with the model `QFP-112_20x20mm_Hitachi_FP-112_H8-3003`.
- **IC426, Catalyst CAT28C64BP-15**: stock `DIP-28_W15.24mm` with `DIP-28_W15.24mm_CAT28C64BP` (1996 Catalyst data book
  PDIP outline: 36.7 x 13.7 x 3.95 mm on 0.9 mm), marked CSI / CAT28C64BP / -15 O9551G.
- **IC451, IC452, TI TMS27C010A-10JL** in DIP-32 sockets: stock `DIP-32_W15.24mm_Socket` (its model is an open socket)
  plus `CERDIP-32_W15.24mm_Window_TMS27C010A` at offset (0, 0, 4.0). TI drawing 4040084/B gives the 41.9 mm length, a
  4.0 mm body on 0.8 mm and the leads, but not which of its two widths applies (14.0 mm measured) nor the window size (a
  round 7.6 mm window is assumed). Lid marking TMS JL / 27C010A-10; the two parts' lot and country lines differ and are
  left off. The labelled versions are under 'Labelled and marked ROM bodies' below.
- **IC453/454 Samsung KM681000BLG-7L, IC456/457 Toshiba TC518129CFWL-10** (128K x 8 SRAMs, 525 mil SOP-32):
  `SOP-32_11.3x20.5mm_P1.27mm` with KiCad's SOP-32_11.305x20.495mm pads (the stock 3D model is not shipped); body typical
  (11.3 x 20.5 x 2.6 mm, about 14.1 mm span); marked variants `SOP-32_11.3x20.5mm_KM681000BLG-7L` and `..._TC518129CFWL-10`.
- **CN921: 2 stacked RCA**: `RCA_Jack_2x1_Stacked_SameSky_RCJ-22_Horizontal` from the Same Sky RCJ-22 drawing (Kycon
  KLP42X-60 has the same body); 20 mm wide with the ear, as on the board. **CN923: 2 x 2 RCA**: Switchcraft PJRAS2X2S01
  (14 mm column pitch against 14.3-15.1 mm measured; drawn black). Which centre hole is the upper jack is not given.
  No Japanese stacked RCA drawing could be retrieved.
- **CN922 (S-video) and CN924 (two remote jacks): 4-pin mini-DIN** `MiniDIN-4_SameSky_MD-40SM_Horizontal`, the
  fully dimensioned pre-2022 Same Sky layout; no drawing of a dual side-by-side block was found, so CN924 is two of these
  at the measured ~18 mm pitch. **CN925**: `DIN-8_262deg_SameSky_SDS-80J` stands in for the panel survey's 8-pin DIN (low
  confidence: the board's collar is about 8.6 mm across with a 2.8 mm hole, which does not look like a DIN socket).
- Stock fits: S001 `SW_DIP_SPSTx08_Piano_10.8x21.88mm_W7.62mm_P2.54mm` (its model is already blue), X601
  `Crystal_SMD_SeikoEpson_MA406-4Pin_11.7x4.0mm` (9.6 mm land pitch against 9.55 measured), the modular jack
  `RJ12_Amphenol_54601-x06_Horizontal` (6-position stand-in; the board's shielded jack is larger: set the model
  `RJ11_6P_Shielded_17.6x17.0x15mm`, a 17.6 x 17.0 x 15 mm grey-beige body under a metal shell with four contacts, built
  to the photo measurements on those pads and ESTIMATED), CN920 DE-9 socket.
  LF901-LF912 (3-lead axial EMI filters) have no footprint: lead spacing unknown.
- **CN201 (2 x 14, top entry) and CN203 (2 x 13, side entry): JST PHD 2.0 mm headers**, white. KiCad ships the
  footprints but no PHD models at any size; `JST_PHD_B28B-PHDSS_2x14_P2.00mm_Vertical` and
  `JST_PHD_S26B-PHDSS_2x13_P2.00mm_Horizontal` (named after the stock footprints) are built from JST's PHD
  catalogue (ePHD, page 3): B = A + 3.9 mm long, top entry 6.5 mm tall and 5 mm deep with the rows 1.5 mm in; side
  entry 5 mm tall, 9.5 mm from the mating face to the back, rows 7.0 / 9.0 mm behind the face. `phd_top(n)` and
  `phd_side(n)` in `tools/build_models.py` make any other size.

### Denon GU-2824-3 I/O unit (A build), 2026-12-05

The A build's I/O unit, surveyed from the ConsoleMods photo (third-party; read for markings only). Most parts are shared
with the GU-2902-2 above. New bodies: IC453 / IC454 Epson SRM20100 SRAMs (`SOP-32_11.3x20.5mm_SRM20100LM85` on
`SOP-32_11.3x20.5mm_P1.27mm`: SRM20100LM85 / F475 372 / (Epson logo) JAPAN; the small speed suffix reads 85, possibly 8S);
CN406A, an orange JST VH B2P-VH (`JST_VH_B2P-VH_1x02_P3.96mm_Vertical_Orange`, and a natural `..._Vertical`, on the stock
footprint, whose model this KiCad does not ship), built by `vh_top(n)` from JST's VH catalogue (eVH, Jan 2026, p.3: 10.9 mm
post above the board, 3.7 below, 8.5 mm deep with the pins 3.7 mm from the lock side; base 6.8 x 3.2 mm, lock wall to 9.4 mm
and its latch ridge scaled from the exact-scale drawing); IC437, a DIP-18 whose marking is illegible
(`DIP-18_W7.62mm_Plain`, a JEDEC-typical 300 mil body: stock KiCad ships only the STEP); IC421, the same H8/3003 with
this board's lot (`QFP-112_20x20mm_Hitachi_FP-112_H8-3003_4J1`: H8/3003 / 4J1 T / HD6413003F10 / JAPAN, measured at
40 px/mm; the name HITACHI in plain type stands where the chip has its emblem).

## Sega Super Prologue 21 TDK modem board (EAAB0711-3 / P150 B, SKC-1000C), 2026-12-05

The B build's modem: a Rockwell RC144DPi chip set (C39R/U controller and RC144DPi data pump) behind a TDK line
transformer. Surveyed from the TechDocs rectified photo of iFixRetro IMG_1392 (third-party; read for lands, sizes and
markings only, not kept here), at 20 px/mm. Markings are placed about each part's top-face centre, which parallax moves
off the footprint centre on the photo; part heights are ESTIMATED from that parallax unless a drawing gives them.

- **U14, Rockwell C39R/U (C4000-13)**: `PLCC-84_29.3x29.3mm_P1.27mm_LongPads` with the model
  `PLCC-84_29.3x29.3mm_Rockwell_C39R-U_C4000-13`. The solder fillets end 16.15 mm off the centre, ~1 mm beyond KiCad's
  IPC land, so the pads keep the stock inner ends (13.5 mm) and run out to 16.15 mm (2.65 x 0.65 mm). Body JEDEC MO-047
  (29.31 mm, 30.23 mm over the leads, 4.5 mm). White-ink marking C39R/U / C4000-13 / (c) Rockwell 93 / 9517 A72710.2 /
  Korea; the maker's emblem below it is left off.
- **U15, Rockwell RC144DPi (R6645-20)**: `PLCC-68_24.2x24.2mm_P1.27mm_LongPads` (pads 2.6 x 0.65 mm to 13.55 mm, ~0.9 mm
  beyond the stock land) with `PLCC-68_24.2x24.2mm_Rockwell_RC144DPi_R6645-20`: RC144DPi / R6645-2Ø / ©ROCKWELL·93 /
  9545 A84685-3 / MEXICO in a thin condensed face with a slashed zero; the emblem is left off.
- **T1, TDK A10-01**: `Transformer_TDK_A10-01_SMD-10_P2.54mm`, numbered like KiCad's SMDIP-10 so it replaces that
  stand-in at the same rotation: feet at 2.54 mm in rows 15.55 mm apart (feet 6.4-9.15 mm off the centre line), pads
  3.2 x 1.3 mm. Model `Transformer_TDK_A10-01_SMD`: black bobbin 15.5 x 12.5 mm, windings, a beige taped core band
  13.8 x 5.2 mm marked A10-01 / (dot) TDK and the TDK mark; bobbin 6.5 mm and band 9.0 mm tall (ESTIMATED).
- **Y1, 35.2512 MHz crystal** ('35.251 / KDK 5H', reading down the part): `Crystal_SMD_KDK_35.251_OnDFAS11`, on the
  stand-in `Oscillator_SMD_Fordahl_DFAS11-4Pin_7.0x5.0mm_HandSoldering`: black 4.9 x 7.2 x 2 mm body, terminals leaving
  the long sides near the ends to corner pads 5.9 x 5.3 mm apart.
- **Y2, 9.8304 MHz KDS crystal** ('KDS 5G / 9.830'): `Crystal_SMD_KDS_9.830_OnSG8002JC`, on the stand-in
  `Oscillator_SMD_SeikoEpson_SG8002JC-4Pin_10.5x5.0mm_HandSoldering`: 11.5 x 5.1 x 3.5 mm body, four 2 mm J-lead tabs
  4.92 mm apart; the spaced marking is placed character by character (`chars`).
- **J3 / J4, unshielded 6P4C modular jacks, dark grey**: `ModularJack_6P4C_Unshielded_DarkGrey_OnMJEA-660X1`, on the
  stand-in `RJ25_Wayconn_MJEA-660X1_Horizontal` (whose own model this KiCad lacks): 14.2 mm wide on the pegs' centre, a
  six-slot comb on top with the four contact wires, opening toward the board edge. Depth 16.5 mm and height 11.6 mm are
  ESTIMATED (the fronts run under the case's tray lip on the photo).
- **Z1, blue sealed box** (hook-relay class, type not read): `Relay_Box_Blue_7.4x14.2x10mm_OnG6E`, on the stand-in
  `Relay_SPDT_Omron_G6E`: 7.4 x 14.2 x 10 mm on the silkscreen outline, the lighter window near the pin-1 end of the lid;
  pins drawn at the stand-in's pads.
- **Marked SOPs** (optional bodies, laser or ink as on the board): U3 and the two unlabelled HC08s
  `SOP-14_5.3x10.3mm_HD74HC08FP_5J1T` and the HC00 `SOP-14_5.3x10.3mm_HD74HC00FP_5G1T` on tbd's
  `SOP-14_5.3x10.3mm_P1.27mm` (Hitachi emblem as two rings, the lot, the type; index notch and two mould marks; the
  three HC08s share one model); U10 `SOP-28_8.4x18.16mm_KM62256CLG-7L` on the stock land (SEC / KOREA 530Y /
  KM62256CLG-7L, 2.4 mm body typical); U8 `SOP-8_3.9x4.9mm_Span7.6mm_AT24C02N` on tbd's `SOP-8_4.4x5.0mm_P1.27mm`
  (a 150 mil body whose leads reach 7.6 mm over the tips on the photo, onto the stand-in's pads; white-ink ATMEL518 /
  24C02N / (dot) SC).

## Sega Super Prologue 21 main board (837-11814 'IC BD COMMANDER C', SKC-1000C), 2026-12-05

The main board is a Saturn-derived design (two SH-2s, the SCU / VDP / SCSP customs, the CD-block SH-1 and YGR019B)
plus the SP21's own I/O. Its photo (iFixRetro IMG_1440, third-party) was rectified to board millimetres by the TechDocs
research tools and used only to read markings and to measure hole and lead positions; it is not in this repository.
Nothing was taken from the Saturn VA0.5 reproduction (CERN-OHL-S); where its pad counts or pitches were compared, that
is said below.

- **CN1, the unpopulated cartridge slot**: `Sega_Cartridge_Slot_2x67_P1.00mm_Staggered_SP21_CN1`. 2 x 67 contacts at
  1.0 mm, each row in two columns 2.0 mm apart with the even pins half a pitch along (columns B odd, B even, A odd, A
  even at x -3, -1, +1, +3, as the board's B1 B2 A1 A2 silk), an 8 mm key gap after pin 36. 112 hole centres found by
  template matching and fitted to that grid with separate x / y scales: rms 0.02 / 0.06 mm at a local photo scale of
  0.985 / 0.988, so the nominal 1.0 / 2.0 mm steps hold. Every fifth pin (5, 10 ... 65, both rows) has a large ring on
  the board and here (1.7 mm). Mechanical holes, symmetric about the grid centre to within 0.2 mm: plated Ø3.5 at
  ±46.05 and Ø2.5 at ±41.25 on the centre line, 2.2 x 3.7 mm slots at (-3.2, -40.6), (+3.2, +40.6) and in the key gap
  at (±3.2, +2.5), 0.9 x 4.7 mm slots at (+4.45, -40.4) and (-4.45, +40.4). Pad sizes and the 0.6 mm drill are
  ESTIMATED. The 134-pad count and 1.0 mm pitch agree with the VA0.5 CART_SLOT (compared after measuring).
- **CN11, an unpopulated 100-hole footprint**: `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11`. 2 x 50 at 1.0 mm,
  four columns 1.5 mm apart, even pins staggered; all 100 holes fitted (rms 0.03 / 0.16 mm; scale 0.999 / 1.007, so
  metric rather than inch steps). Drawn with pin 1 at the top; it sits on the board at 180 degrees. Two keyhole
  cut-outs on Edge.Cuts 8.4 mm to the side (3.7 x 1.95 mm heads outward, 1.9 mm necks ending at ±24.0 mm). Pads ESTIMATED.
- **IC20, Sega 315-5746 (Saturn clock PLL)**: `QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746` with its own model. No drawing
  exists; from the photo: about 7 x 7 mm, 10 lead positions a side at 0.65 mm; two opposite sides carry 3 leads, two
  ~1.0 mm tabs, 3 leads, the other two 4 leads, one tab, 4 leads (28 leads, tabs T1-T6 of unknown function), about
  10.6 mm over the leads. Pin 1 at the body's index dot, numbering counter-clockwise skipping the tabs; the board's own
  silkscreen (1 with an arrow, 7, 15, 20) confirms it. The 28 + 6 count agrees with the VA0.5 footprint. Lands (0.4 / 1.05 x 1.9 mm at ±4.65) and the 2.0 mm body are our estimates.
- **Sega customs on stock footprints**, marked as on the board; Sega published no drawings, so body heights are typical
  EIAJ / JEDEC values (28 x 28: 3.3 mm on 0.25; 14 x 20: 2.7 mm on 0.1), flagged as assumed: IC5 315-5688
  (`QFP-208_28x28mm_315-5688` on `PQFP-208_28x28mm_P0.5mm`), IC10 315-5883 (`QFP-168_28x28mm_315-5883`), IC14
  315-5890-02 (`QFP-160_28x28mm_315-5890-02`), IC17 315-5687 / YMF292-F (`QFP-128_28x28mm_315-5687`), IC6 315-5778
  (`QFP-100_14x20mm_315-5778` on `PQFP-100_14x20mm_P0.65mm`).
- **Mask ROMs**: IC7 MPR-17450A (`DIP-42_W15.24mm_MPR-17450A` on stock `DIP-42_W15.24mm`, a typical 600 mil plastic
  body), IC407-IC409 MPR-17149 / 17150 / 17151 (`SOP-44_13.2x27.8mm_MPR-17149`, `-17150`, `-17151` on `SOP-44_13.2x27.8mm_P1.27mm`, the NEC
  P44GX body as an assumption). The fourth lot digit of MPR-17150 reads '0' or 'C'; '0' is used.
- **Hitachi**: IC1 / IC2 SH-2 HD6417095 F28: `QFP-144_20x20mm_Hitachi_FP-144J_SH-2_HD6417095F28` on stock
  `LQFP-144_20x20mm_P0.5mm` (whose own model is 1.5 mm tall), built to Hitachi FP-144J from the SH7604 hardware manual
  (ADE-602-085C, Figure C.1: 22.0 ±0.2 mm span, 0.22 mm leads, 0.5 mm foot, 2.70 mm body on 0.10, 3.05 max); that the
  HD6417095 shares the SH7604's package is an assumption. IC36 SH-1 HD6437097F: a second marked model on the FP-112
  footprint. IC37 YGR019B: `QFP-168_28x28mm_Hitachi_FP-168_YGR019B` on `PQFP-168_28x28mm_P0.65mm`, built to Hitachi
  FP-168 (Renesas PRQP0168JA-A: 31.2 mm span, 0.32 mm leads, 0.8 mm foot, 3.20 mm body on 0.15, 3.56 max); the part's
  package code is not documented, its 28 mm body and 0.65 mm pitch are measured.
- **Others**: IC201 LSI L64111QC-30 (`QFP-100_14x20mm_L64111QC-30`, typical 14 x 20 body), IC203 / IC204 WDC
  WD33C93BJM (`PLCC-44_16.6x16.6mm_WD33C93BJM` on stock `PLCC-44_16.6x16.6mm_P1.27mm`; J-lead body at JEDEC MO-047
  typical sizes, 3.8 mm on 0.6; pin 1 mid-left on the board per the WD 1993 data book's Figure 2-1), IC232-IC234 Sony
  CXD1175AM and IC21 Sony CXA1645M (`SOP-24_5.3x15mm_Sony_CXD1175AM`, `..._CXA1645M` on stock
  `SO-24_5.3x15mm_P1.27mm`): Sony SOP-24P-L01 (EIAJ SOP024-P-0300-A; CXD1175AM page of Sony's 1993 A/D, D/A data
  book): 15.0 x 5.3 mm, 7.9 mm span, 0.45 mm leads, 1.85 mm seated on 0.1, pin-1 dimple. IC233 / IC232's markings are
  partly hidden; IC234's reading is used for all three.
- **Memories**: IC3 / IC4 / IC11 Hitachi HM5241605TT17S (4 Mbit SDRAM, 128K x 16 x 2 banks): `TSOP-II-50_10.16x20.95mm_P0.8mm_Hitachi_TTP-50D`,
  Hitachi TTP-50D (1994 Graphic Memory Data Book, HM5241605 ADE-203-186, p.49; ADE-203-381B p.52): 20.95 x 10.16 mm body,
  11.76 ±0.2 mm span, 0.8 mm pitch, 0.27 mm leads, 0.5 mm foot, 1.2 mm max; pads as KiCad's TSOP-II-54_22.2x10.16mm; marked
  model `TSOP-II-50_10.16x20.95mm_HM5241605TT17S`. IC19 Hitachi HM514270CJ7 and IC31 / IC32 / IC38 Hyundai HY514260B
  JC-70: `SOJ-40_10.16x25.8mm_P1.27mm_Hitachi_CP-40DA`, Hitachi CP-40DA (HM514270C sheet ADE-203-365A p.26: 25.80 x 10.16
  mm, J-leads 9.40 ±0.25 mm apart at the board, 11.18 mm over them, 3.50 mm on 0.8); the Hyundai 'JC' outline (1993
  HY514260 sheet, package page) lies within it; pads as KiCad's SOJ-44_10.16x28.575mm. All 40 positions are populated.
  The two makers' pinouts differ (Hitachi LWE 12 / UWE 13 / CAS 28; Hyundai WE 13 / UCAS 28 / LCAS 29, NC 11 / 12).
  Marked models `SOJ-40_10.16x25.8mm_HM514270CJ7` and `..._HY514260BJC-70`.
- **X201 / X202, Epson SG-615P** (19.6608 and 8.0000 MHz): `Oscillator_SeikoEpson_SG-615P`, Epson quartz catalogue (1999)
  p.30: 14.0 x 8.65 mm, 4.7 mm max, J-leads on 5.08 x 7.62 mm, Epson's land (1.3 x 3.0 mm pads on 5.08 x 8.8 mm centres);
  pin 1 OE by the index notch, 2 GND, 3 OUT, 4 VDD. Marked models `Oscillator_SG-615P_19.6608MHz`, `..._8.0000MHz`.
  X401 (marked '16.934M 621', i.e. 16.9344 MHz; a ~4.9 x 10.6 mm SMD body, probably a two-terminal crystal) is not
  identified and has no footprint here.
- **IC9, Sega 315-5744 = Hitachi HD404920FS (Saturn SMPC)**: `QFP-64_14x20mm_P1.0mm_Hitachi_FP-64` with the marked
  model `QFP-64_14x20mm_Hitachi_FP-64_315-5744`. No HD404920 sheet was found. Hitachi's suffix rule (HD404708/709 ordering
  table, 1989 4-bit microcomputer data book #U76) makes FS = FP-64B (p.20: 24.8 x 18.8 ±0.4 mm over the leads, 1.2 mm
  foot), but the board photo measures 19.7 mm toe to toe across the long rows (a method that reads 0.3-0.95 mm short on
  the SH-2s' FP-144J), which only FP-64 fits (p.19: 20 x 14 mm body, 25.6 x 19.6 ±0.4 mm over the leads, 19 + 13 leads at
  1.0 mm, 0.35 mm leads, 1.7 mm foot, 2.9 mm max); INFERRED. The board's silkscreen (19, 33, 51, 52, 64 at the row
  ends) numbers the leads 1-19 / 20-32 / 33-51 / 52-64 counter-clockwise, as Hitachi does. Body 2.6 mm on 0.15 assumed. `QFP-64_14x20mm_P1.0mm_Hitachi_FP-64B`
  is kept for FP-64B parts; its 2.1 mm pads would also take an FP-64.
- **CN501 / CN502, half-pitch 50-position right-angle sockets**: `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal`, a
  candidate (the board's tails are hidden under the shells). 3M TS-0531-B sheets 2-3: four tail rows 1.90 mm apart at
  1.27 mm, positions 1-25 alternating on the two rear rows and 26-50 on the two front rows (26 behind 1), Ø0.70 mm holes;
  mounting holes 46.50 mm apart on the second row from the rear (plated Ø2.60 ground lock), flange face 8.6 mm ahead at
  the board edge; 52.4 mm flange, 42.4 mm body, 35.5 mm shroud, 9.4 mm tall. The model is simplified (shell, flange, D
  shroud, insulator, tails).
- **EM2-EM35, orange 3-terminal EMI filters**: `Filter_EMI_3Pin_SMD_P2.50mm_SP21`, ESTIMATED: the empty positions show
  three square pads about 1.5 x 1.4 mm, 2.5 mm apart, in an 8.4 x 2.6 mm silk box; the fitted parts are ~6 mm epoxy discs
  on formed leads leaning over their neighbours. No maker drawing matches (Murata NFM40R / 41R / 61R and TDK ACF451832 are
  far smaller chips); they look like an SMD form of Murata's leaded DSS306 disc filters, but no such part was found. Pin 2
  (centre) is ground, as every one of the VA0.5 reproduction's 35 equivalent filters is wired.
- **Bodies for stock footprints with no model in this install** (KiCad's VRML export silently drops them):
  IC18 Motorola MC68EC000FN12 (`PLCC-68_24.2x24.2mm_MC68EC000FN12` on `PLCC-68_24.2x24.2mm_P1.27mm`; JEDEC MO-047 typical:
  24.2 mm body, 25.15 mm over the J-leads, 4.5 mm; marked MC68EC000FN12 / 2F30A / SSAE9603B under MOTOROLA in plain type
  for the emblem, the last character 'B' or '8'); IC39 Sharp PQ30RV21 (`TO-220-4_Horizontal_TabDown_PQ30RV21` on the stock tab-down footprint:
  10.0 x 9.25 x 4.5 mm body, tab and Ø3.5 hole at KiCad's positions; marked PQ30RV21 / SHARP / 24 (logo) FN); CN203, a
  generic 2 x 25 latched box header (`IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical`, the shroud as the stock footprint's
  F.Fab, 8.9 mm tall, latches closed); JST PHD `JST_PHD_B18B-PHDSS_2x09_P2.00mm_Vertical`, `JST_PHD_S16B-PHDSS_2x08_P2.00mm_Horizontal`
  and `JST_PHD_S18B-PHDSS_2x09_P2.00mm_Horizontal` (also used on the 02-SE) from `phd_top` / `phd_side`.
- **CN202, red 2 x 19 2.0 mm header**: stock `PinHeader_2x19_P2.00mm_Vertical` with the model
  `PinHeader_2x19_P2.00mm_Vertical_Red`, KiCad's model with the housing recoloured by `tools/colour_stock_models.py`.

### Main board A (837-11135 'SATURN FOR KARAOKE', 171-6900B, A build), 2026-12-06

The A build's main board carries the Saturn VA0 chip set in the same floor plan. Its photo (Reddit, third-party, about
5.4 px/mm) was rectified to board millimetres by the TechDocs research tools and used only to read markings, layouts and
lands; it is not in this repository. At that resolution the measured text boxes carry about 0.25 mm of blur, which the
bodies take off, and each marking is placed relative to its part's top face as seen. Characters that cannot be resolved
are left off rather than guessed.

- **CN1, a black card-edge socket** (the link to the GU-2825 card set): `CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey`
  with the model `CardEdge_Socket_2x70_P1.27mm_Vertical_Black`. Contacts on both walls of a slot, 72 positions at 1.27 mm
  (comb-fitted on the contact rows: 1.294 mm projected, the 1.019 housing-height parallax) with a key bar over the middle
  two, so 70 contacts a wall (140 in all; the board's silkscreen '70' at the left end, a triangle and '1' at the right).
  The two end contacts at each end stand higher than the rest. One tail row shows through the housing's lower front edge:
  2.54 mm pitch (27 tails comb-fitted, at board level), at the odd contacts, 3.6-4.3 mm in front of the slot, with the
  tail at the key missing. The three hidden rows are ASSUMED (even front contacts at +1.27 mm, the back wall mirrored), on
  a 1.27 x 2.54 mm grid; 0.75 mm drills and 1.2 mm pads ESTIMATED; no mounting pegs seen. Housing 96.6 mm with grey end
  towers (square openings) to 106 mm, base about 9.2 mm deep, about 9 mm tall, all ESTIMATED from parallax; symmetric
  about the key once parallax is allowed for. Origin at the key; on this board the front odd tails read at y 13.1 and
  contact 1's tail at x 165.05, which puts the origin at about (119.97, 9.29).
- **Marked bodies for this board's lots**, on the 837-11814's packages and footprints: IC14 `QFP-160_28x28mm_315-5690`
  (SEGA / 315-5690 / FH3006 / 9501 LAID; the VA0 VDP2), IC5 `QFP-208_28x28mm_315-5688_9502` (SEGA / 315-5688 / FH3007 /
  9502 OAEG; O or D, the rounded left side and a template match favour O), IC17 `QFP-128_28x28mm_315-5687_9501` (SEGA /
  315-5687 / YMF292-F / 9501 ABKE), IC6 `QFP-100_14x20mm_315-5778_9503` (SEGA in the logotype / 315-5778 / 4L02F2718 /
  JAPAN 9503?EAI, the fifth lot character left as a gap), IC9 `QFP-64_14x20mm_Hitachi_FP-64_315-5744_5A3` (SEGA /
  315-5744 A05 / HD404920FS / 5A3 JAPAN; 5 or 6, a template match favours 5), IC18
  `PLCC-68_24.2x24.2mm_MC68EC000FN12_0F90A` (MOTOROLA in plain type for the emblem / MC68EC000FN12 / 0F90A /
  QQZX9427, laid out lower than the 837-11814's lot). Ejector dimples and pin-1 dots as seen.
- **Memories**: IC12 / IC13 / IC15 / IC16 NEC uPD4502161G5-A12-7JF (2 Mbit SDRAM in the 50-pin 400 mil TSOP II, read as
  NEC JAPAN / D4502161G5 / -A12-7JF.. with a lot line below): `TSOP-II-50_10.16x20.95mm_uPD4502161G5-A12` on the TTP-50D
  footprint, the unread tail of line 3 and the lot line left off. IC11 Hitachi HM5241605TT17S:
  `TSOP-II-50_10.16x20.95mm_HM5241605TT17S_LotUnread`, the 837-11814 body's layout (it agrees within 0.3 mm) without its
  date / lot line, which this photo does not resolve. IC19 Panasonic MN414270SJ-08 (sound DRAM):
  `SOJ-40_10.16x25.8mm_MN414270SJ-08` on the CP-40DA footprint (Panasonic JAPAN / MN414270SJ-08 / 950810A25). IC8 Epson
  SRM20257LLM: `SOP-28_8.4x18.16mm_SRM20257LLM` (SRM20257LLM.. / F51N 128 / (Epson mark) JAPAN; the speed suffix left
  off), a 450 mil body: the photo's tinned pads end 13.4 mm apart, as stock `SOP-28_8.4x18.16mm_P1.27mm`'s do, not
  `SOIC-28W_7.5x17.9mm_P1.27mm`'s 11.35 mm.
- **Plain bodies**: IC7, a black plastic DIP-42 with no legible print (`DIP-42_W15.24mm_L54.8mm_Plain` on stock
  `DIP-42_W15.24mm`: the photo's top face is 55.1 mm long, so 54.8 mm against the MPR-17450A's 52.6; two ejector
  dimples 28.4 mm apart, notch at the pin-1 end); `QFP-168_28x28mm_P0.65mm_Plain` (IC10, VDP1, marking not legible),
  `QFP-144_20x20mm_Hitachi_FP-144J_Plain` (IC1 / IC2 SH-2s) and `QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746_Plain` (IC20) for
  chips whose markings the photo does not resolve.

### GU-2825-1 SCSI / MPEG-audio card (Denon 2222825003, A build), 2026-12-06

The A build's karaoke card: the 837-11814's karaoke chips in earlier lots. Its photo (ConsoleMods, third-party, about
16 px/mm) was rectified to board millimetres by the TechDocs research tools and used only to read markings, layouts and
lands; it is not in this repository. Text boxes are measured relative to each part's top face as seen and lose about
0.08 mm of blur; characters that cannot be resolved are left off rather than guessed.

- **B401, the card-edge plug** (the mate of the 837-11135's CN1): `CardEdge_Plug_2x70_P1.27mm_Straddle_CentreKey` with
  `CardEdge_Plug_2x70_P1.27mm_Straddle_Black`. 72 positions at 1.27 mm with the key over the middle two (the photo's
  contact rows read 1.293 mm, the plug's contacts standing about 2.7 mm off the board face), 70 contacts a face, numbered
  and placed as the socket's: A1-A70 on the top face (F.Cu), B1-B70 on the bottom (B.Cu), contact 1 at +x, the key at the
  origin, which sits on the board edge. The top face meets the socket's A wall if the card's top faces the socket's A
  (+y) side; facing the other way, pad xn(n) on F.Cu meets the socket's B(71-n). The pads lie under the housing and are
  ESTIMATED (0.7 x 3.0 mm, 0.5-3.5 mm in from the edge). The board's traces run at 1.27 mm under the housing's top edge
  (y 97.45 on the photo), so the board most likely continues under the plug to its edge at 101.85 rather than stopping at
  97.7; the housing grips it about 4.5 mm deep. Housing about 108 mm with end ears, the blade 1.6 mm thick and 6 mm long
  (ESTIMATED, to the socket's slot).
- **CN702A**: `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` with `BtoB_2x35_P1.27mm_Vertical_Housing_Black`, the same
  connector as the GU-2825-2's CN702B (below), which it mates. First read as a right-angle 2 x 24 socket at 2.54 mm: the
  row of 18 points at 2.535 mm (x 226.5) is a tail row like CN702B's, spanning 43.0 mm = 34 x 1.27, and the housing
  only seems to reach the board edge because its top, about 8 mm up, appears about 5.5 mm further out (the camera is
  181 mm up, 118 mm to the left). The outline, its centre tab and the end towers match CN702B's; the top is too dark to
  see, so its body is a closed housing.
- **CN12A**: `PinSocket_2x19_P2.00mm_Vertical_AB` with `PinSocket_2x19_P2.00mm_Vertical_Brown`, the same top-entry 2 x 19
  socket at 2.0 mm as the GU-2825-3's CN12B (below). First read as a right-angle 2 x 22 connector at 1.778 mm, but the
  22 pads at 1.79 mm (y 9.0) are not its tails: one of them is an open hole, traces run from the row under the housing,
  and the housing's openings repeat at 32.7 px against the pads' 29.1 px (2.0 mm against 1.78 mm; the same pitch would
  need a housing about 19 mm tall), about 19 to a row. Openings seen from above make it top entry; its apparent depth is
  its top plus the wall facing the camera. Pin-field centre about (187.4, 3.3) on the card's survey frame (+/-1.2 in x,
  +/-0.6 in y, from the housing ends and the opening pattern with the top taken as 4.6 mm up); the pin-1 end is not seen.
  The 22-hole row is a separate, empty site: `SIP-22_P1.778mm`, the GU-2825-3's IC67 land; no designator read.
- **CN17A**: `JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical` with `JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical_Orange`: KiCad's ZH pads
  and outline extended to 15 circuits (the housing on the photo is 24.4 mm against ZH's 24.0), JST's 5.6 mm mounting
  height.
- **CN705**: `BoxHeader_2x19_P2.00mm_Vertical_AB` with `BoxHeader_2x19_P2.00mm_Vertical_Brown`: rows A (y 0) and B
  (+2.0), A1 at the origin and A19 at x -36 as the silkscreen (A1 / A19 / B19); shroud 40.4 x 6.9 mm, its B-side wall low
  over the middle 22.8 mm as the photo shows; 7.0 mm tall ESTIMATED.
- **CN9A, the 50-way SCSI header**: stock `IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical` (its pads fit: the pin tips
  read 2.740 mm apart along the row and 2.77 mm across, 2.54 mm at the tips' 1.08 magnification) with the model
  `IDC-Header_2x25_P2.54mm_Latch_Vertical_H14_Black`, as KiCad ships no model for the latch footprints. The housing is
  taller and narrower than the generic 837-11814 CN203 body: with the camera about 181 mm up, the pin tips stand about
  13.4 mm and the shroud's top edges about 14.0 mm (+/-1.5 mm with the camera height), and the top is about 7.5 mm
  across (8.0 drawn, 0.9 mm walls). Three 5 mm slots cut the south (odd-row, polarising) wall at the centre and +/-11.5 mm,
  down to about 7 mm; with the stock rotation 90 they face the board's +y as on the photo, which puts pin 1 at the west
  end if the part follows the usual slot-to-pin-1 rule (not seen on the photo). The east latch is closed, its top 1.6-7.5
  mm past the last pin; the west one stands open on the photo. Both are drawn closed in 8 mm end walls, 4.4 mm wide,
  16.5 mm tall with ribbed thumb grips. The body sits inside the stock outline (82.9 mm shroud, open-latch outlines), so
  the stock courtyard covers it with room to spare.
- **Marked bodies** on the 837-11814's packages: IC11 / IC12 `PLCC-44_16.6x16.6mm_WD33C93BJM_9432E` (WDC /
  WD33C93BJM / 00-06 9432 E / 79711A2-2021, both alike; the maker's emblem left off); IC5
  `QFP-100_14x20mm_L64111QC_MAD-UD2` (LSI, in plain type / L64111QC / MAD-UD2 / WA0252?P / NNP 94?8 (triangle)(circle) /
  8C13H?MUDFAA, no '-30'; the three '?' lie under an orange smudge and are left off); IC16 / IC17
  `QFP-48_12x12mm_MB89371AH_9421Z44`; IC47 `QFP-80_14x20mm_MB89363BH_9442K19` (the photo's lead pitch is 0.8 mm, as
  the 837-11814 body's FPT-80P-M06 already is; the board's pads run about 1 mm past stock PQFP-80_14x20mm's); X701 /
  X702 `Oscillator_SG-615P_19.6608MHz_4440A` / `Oscillator_SG-615P_8.0000MHz_4440A` (SG-615P B / frequency M / 4440A,
  with EPSON in plain type for the maker's mark).
  IC54 `SOP-24_5.3x15mm_Sony_CXD1175AM_LotUnread` (SONY / CXD1175AM where the 837-11814 lot has them; the
  out-of-focus lot line left off) and `SOP-24_5.3x15mm_Sony_Plain` for IC53 / IC59, which show no legible print.
- **Logic**: IC31 / IC32 / IC35 Toshiba TC74ACT541F `SOP-20_5.3x12.6mm_TC74ACT541F_9443H` (Toshiba T / 9443H /
  74ACT541): a 300 mil EIAJ SOP, its top face 5.1 x 12.7 mm with the lead tips about 7.8 mm and the pads about 9.2 mm
  apart, so tbd's `SOP-20_5.3x12.6mm_P1.27mm` fits rather than SOIC-20W. IC37 / IC38 National 74ACTQ543
  `SOIC-24W_7.5x15.4mm_74ACTQ543_P47AB` (National mark, a slashed ring here / P47AB / 74ACTQ543, pin-1 dimple). Hitachi
  HD74AC138FP (IC18-IC20) `SOP-16_5.3x10.2mm_HD74AC138FP_4G1T` (FP-16DA, 10.06 mm), AC04 (IC45)
  `SOP-14_5.3x10.3mm_HD74AC04FP_4G1T` and AC08 (IC42) `SOP-14_5.3x10.3mm_HD74AC08FP_LotPartRead` (lot 4?1T: its second
  character is not legible, and a template match cannot separate G from C even on IC20), each with the Hitachi emblem
  and the index dimple; lot and type lines placed as IC20's, the clearest.
- **IC6** (Toshiba SOJ-26/20, '-70', marking illegible) needs nothing new: tbd's `SOJ-20-26_7.62x17.15mm_P1.27mm`
  carries a plain body.

### GU-2825-2 ROM card (Denon, A build), 2026-12-06

The A build's card with the CS0 mask-ROM column (three SOP-44s fitted, four sites empty, as on the 837-11814) and its bus
buffers. Its photo (ConsoleMods, third-party, about 17 px/mm, a night-mode shot) was rectified to board millimetres by
the TechDocs research tools and used only to read markings, layouts and lands; it is not in this repository.

- **CN702B, the board-to-board socket** (the mate of the GU-2825-1's CN702A): `BtoB_2x35_P1.27mm_Vertical_THT_Staggered`
  with `BtoB_2x35_P1.27mm_Vertical_Socket_Black`. A vertical socket, not an overhanging one: its two rows of 35 contacts
  read 1.333 mm apart in the photo, 1.27 mm at the 1.05 magnification of their ~8 mm height, which also moves their image
  4.4 mm outward over the board edge. On the board, one row of 18 tails at 2.541 mm (x 19.4-62.6, y 220.66, square to the
  edge within 0.2 degrees) spans exactly the 35 contacts' 43.18 mm, so it is one row's odd contacts; the other three
  rows lie under the housing and are ASSUMED as the even ones and the B row mirrored about the contact rows, 1.905 mm
  apart, which centres them on the contact rows as measured. Housing 60.3 x 7.5 mm (outline 0.9 mm before the tail row),
  9.0 mm tall, with a rib at the middle of the A side that the silkscreen outline also has, square guide holes in the end
  towers and the open slot. Pad 1 at the A-side end at -x; the contact-1 end is not seen. CN702A on the GU-2825-1 shows
  the same tail row (2.535 mm, 18, 43.0 mm), outline, rib and towers. Placed by the pin-field centre: CN702B (41.0, 223.5)
  at rotation 0, CN702A (229.36, 56.1) at rotation 90 on their cards' survey frames.
- **RAX1 / RAX2** (no designator seen): `R_Array_SIP9_P1.778mm_Flat` with `R_Array_SIP9_P1.778mm_Flat_Blue`. Blue SIP
  networks lying flat over the SOP-20s' top lead rows, their pins along the body's upper edge at 1.79 mm (taken as 0.07
  in): RAX2 shows nine (x 21.9-36.25), RAX1 seven with two more under C117, counted from its 16 mm body.
- **CN911**: `JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal_ReverseNumbered`. A red 3-way side-entry header at 2.5 mm whose board
  prints '1' at the end JST's S3B-XH-A numbers 3 (mating face out over the left edge, '3' at the top): KiCad's land and
  model with the pads numbered 3-2-1, used at the same rotation (270) as the stock land.
- **Logic**: IC21-IC23 `SOP-20_5.3x12.6mm_HD74HC541FP_4F2T` (Hitachi emblem / 4F2T / HC541, measured on IC21; ejector
  marks at two corners); IC24 `SOP-20_5.3x12.6mm_Toshiba_Plain` (no legible print); IC26
  `SOP-20_5.3x12.6mm_TC74ACT541F_LotPartRead` (Toshiba T / 94??H / 74ACT541 laid out as the GU-2825-1's 9443H, the lot's
  middle two left off); IC27 `SOP-16_5.3x10.2mm_HD74AC138FP_LotUnread` (emblem / AC138; the lot reads ?C1?, and C cannot be
  told from G here, so it is left off). All on tbd's `SOP-20_5.3x12.6mm_P1.27mm` and stock `SOIC-16W_5.3x10.2mm_P1.27mm`.
- **Stand-in bodies** for parts on stock lands: X703 `Crystal_SMD_Black_4.2x11.0mm_OnHC49-SD` (a black two-terminal part,
  unmarked but for a round dimple toward the board's -y; the photo's pads sit about 9.6 mm apart against the land's 8.5);
  C118 / C119 / C125 `CP_Moulded_Black_10-16v_OnEIA-7343-31` (black moulded, '10 16v', a light band at the pad-1 end);
  L106 / L107 `L_Moulded_Black_4.8x3.0mm_4R7N_OnL2010` ('4R7N'); L105 `L_Moulded_Brown_4.4x3.0mm_OnL1812` (unmarked);
  FL3 `Filter_EMI_3Pin_Tube_Brown_SP21` on tbd's `Filter_EMI_3Pin_SMD_P2.50mm_SP21` (a brown tube 9.4 x 2.9 mm, longer
  and thinner than the main board's leaning discs; terminals not seen). Types not identified.

### GU-2825-3 rear card (Denon, A build), 2026-12-06

Measured on a third-party photo of the card (the ConsoleMods wiki's, whole component side, ~15.3 px/mm), which stays in
the TechDocs research tools and is used only to read markings, layouts and lands; it is not in this repository. The
card's survey frame: 36.95 x 243.28 mm, origin at the top-left corner, the jacks and D-subs along the right edge.

- **CN12B**: `PinSocket_2x19_P2.00mm_Vertical_AB` with `PinSocket_2x19_P2.00mm_Vertical_Brown`. A brown top-entry socket,
  19 openings a row at 2.0 mm, rows A (right) and B (left) with A1 / B1 / A19 / B19 printed at the ends as the land's
  pads are numbered. Housing 40.2 x 5.0 mm with the parallax of its top taken out (about 4.6 mm up), 4.6 mm tall; at
  rotation 270 the A1 pad sits at the bottom right, as on the board.
- **IC67**: `SIP-22_P1.778mm`, no body. An empty row of 22 plated holes at 1.78 mm (x 12.0, y 195.5-232.9) in a 5 mm wide
  outline; every SCSI line from CN12B runs through it. At rotation 270 pin 1 is at the top. The GU-2825-1 has the same
  row in front of its CN12A.
- **CN18 / CN19**: `DSUB-25_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm` and
  `DSUB-9_Pins_..._EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm`, with bodies of the same names. The bracket feet
  end in tinned board-lock forks at x 27.2-28.2 (CN18 47.1 mm apart, CN19 about 25.5), in line with the rear pin row (the
  silkscreen's end numbers put the rows at about x 27.6 and 30.4), 9.3-9.7 mm behind the board edge; the front row is
  about 6.5 mm from it. KiCad's nearest stock land (EdgePinOffset7.70mm, MountingHolesOffset9.12mm) has its holes
  between the rows, which puts the edge 1.2 mm too far out when the pins fit. Pin grid (2.77 x 2.84), lock spacing
  (47.04 / 24.99), flange and shell are standard; the bodies' height and depth are ESTIMATED. At rotation 90: CN18 pin 1
  at (27.6, 63.0), CN19 pin 1 at (27.6, 27.0).
- **CN707 / CN708**: tbd's `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` holds: the foot-plate rivets read 46.4 and
  46.8 mm apart (46.5 on the land), the silkscreen's 1 / 2 / 26 / 27 and 24 / 25 / 49 / 50 match its numbering at
  rotation 270, and the upper contacts, seen through the open top, bend down at about x 28.4 and 30.3 after parallax,
  the land's two rear tail rows (28.3, 30.2). The body differs from 3M's, so it gets its own:
  `Connector_HalfPitch50_RA_OpenTop_OnMDR102-50`, flat metal foot plates 6.8 x 9.6 mm riveted at the holes, raised shell
  sides, a black insulator open over its rear showing the 25 upper contacts (long and short in turn, 1.27 mm), the
  flange at the board edge 6.8 mm ahead of the rivets (3M's sits at 8.6) and a D shroud beyond. Heights ESTIMATED.
- **Bodies on stock lands**: IC66 `SOIC-16_3.9x9.9mm_MAX202CSE_DateUnread` ('MAX202' / 'CSE', reading top to bottom on
  the board; the date code is not resolved, so it is left off; the board's pads are longer than the stock land's);
  D1 / D2 `D_SMA_B72` (black, 'B72', a grey cathode band at pad 1); F101 / F102 `Fuse_SMD_White_6.3x2.5mm_OnFuse_2920`
  (a white 2410-class fuse with end caps; the board's pads are 3.7 x 2.4 mm about 7.2 mm apart, the stock 2920 land
  is close; its two-line print not read); RA60 / RA61 `R_Array_SIP11_Standing_Black` (black, standing about 6 mm, the
  stock land's outline; 11 pins at 2.54 mm fit the 27.5 mm outline and a dual terminator's 9 lines and 2 commons). IC52
  / IC64 keep the plain body of tbd's `SOP-14_5.3x10.3mm_P1.27mm` (tops blank in this photo).

### GU-2826-1 video card (Denon, A build), 2026-12-06

Measured on a third-party photo of the card (the ConsoleMods wiki's, whole component side, taken at an angle, ~14-18
px/mm), which stays in the TechDocs research tools and is used only to read markings, layouts and lands; it is not in
this repository. The card's survey frame: 40.01 x 195.46 mm, origin at the top-left corner, the jacks along the left
edge. The camera sat about 162 mm above board point (-12.7, 91.5), so anything raised reads displaced away from that
point by (P - (-12.7, 91.5)) * h / (162 - h); the positions below have that taken out.

- **CN921A / B, CN923A-D**: `RCA_Jack_Single_Horizontal_SideLug` with `RCA_Jack_Single_Horizontal_SideLug_Black`. At
  board level each jack shows its centre-contact hole in a small silkscreen box 13.2 mm behind the board edge (pin 1),
  and a tinned ground-lug blade (1.9 mm long, along the jack) 16.2 mm behind the edge and 6.85 mm to the side, toward
  +y on the board (pin 2, a slot). The jacks are **14.0 mm apart** (centres y 47.16, 61.23 and 100.98, 115.03, 129.12,
  143.01, ±0.3): the bright contact tails, which read 15.0 mm apart, are about 6.7 mm up and spread by the parallax. The
  housing (11.2 wide below, 8.4 above, 12.3 mm tall, 10.3 deep behind a nickel front plate at the board edge) with a
  cream contact spring in a window on top, the Ø8.3 barrel on an axis 6.5 mm up, and a low rail down the lug side are
  from the photo, heights ESTIMATED. No other pin is visible; the front plate may have legs under the housing. At
  rotation 90: pin 1 at (13.2, y centre).
- **CN922**: `MiniDIN-4_Horizontal_RearTab` with `MiniDIN-4_Horizontal_RearTab_Black`. The part's only visible board
  feature is a tinned L at the back: a 4.3 mm tab across the axis 13.0-14.3 mm behind the edge, with an arm back to 17.0
  mm on its upper side (board y 165.2-166.3). The MD-40SM's earth tab sits 4.7 mm behind the face instead, so this land
  puts a 4.0 x 0.9 mm slot and a 1.1 x 2.7 mm copper arm there. Pins 1-4 and the two shield legs are hidden under the
  body and kept from the MD-40SM (ASSUMED). The body is the MD-40SM's size with its top black, as the photo shows, and a
  tinned shield on the sides and the back. At rotation 90: pin 1 at (8.5, 170.55), axis y 167.3, face at the board edge.
- **CN920**: `DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset5.12mm_Housed_MountingHolesOffset7.96mm`, with a body of
  the same name. The board-lock forks at (7.99, 6.18) / (7.93, 31.21) are 25.03 mm apart and 7.96 mm from the board
  edge, 1.4 mm closer than on the GU-2825-3's D-subs. Pins are hidden under the housing; the rows are put in line with
  the locks as on the GU-2825-3 (ASSUMED), so the front row is 5.12 mm from the edge. At rotation 270: pin 1 at
  (7.96, 24.24).
- **LF901 / LF902**: `Filter_4Pin_Block_P5.00x3.50mm` with `Filter_4Pin_Block_Brown_7.0x5.2mm`. Brown blocks about 7.0 x
  5.2 mm; the +y row shows two lead fillets 5.0 mm apart (x 23.5 / 28.5); the other row is under the body, with two
  bright wire ends above it, and is ESTIMATED 3.5 mm away. EMI filter or common-mode choke: not identified, pin numbers
  not seen. At rotation 0: LF902 pin 1 at (23.5, 184.7), LF901 pin 1 at (23.7, 190.7).
- **IC901**: `Outline_Silk_3.3x8.0mm_NoPads`, silkscreen and fab outline only, a notch at the top end, origin at the
  centre (19.45, 82.5); nothing fitted and no land on the component side.
- **Bodies on stock lands**: the red-brown dipped film capacitors lie bent over along +x from pad 1, the body's centre
  3.35 mm along: `C_Film_Dipped_RedBrown_BentFlat_OnC_Rect_P5.00mm` (0.5 mm toward -y; C912, C910) and
  `C_Film_Dipped_RedBrown_BentFlat_Lean_OnC_Rect_P5.00mm` (1.8 mm toward -y; C916, C90X, C9X2), on stock
  `C_Rect_L7.0mm_W3.5mm_P5.00mm`. C9X1 is tipped the other way, off the left of its `C_Disc_D5.0mm_W2.5mm_P2.50mm` land:
  `C_Dipped_RedBrown_BentFlat_OnC_Disc_P2.50mm`. The wire links take `Jumper_Wire_Bare_OnR_Axial_P5.08mm`, `P7.62mm`,
  `P10.16mm`, `P12.70mm`, `P15.24mm` and `P20.32mm` on the stock axial land of that pitch: a bare tinned wire 0.6 mm
  above the board.

### GU-2831-1 mixing board (Denon, A build), 2026-12-06

Measured on two third-party photos of the board (the ConsoleMods wiki's: the whole component side, angled, ~14-15 px/mm,
and a close-up in the unit), which stay in the TechDocs research tools and are used only to read markings, layouts and
lands; they are not in this repository. The board's survey frame: 53.03 x 246.91 mm, origin at the top-left corner, the
jacks along the right edge. The camera sat about 204 mm above board point (-29.2, 128.6); raised features read
displaced away from it, and the figures below have that taken out.

- **IC1X, Toshiba TC9273F-004**: stock `SOP-28_8.4x18.16mm_P1.27mm` holds. Its pads, 11.1 mm apart and 2.3 mm long,
  span 13.4 mm, as the soldered pads read in the photo (13.5), and take the SOP28-P-450-1.27's 11.8 mm over the leads
  and 1.0 mm feet (Toshiba data sheet, 1998-05-15). Body `SOP-28_8.4x18.16mm_TC9273F-004_LotUnread`: 18.5 x 8.8 x 2.4 mm
  on 0.1 as the data sheet, marked 'TOSHIBA' / 'TC9273F-004' / 'JAPAN' where the photo shows the three lines (the T and
  the 7 of the type are faint; the identification fills them), the lot after 'JAPAN' left off.
- **IC1, IC2, IC7, IC10, ICX1, ICX2**: their lead rows read 7.3-7.7 mm apart, the 5.3 mm (208 mil) EIAJ SOP-8: stock
  `SOIC-8_5.3x5.3mm_P1.27mm` with its stock model; no marking legible.
- **JK001 / JK004 / JK005 / JKX1 / JKX2**: `RCA_Jack_2x1_Stacked_Horizontal_Black_18.0x13.5mm` with a body of the same name.
  Black housings 18.0 mm wide and 13.5 deep from the board edge (the rear base at x ~39.5, the silkscreen at 38.8),
  about 27.5 mm tall (the rear face projects 11 mm in the photo), with tinned lugs bent down the rear face in two
  columns about 6 mm apart. Their board pins are hidden; Same Sky RCJ-22's pattern is kept (ASSUMED), so the land
  replaces only the outline and the body. At rotation 270 with the face at the board edge: pin 1 at (46.03, housing
  centre y).
- **JK00X**, the green key-control jack: the photo shows a black body on the board and a green front housing and
  bezel at the edge; its pins are hidden. Body `Jack_3.5mm_Green_OnSTX-3120-3B` on the Kycon land, sizes ESTIMATED.
- **VR3 / VRX1 / VRX2**: blue-grey cases about 14.5 mm wide, 12.5 mm tall and 6-7 mm deep with a Ø6 slotted shaft
  reaching about 8 mm past the edge; pins hidden. Body `Potentiometer_BlueGrey_SlottedShaft_OnRK09K` on the stock RK09K
  land (front face at the land's x -3.4); at rotation 180 the land's origin at x 41.8 puts that face at 45.2, as in the
  photo.
- **SWX1**: a blue piano DIP switch, eight cream levers at 2.54 mm on the face toward the board edge, body about 8.4 mm
  tall. The stock piano land draws its levers at -X, so it goes at rotation 180 for them to face the edge. Body
  `SW_DIP_SPSTx08_Piano_Blue`.
- **CN105B**: JST PH class. Its three openings read 2.0 mm apart after parallax, and the housing's top face is 7.9 mm long
  (8.0 for a B3B-PH-K); the extra 1.75 mm that made it look XH-length is its end wall, which the camera sees.
- **LF001 / LF002, D1 / D2, TR5**: not resolvable in these photos (LF001 / LF002 are under C182's can, D1 / D2 are
  standing parts with bent leads, dark bodies, type unread, TR5 is in a jack's shadow); the stand-ins stay.
- **The GU-2825-3's IC64**: Hitachi HD74HC14FP, '(Hitachi emblem) 4F2T / HC14', readable on this board's in-situ photo
  where the GU-2825-3 lies over it with 'C64' beside the chip. Body `SOP-14_5.3x10.3mm_HD74HC14FP_4F2T`, laid out as the
  HC08 of the same family.

### GU-2821-2 front-plate board (Denon, A build), 2026-12-06

Measured on one third-party photo of the board (the ConsoleMods wiki's, the component side, angled, ~15 px/mm), which
stays in the TechDocs research tools and is used only to read markings, layouts and lands; it is not in this repository.
The board's survey frame: 49.63 x 190.09 mm, origin at the top-left corner. The camera sat about 184 mm above board
point (-19.9, 96.0); the figures below have its parallax taken out.

- **RL301, NEC EA2-12**: `Relay_DPDT_NEC_EA2` from NEC TOKIN's EA2 data sheet (0141EMDD03VOL01E, August 2002): 10 pins,
  1-5 and 10-6, on a 2.54 mm grid in two rows 7.62 mm apart, Ø0.8 mm holes; body 14.2 x 9.2 x 5.4 mm max; non-latching
  coil on 1 (+) / 10 (-), contacts on 2-4 / 7-9, 5 / 6 for the latching types; the index bar at the pin 1 / 10 end.
  KiCad's Kemet EC2 land (the successor, rows 5.08 mm apart) does not fit. Body `Relay_DPDT_NEC_EA2-12_Orange`: orange
  as in the photo, the bar and 'EA2-12' / 'NEC' / 'JAPAN' laid out as the data sheet's marking drawing, the date code
  unread and left off. On the board the marking reads upside down with the bar at the right (+x) end, so pin 1 is at the
  right: rotation 270, pin 1 at (23.03, 167.24), the pin field centred on the measured body (17.95, 171.05).
- **LF011 and its twin (LF01X)**: `Filter_Adjustable_3x_Block_8.4x26.2mm_P8.40mm` with
  `Filter_Adjustable_3x_Block_Green_8.4x26.2x12mm`. One green moulded body each, 8.4 x 26.2 mm at board level and about
  12 mm tall, with three Ø6.5 mm matte dark-grey adjusters flush in round wells at 8.4 mm pitch, each with a short slot,
  the slots set at different angles. Read as 3-section adjustable-core LC filters (variable inductors), INFERRED:
  Denon labels it 'LF' while its pots are 'VR' (VR3 on the GU-2831-1), the adjusters look like sintered ferrite rather
  than moulded plastic, the differing slot angles mark individually set adjusters, and no wire entries show on the
  visible faces (not terminal blocks). 3-gang trimmers are not excluded. Pins are hidden: two per section on rows 5.0 mm
  apart are ASSUMED. At rotation 0: LF011 centred at (23.95, 146.6), the twin at (36.4, 146.6).
- **The seven SOP-8s**: the 5.3 mm EIAJ body, on stock `SOIC-8_5.3x5.3mm_P1.27mm` with its stock model; markings not
  legible.
- **Headers**: the families hold against the photo once its parallax and the visible end walls are taken out. The orange
  7-pin's top is 15.5 mm long (PH 7 is 16.0, XH 19.9). The black 3-pin above it has 2.5 mm pitch (XH), the next black
  3-pin 2.0 mm (PH), the black 5-pin 2.5 mm (XH). CN107A is XH 5 (2.61 apparent for 2.5). CN105A is PH 3 (2.0 mm, a 7.7
  mm top; the GU-2831-1's CN105B it mates with is PH too). CN419 is a 2.0 mm 3-pin (PH).

### GU-2831-3 front volume board (Denon, A build), 2026-12-06

Measured on one third-party photo of the board (the ConsoleMods wiki's, the component side, nearly square-on, ~15.5
px/mm), which stays in the TechDocs research tools and is used only to read markings, layouts and lands; it is not in
this repository. The board's survey frame: 248.60 x 70.15 mm (stepped), origin at the top-left corner, the front
controls along the bottom edge. The camera sat about 186 mm above board point (123.0, 46.7); raised parts read
displaced away from it, and the figures below have that taken out. The pins of the front parts are hidden under them,
so these are bodies on the stand-in lands.

- **VRX1-VRX4 ('103B' front pots)**: `Potentiometer_Teal_103B_DShaft_OnRK09K` on the stock RK09K land (rotation 90, the
  shaft toward the front edge). Teal case 10 mm wide, about 9 mm tall (its +x face projects 4.6 mm in the photo), '103B'
  on top reading as on the board, a bushing and a flatted metal shaft through the cream bracket.
- **VR7-VR12 (knurled trimmers)**: `Potentiometer_Blue_103B_KnurledShaft_Framed_OnRK09K`: blue case about 12 mm wide
  in a tinned bent-metal frame, '103B' on top (the second line, '44?', not read), a black knurled shaft through the
  metal bracket. Same land and rotation.
- **SWX1 (マイク3 エコー)**: `SW_Push_Latching_CreamBlue_Spring_OnPVA1`, built for the stock C&K PVA1 land as the survey
  places it (pad-bbox centre (5.0, 45.0), rotation 90): the cream housing (board x -3..10, y 31-50) overhanging the left
  edge, the blue front part (y 49.5-56), a black coil spring (y 56-66) round the plunger reaching y 75. Heights
  ESTIMATED.
- **S005 (演奏モード)**: the stock EG1224 land holds. Its 13.8 x 6.5 mm body against the photo's 14.2 x 7.7 metal case
  and its 4 mm pin pitch fit the case's end tabs. Body `SW_Slide_Metal_TwoHoles_OnEG1224`: the tinned case with the two
  round holes in its top and a black lever 2.7 mm wide, where the stock model has a 5 mm one.
- **LF008 and its twin**: orange-brown dipped parts lying along y, 7.0 mm long with a waist, each filling a 3 x 8.5 mm
  silkscreen box: dipped ferrite beads / EMI inductors INFERRED. The stock 7.62 mm axial land holds; body
  `Bead_Dipped_OrangeBrown_L7.0mm_OnR_Axial_P7.62mm`.
- **TRX1**: SOT-23 holds (two pads on one side, one on the other, body about 1.6 x 2.7 mm); type not read.
- **The seven SOP-8s**: lead rows 7.1 mm apart, the 5.3 mm EIAJ body: stock `SOIC-8_5.3x5.3mm_P1.27mm` with its model.
- **Headers**: the families hold once parallax and the visible end walls are taken out. CN107B is XH 5 (2.45 after
  parallax, top 14.6 mm; XH 14.9) and CN104A XH 5 (2.5). CN402 is PH 4 (2.03, top 9.6 mm; PH 10.0), CNX2 PH 3 (2.0, top
  8.1 mm) and CNX1 PH 4 (its top is 9.9 mm; the pitch reads loosely at 2.15). CNX3 is PH 3: its 9.4 mm apparent length
  includes 1.7 mm of the +x end wall the camera sees, leaving a 7.5-7.7 mm top (PH 8.0, XH 9.9). CNX4 is XH 8 (2.48).

### Yamaha XR650 DC-DC module (A build), 2026-12-06

Measured on one third-party photo of the module (the ConsoleMods wiki's, hand-held, soft, the loom plugged in), which
stays in the TechDocs research tools and is used only to read markings, layouts and lands; it is not in this
repository. The module's survey frame: 23.31 x 53.41 mm (scale +/-5 %), origin at the top-left corner, the headers at
the top. The camera sat only about 70 mm above board point (12, 19.5), so raised parts read noticeably larger and
displaced.

- **U1, Yamaha PCD-2012 'DC-DC CONVERTER'**: no data sheet found; its pins are hidden. Body
  `Converter_DCDC_Yamaha_PCD-2012_OnTHN30` for the stock TRACO THN30 land the survey uses (rotation 270, centred on its
  pad field): a black can 21.9 x 22.1 mm with a grey top panel inset 1.1 mm, its corner by 'YAMAHA' chamfered (the
  top-right corner on the board), the orange label 'PCD-2012' and the printed 'YAMAHA' / 'DC-DC CONVERTER' / 'MADE IN
  JAPAN' laid out as the photo shows them. Its height is ESTIMATED at 8.5 mm: no side face is visible, and the 70 mm
  camera distance couples height and size too closely to measure it. The six pins are the land's, ASSUMED.
- **L1, '•151' (150 uH)**: a round black drum (Sumida CD54 class), not the SRN6045TA's square body. KiCad's
  `L_Bourns_SDR0604` is a round 5.8 mm drum land (pads at +/-1.95) and fits better; it ships no model, so
  `L_Drum_Black_D5.6mm_151_OnSDR0604` goes with it ('•151' on top, reading as in the photo at rotation 0). The
  terminals are hidden.
- **CN1 / CN2**: JST XH holds. The plug top reads about 5.0 pitches long, which fits an XH plug (XHP-n is about
  2.5n - 0.1 mm, 12.4 for 5). The header base's 2.4 mm from the outer pin to the end is XH's 2.45. Molex KK and JST EH
  headers end about 1.27 mm past the outer pin.
- **Q1**: a flat body filling a 5.27 x 2.39 mm silk box, no leads visible (they would sit under the brick's edge): the
  stock SOT-89-3 land and model hold as the stand-in.
- **MiniMELF parts**, colours as the photo: D1 / D3 / DX1 `D_MiniMELF_Black` (grey cathode band at pad 1), D4
  `D_MiniMELF_Glass` (clear glass, copper-coloured element, black band), R1 / R2 `R_MiniMELF_Tan` on the
  `R_MiniMELF_MMA-0204` land. The bands were not read; the models put them at pad 1.

### Retrofit bodies (GU-2831-1, GU-2825-1), 2026-12-06

- **GU-2831-1 JWX1**: `Jumper_Wire_Insulated_Loop_Black_OnR_Axial_P5.08mm` on the stock P5.08 axial land (the pads read
  4.5 mm apart): a Ø1.0 black insulated wire arched about 3.4 mm high, tinned ends down the holes. The photo is soft
  there: the dark loop is the clearest reading, but a light arc beside it could also be the wire.
- **GU-2831-1 W1 / W2 / W3**: no body. The pads are bare, solder-filled, in the whole-board photo (the harness was cut
  off). The close-up in the unit shows the orange / black / red harness soldered there, but not which wire goes on
  which pad, and the wires belong to the cable, not the board.
- **GU-2825-1 C1X8**: `CP_Blue_D5.0x11mm_LyingFlat_OnCP_Radial_D5.0mm_P2.50mm` on the stock D5 P2.50 land: a blue D5 x
  11 can bent over flat toward the board's left edge (model +Y at the survey's rotation 90), its axis 0.9 mm to the -X
  side of pad 1 (2.2 mm off the pads' centre, as the photo shows), a grey vent end and minus stripe, the leads bent
  from its bottom into the pads.

### 838-10834 CD daughterboard, power unit and 'Saturn PSU' (A build, Gorefestor's photos), 2026-12-06

Read on third-party 800 px photos (Gorefestor's tear-down), which stay in the TechDocs research tools and are used only
to read layouts and sizes; they are not in this repository. The photos are soft (5-15 px/mm), so these are simple bodies:
sizes as measured, details left out, and most of them on the stand-in lands of the boards' surveys.

- **838-10834 CNX1** (the drive slot): `Sega_Slot_2x50_P1.00mm_Black_Bracket` for tbd's CN11 slot land: a black 6 x 52 x 6
  mm housing with a slot and the contact rows, and the raised metal bracket at the board's right end (rotation 90). The
  bracket's top reads at x 54-62, y -3 to 5.6 on the photo and casts a shadow toward +y; with the camera's parallax
  undone (about +2.5 / -3.2 mm at 6 mm up) it is drawn as a plate 6.4 mm up over x 54-59.5, y 0-8.5 on a front lip
  and an end wall.
- **838-10834 CNX3** (bottom-side plug into the 837-11135's CN4): `Samtec_ERF8-050_Plug_Plain_Black`, a plain black 2 x 50
  0.8 mm housing 45 x 5.8 x 4.2 mm (half the ~8.3 mm stack) for the stock ERF8-050 land; KiCad ships no EdgeRate model.
- **838-10834 IC101**: `QFP-112_20x20mm_Hitachi_FP-112_RoundLogo`, the FP-112 body with a round (two-ring) logo and no
  text: the photo shows three faint text lines and a ring about 2.6 mm across, 5.75 mm right of and 0.95 mm below the
  body centre at the survey's rotation 270. That is left of the text in the package's upright frame (pin 1 lower left),
  where Hitachi puts its emblem, so the marking reads upside down on the board.
- **838-10834 ICX2**: not identified. A light-grey, matte square about 5 mm across turned 45 degrees, with a dark edge
  along its lower-left side and a row of tinned pads just below it that may be its own or a neighbour's; no marking and
  no leads seen on the other sides. At this resolution it fits a small IC turned 45 degrees as well as a label or glue
  patch. No body drawn.
- **Power unit RL901**: `Relay_Black_10.6x25x14.7mm_OnG2RL-1`, the black box with its round top mark (a light ring with
  two dots), centred on the G2RL-1 stand-in's pads.
- **Power unit VZX1**: `Varistor_Olive_D18mm_Bent_OnRV_Disc_P7.5mm`, an olive Ø18 disc tipped 50 degrees out over the
  board's left edge (seen nearly edge-on), as the survey turns the land (rotation 90).
- **Power unit VH headers**: the stock VH model has no housing colour to change, so tbd's VH body now takes the fitted
  positions: `JST_VH_B5P-VH_1x05_P3.96mm_Vertical_Black_Pins135` (CN902), `JST_VH_B2P3-VH_1x02_P7.92mm_Vertical_Black` /
  `_White` (CNX1 / CN901, and the PSU's CN1), `JST_VH_B4P-VH_1x04_P3.96mm_Vertical_White_Pins14` (CNX2).
- **Power unit pitch question** (CN901, CNX1, CNX2 reading 2-3.5 % short of 3.96): open. The pin spacings read 7.63 and
  7.66 mm (VH 7.92; a 3.81 mm pitch gives 7.62) and 11.62 (VH 11.88; 3.81 gives 11.43). Barrel distortion does not
  explain it: CNX4 sits further from the image centre and measures true. Parallax does not either, as it only
  lengthens what stands above the board. The housings say less: CN901's is about 11.7 mm against VH 3's 11.82, CNX2's
  about 15.15 against VH 4's 15.78. The VH stand-ins stay; a 3.81 mm family is not ruled out.
- **Power unit CNX3**: `Connector_2Pin_Flanged_Black_OnB2P3-VH`, a black 17 x 7 x 8 mm housing with raised end flanges
  and two square contacts 7.22 mm apart (family not identified), on the B2P3-VH stand-in.
- **Power unit CNX11**: not resolvable: the area is dark and soft on the photo, and nothing in it tells a side-entry
  header from a heatsink. The XH side-entry stand-in stays; no body drawn.
- **Power unit capacitors and resistors**: `C_Dipped_Orange_Flat_OnC_Disc_P5.00mm` (C947, C948, CX1: a 6.5 x 2.6 mm oval
  lying flat), `C_Disc_Orange_BentOver_OnC_Disc_P5.00mm` (CX2, CX3: a Ø7.5 disc tipped 60 degrees toward the land's +y),
  `R_Axial_Upright_Tan_GreenSleeve_OnP2.54mm` (RX1, RX2: a tan body standing on pad 1, its top lead in a green sleeve).
  QX1 keeps the stock TO-220 horizontal body.
- **Saturn PSU LFX1**: `Choke_SplitBobbin_Yellow_OnBourns_8100`, a vertical split-bobbin choke (black base 9 x 8, yellow
  bobbin with three flanges and two copper windings, ~20 mm tall) centred on the Bourns 8100 stand-in's pads.
- **Saturn PSU TX1**: `Transformer_YellowTape_22.5x17.5mm_OnWuerth_750343373`, a black frame 22.5 x 17.5 x 12 mm open on
  top over the yellow-taped winding, centred on the Wuerth stand-in's pads (no offset needed).
- **Saturn PSU HS1 / HS2**: `Heatsink_Bent_L_Small_OnAAVID_573300D00010G` (an 11.5 mm front plate and an 18 mm wall, 20 mm
  tall) and `Heatsink_Bent_Z_Plate_OnStonecold_HS-132` (front plate 17.9, left wall 33.2 and back wall 38.6 mm, 20 mm
  tall, with the lanced tab), each built for the survey's placement of its stand-in land (HS1 (40.3, 25.0) rotation 90,
  HS2 (101.0, 4.5) rotation 0).
- **Saturn PSU CX6**: `C_Disc_Blue_Flat_OnC_Disc_P5.00mm`, a blue Ø8 disc lying flat over its land.

### GU-2902-1 display unit (Denon, B build), 2026-12-06

Read on one third-party video frame of the board (1920 px, nearly square-on, ~5.7 px/mm), which stays in the TechDocs
research tools and is used only to read layouts, sizes and colours; it is not in this repository. Positions are the
board survey's, with the frame's parallax undone by its camera fit. The tact switches use `SW_Push_6x6mm_2pin_P5.08mm`
as it is.

- **LD483-LD494, light bars**: `LED_LightBar_21.3x6.2x5mm_Green_OnRect7.62x4.55`, `_Red_` and `_PaleGreen_` for the
  stock `LED_Rectangular_W7.62mm_H4.55mm_P5.08mm_R3` stand-in, centred on its pad field: a cream housing 21.3 x 6.2 x 5
  mm with a 0.5 mm rim round the coloured diffuser face. The leads are hidden in the frame, so they are drawn at the
  stand-in's four pads. The four pale bars (LD491-LD494) sit end to end.
- **LD401 / LD402, 7-segment display**: `Display_7Seg_3Digit_0.56in_37.8x19x8mm_Red_OnCA56-12` for the stock `CA56-12EWA`
  land as the survey turns it (rotation 90, pins 1-6 along the bottom). It is a 3-digit 0.56-inch module 37.8 x 19 x 8
  mm, the Kingbright BA56-12 / BC56-12 size class. The face is dark, with segments slanted 10 degrees (pale red, drawn unlit) and a
  point after each digit at 12.7 mm pitch, centred on the pad field. The stock land's own outline is the 4-digit
  module's (50.4 mm) and overlaps the neighbour.
- **Meter LED holder**: `Denon_GU-2902-1_Meter_LED_Holder_3x11`, a footprint with no pads and its origin at the holder's
  centre (board (258.5, 25.8) in the survey). The body is a black moulding with three raised rows of 11 round windows
  (Ø5.4) split by two grooves, with the 33 LED domes in the windows as the frame shows them: the tempo and key rows red
  with the 6th green, the mic-echo row all green. The meter LEDs keep their own lands; their bodies would sit hidden
  inside, so they are best left without a model. The left end and both long sides are read in the frame. The right
  end is outside the frame, so the holder is drawn 0.75 mm past the last windows' rims, which puts it 0.5 mm inside the
  board edge: 67.4 mm long in all. Fixing pegs are not seen, so none are drawn.

### Sega Saturn controller socket (SP21 SKC-1000 pad-port board), 2026-12-07

Read on third-party photos of the SKC-1000's front pad-port board, which stay in the TechDocs research tools and are
used only to read sizes and layout; they are not in this repository. The photos are low resolution (about 1.5-4 px/mm),
so the land is built from rounded readings and design choices, as below.

- **Land:** `Sega_Saturn_Controller_Socket_1x09_P2.00mm_Horizontal`. Pin 1 is at the origin, pins 1-9 run along +X,
  and the mouth faces +Y.
  - **Pitch 2.0 mm:** the nine contacts in each mouth read 2.05 mm apart, rounded to the grid.
  - **Shield tabs:** two tabs `SH` sit 2.0 mm beyond the end pins, from a tab joint seen 2.1 mm past pin 9 on the
    solder side. Both are numbered `SH`, so a single symbol pin can tie them to ground.
  - **Board edge:** a Dwgs.User line 8.0 mm ahead of the pins, from readings of 7.8-8.4.
  - **Chosen here:** drills and pads, Ø1.0 / 1.6 for the pins and Ø1.5 / 2.2 for the tabs.
  - **Cross-check:** the result agrees with the Saturn console's own controller-port land as recorded by the open VA0.5
    reproduction. That land was used as a cross-check only; nothing is copied from it.
- **Body:** a black right-angle moulding 10 mm tall. It runs from 3 mm behind the pins to its face 16 mm ahead of them,
  8 mm past the board edge as fitted.
  - Each mouth is a 23.2 x 8.0 mm opening with chamfered lower corners and a gold-coloured shield rim.
  - A black tongue inside carries nine contacts on top.
  - Mouth size and shape come from the square-on photo of the open flap, scaled by the volume board's trimmer pitch.
- **The pair:** on the SKC-1000 both sockets are one moulding, so `Sega_Saturn_Controller_Socket_Pair_P45.2mm` draws
  both on the first socket's land, with the second land left without a body.
  - The 45.2 mm spacing comes from two front views (45.0-45.6) and the board's rear lead rows (45.16).
- **Tact switches SWX1-SWX3:** the stock `SW_Tactile_SPST_Angled_PTS645Vx83-2LFS` body is close enough. It has the
  same 6 x 6 tin frame, a 3.5 mm stem (the photos show about 3.3) and a stem tip 8.35 mm ahead of the pins. The photos'
  ~7 mm stem length is only good to about ±1.5 mm, so a new body could not be told apart from it.

### Hitachi JA00292 CD drive board (SP21 CD drive), 2026-12-07

Read on third-party photos of the drive's control board, which stay in the TechDocs research tools and are used only to
read sizes and layout; they are not in this repository. Two photos cover the whole board at about 6 px/mm and a few
close-ups reach about 17-20 px/mm.

- **IC502, ROHM BA6798S:** `SDIP-24_W15.24mm_P1.778mm_ROHM_SDIP-M24` with the body `SDIP-M24_ROHM_BA6798S`.
  - **Package:** from the ROHM data sheet. There are 2 x 12 leads at 1.778 mm, 13.8 mm apart at the shoulders and
    splayed 0-15 degrees. The body is 23.8 x 12.0 mm and 5.3 mm tall, with the fin's R1.8 notches 18.8 mm apart.
  - **Land:** rows 15.24 mm apart; the board's joints read 14.9 ± 0.4. Two 4.2 mm holes with 5.6 mm rings sit under
    the notches, as on the board. They are unnumbered pads, so a board that already has them as holes should drop
    its own.
  - **Body:** the top is the grey fin with its notches, inset 0.75 mm from the black body's long sides. The marking
    'BA6798S / 436 101' is printed in dark ink. Its size and place come from the top-down photo, and the side photo
    confirms them.
- **IC601:** `QFP-56_10x10mm_P0.65mm`, 14 leads a side.
  - **Land:** the close-up reads the lead span as the 52-lead MO-112 PQFP's (13.2 mm), so the footprint is KiCad's
    `MO112AC1_PQFP-52_10x10mm_P0.65mm` land (pads 1.75 x 0.4 at ±6.475) with one more lead a side.
  - **Body:** plain, with the round pin-1 dimple where the close-up shows it. The 2.0 mm thickness is assumed.
- **IC501:** `SSOP-16_4.4x6.6mm_P0.8mm`, ROHM SSOP-A16 class.
  - **Package:** pitch, length, span (6.2 mm) and 1.61 mm maximum height are from ROHM's short-form package catalogue.
    The 4.4 mm width agrees with the photo, which also counts 8 leads a side at 0.8 mm. Pads are chosen here.
- **CNX1, the 20-way flat-cable socket:** `FFC_1x20_P1.00mm_THT_Staggered_Horizontal`.
  - **Land:** two staggered rows of ten at 2.0 mm, 1.8 mm apart. Odd pins are on the mouth side and pin 1 is at -X.
    The solder-side joints give the stagger. The rear-row pins show through comb slots in the housing in the top view.
    Pin 1's end rests on a weak '20' legend at the other end.
  - **Body:** pale grey, 24 mm long, reaching 4.6 mm ahead of the rows. The 3.0 mm height is assumed.
- **LX1, the 7 mm shielded adjustable coil:** `L_Shielded_Adjustable_7.4x7.4mm_P2.20x4.65mm`.
  - **Land:** pins 1-3 at 2.2 mm in one row, with 4 and 5 opposite the outer two 4.65 mm away, and the can's lugs `SH`
    7.1 mm apart. These are two readings of the solder-side joints, rounded. No data sheet was found, so the true
    grid may be a nominal 2.0 or 2.5 mm.
  - **Body:** a silver can 7.4 mm square with the slotted core in a round opening. The 8.0 mm height is assumed;
    parallax on the top-down photo suggests 6-13 mm.
- **Bodies for stock lands:**
  - **Trimmers R603, R609, R6X8, R508:** `Trimmer_6mm_Upright_White_23L_OnRM-063` and `..._24T_...` for the stock
    `Potentiometer_Runtron_RM-063_Horizontal` land. Each is a Ø6.6 mm white knob with a cross slot, facing out over
    the board edge, its top 7.9 mm up, on a nickel frame 6.4 mm wide. A white strip under the knob carries the body
    print. Knob size, heights and the strip come from the edge-on photo, scaled by the 7.5 mm trimmer pitch.
  - **IC703:** `QFP-64_14x14mm_Hitachi_FP-64A_RoundLogo` for the stock `PQFP-64_14x14mm_P0.8mm` land. This is Hitachi's
    FP-64A body, with heights as the FP-80A's. Only the round emblem is legible, so it is the only marking drawn,
    where the photo puts it.
  - **CP701, CP703:** `CP_Dipped_Brown_8.5x3.2mm_Flat_OnC_Disc_P5.00mm` for the stock `C_Disc_D7.5mm_W2.5mm_P5.00mm`
    land. It is a glossy brown dipped body lying along the land, with two lumps over the leads and a narrower waist,
    as the CP703 close-up shows. The solder side shows CP701's leads about 5.1 mm apart along its length.
  - **P501:** `FFC_1x16_P1.00mm_Beige_OnTE_1-84952-6`, a beige housing 23.8 x 5.0 x 2.6 mm for the stock
    `TE_1-84952-6_1x16-1MP_P1.0mm_Horizontal` land. Its depth and height are assumed.
    - **Pitch:** the pickup flex has 16 conductors between its stiffener's holes. In the close-up their pitch matches
      IC701's 0.8 mm leads at 1.0 mm (21 px against 16-18 px), not 1.25 mm, so the stock 16-way 1.0 mm land is kept.
    - **Pin order:** the board's legend at the connector's -X end reads '16' (or '18'), so the board may count from the
      other end.
- **Q501** stays on the stock SOT-89 body. Its leads span about 3.4 mm with a tab outline in the silkscreen, which
  is closer to SOT-89 than to a DPAK-class part.

### Phylon modem board (SP21 SKC-1000, rev A2A), 2026-12-07

Read on two third-party photos of the board (800 px each, about 4 px/mm), which stay in the TechDocs research tools
and are used only to read sizes, layout and markings; they are not in this repository. One photo is oblique, so the
research tools rectify it to board millimetres with a camera model fitted on the chips' lead pitches. Tall parts lean
in it, and their heights come from that lean (±1 mm). Markings are measured from each chip's top face as the
rectified photo shows it, and about 0.25 mm of blur is taken off each outline.

- **IC12, Signetics P80C32IBAA:** `PLCC-44_16.6x16.6mm_P1.27mm_LongPads` with the body
  `PLCC-44_16.6x16.6mm_Signetics_P80C32IBAA`.
  - **Land:** the stock pads' inner ends with the outer ends at ±9.45 mm. Profiles across all four lead rows put the
    bright fillets' outer edge at 9.4-9.5 mm from the centre, about 0.6 mm beyond the stock land's 8.85.
  - **Body:** the JEDEC MO-047 PLCC-44 as the WD33C93BJM body, with white print: P80C32IBAA /
    2347D149440KB / (M)(C) INTEL 1980 / (M) SIGNETICS, and a faint dimple at pin 1. The maker's emblem is left off.
- **IC4, Phylon 0202, and IC5, Phylon PHY115P-2:** `PLCC-68_24.2x24.2mm_Phylon_0202` and
  `PLCC-68_24.2x24.2mm_Phylon_PHY115P-2`, for the existing `PLCC-68_24.2x24.2mm_P1.27mm_LongPads` land.
  - **IC4:** pale grey print, a shade under the other two chips' white. It has PHYLØN over a rule, then Ø202 /
    ©1992 / 9441MTG. The last glyph reads as G at 4 px/mm, but 6 is possible. The maker's emblem is left off.
  - **IC5:** white print: PHYLØN over a rule, then PHY115P-2 / EG/AA1422-1.1 / △ 9435, the emblem again left off.
    It also has two round ejector marks, a plain one at the lower left and a faint one at the upper right (upright,
    pin 1 at the top), and a pin-1 dimple.
- **ARR1, three-electrode gas discharge arrester:** `GDT_3Electrode_D8.0mm_L13.0mm_P5.00mm_Horizontal` with the body
  `GDT_3Electrode_D8.0mm_L13.0mm_Horizontal`.
  - **Body:** Ø8.0 x 13.0 mm, lying flat. End caps 2.5 mm, white ceramic 3.2, a centre band 1.6, ceramic 3.2, end
    cap 2.5, as the photos show it.
  - **Land:** the leads are under the body, so three leads in a row at 5.0 mm, under the caps and the band, is
    INFERRED. Pin 2 is the centre electrode.
- **CN1, CN2, 6-position modular jacks:** `ModularJack_6P6C_Horizontal_P1.27mm_Staggered` with the body
  `ModularJack_6P6C_Unshielded_Grey_H13mm`.
  - **Land:** the frame and numbering of KiCad's Wayconn MJEA-660X1 land, with 1.27 mm in place of 1.02. The pin
    legends printed beside the jacks put '6' and '2' 5.1 mm apart (4 x 1.27). The pins are under the body, and no
    pegs are seen.
  - **Body:** grey, 16.0 mm wide over the front collar, 15.8 deep and 13.0 tall (the height from the lean). Behind
    the collar it steps up in three tiers, as the rear view shows. The top tier carries a six-slot comb with the
    contact wires lying in it, over its rear 2/3. The tier widths and the plug opening are ESTIMATED.
- **Bodies for stock lands:**
  - **CNX1, CNX2, 2.0 mm side-entry headers:** `Header_1x13_P2.00mm_SideEntry_Windowed_Beige_OnJST_PH_S13B` and
    `Header_1x06_P2.00mm_SideEntry_Windowed_White_OnJST_PH_S6B`, for KiCad's JST PH S-type lands.
    - **Fit:** the pins (12 x 2.0 and 5 x 2.0 mm, measured) match the JST land. The housings do not match JST PH:
      2.2 mm beyond the end pins (28.4 and 14.4 long), 8.2 deep, with the pins 0.6 mm in front of a low rear wall in
      an open channel.
    - **Top:** a window over each contact except the end ones, and a short slot in each end block.
    - **Unknowns:** the family is not identified, and the 5.0 mm height is ESTIMATED.
  - **T1, line transformer:** `Transformer_EI30_LyingFlat_CopperBand_OnCHK_EI30-2VA`, for KiCad's
    `Transformer_CHK_EI30-2VA_1xSec` land as a STAND-IN. The photos show the body, not its pins.
    - **Body:** an EI-30 core (25 x 30.3 mm) lying flat, from 3 to 13 mm up, centred on the land's pad field. The
      coil sits on the centre leg with its yellow tape 3 mm proud of the core, under a 12 mm copper foil band, with
      black bobbin cheeks at the ends of the window.
    - **ESTIMATED:** the terminal rails under the core.
  - **C1:** `C_Film_Dipped_Red_18x4.5x12.5mm_OnC_Rect_P15.00mm`, a red dipped film capacitor standing 12.5 mm tall,
    for the stock 15 mm FKS3 land.
  - **VR1:** `Varistor_Disc_DarkGreen_D10mm_W3mm_OnRV_Disc_P7.5mm`, a dark green Ø10 x 3 mm disc varistor standing
    in the plane of its leads, for the stock `RV_Disc_D12mm_W5mm_P7.5mm` land.
  - **R82:** `Bead_Dipped_Yellow_D3.6mm_Leaded_OnR_0805`, a yellow dipped bead Ø3.6 x 2.3 mm on two wire leads, for
    the stock `R_0805_2012Metric` land.
    - **Fit:** the part is hand-fitted. It is tipped back 2.6 mm off the land, as the photos place it. What the
      part is has not been read.
- **The SO chips' lands:** `SO-8_3.9-5.3mm_P1.27mm_LongPads`, `SO-14_...` and `SO-16_...`.
  - **Pattern:** the board uses one long-pad pattern for 3.9 mm and 5.3 mm bodies alike. Pads are about 3.6 mm long
    and reach 11.2-13.0 mm outside to outside over six chips (mean 12.0), so the land has 3.6 x 0.6 mm pads from 2.4
    to 6.0 mm off the centre line.
  - **Model:** KiCad's 3.9 mm SOIC. Set tbd's `SOP-14_5.3x10.3mm` per part for a 5.3 mm body.
  - **IC13:** the SO-20 wide chip keeps KiCad's SOIC-20W land, whose 11.3 mm span is within the reading (12.2 ±
    0.5).

### Labelled and marked ROM bodies (SP21), 2026-12-18

Bodies for the ROMs and EPROMs on the Sega Super Prologue 21 boards, each with its own label or lot marking. Labels are
redrawn as plain type and simple shapes from board photos; no photo or scan is used, and maker emblems are left off. The
bodies show the outside of the chips only. Each is built from a spec in `artwork/rom-bodies/`, whose `_note` says what is
uncertain. The DIP bodies use the stock DIP frames, so a socketed chip goes on its socket at z = 4.0 mm.

| Board | Part | Body in `lib/3d/` | Spec |
|---|---|---|---|
| 01-HR-SE harmony | IC3 | `CERDIP-28_W15.24mm_Window_M27C512_Label_01-HR-SE` | `harmony-01-HR-SE-ic3` |
| 01-SE sound | IC10, offset (0, -2.54, 4.0) | `CERDIP-40_W15.24mm_Window_TC574200D_Label_01-SE_Ver1.10` | `sound-01-SE-ic10-ver1.10` |
| 02-SE sound | IC1 | `SOP-44_13.2x27.8mm_D23C16026-318_R00891856` | `sound-02-SE-ic1` |
| 02-SE sound | IC2 | `SOP-44_13.2x27.8mm_D23C16026-319_R00891878` | `sound-02-SE-ic2` |
| 02-SE sound | IC3 | `SOP-44_13.2x27.8mm_D23C16026-320_R00891880` | `sound-02-SE-ic3` |
| 02-SE sound | IC4 | `SOP-44_13.2x27.8mm_D23C16026-321_R00891923` | `sound-02-SE-ic4` |
| 02-SE sound | IC11, offset built in for the DIP-42 land | `DIP-40_W15.24mm_HN62444P_R00904645_OnDIP-42` | `sound-02-SE-ic11` |
| GU-2902-2 I/O | IC451 | `CERDIP-32_W15.24mm_Window_TMS27C010A_Label_IC451-V3.8` | `io-gu2902-2-ic451-v3.8` |
| GU-2902-2 I/O | IC452 | `CERDIP-32_W15.24mm_Window_TMS27C010A_Label_IC452-V3.8` | `io-gu2902-2-ic452-v3.8` |
| GU-2824-3 I/O | IC451 | `CERDIP-32_W15.24mm_Window_TMS27C010A_Label_IC451-V3.2` | `io-gu2824-3-ic451-v3.2` |
| GU-2824-3 I/O | IC452 | `CERDIP-32_W15.24mm_Window_TMS27C010A_Label_IC452-V3.2` | `io-gu2824-3-ic452-v3.2` |
| GU-2824-3 I/O | IC453 | `DIP-28_W15.24mm_CAT28C64BP_O9516F` | `io-gu2824-3-ic453-cat28c64bp` |
| GU-2825-2 ROM card | IC69 | `SOP-44_13.2x27.8mm_MPR-17149_J1x_LotUnread` | `card-gu2825-2-ic69` |
| GU-2825-2 ROM card | IC71 | `SOP-44_13.2x27.8mm_MPR-17150_J11_LotUnread` | `card-gu2825-2-ic71` |
| GU-2825-2 ROM card | IC73 | `SOP-44_13.2x27.8mm_MPR-17151_J10_LotUnread` | `card-gu2825-2-ic73` |
| Main board, A build | BIOS | `CERDIP-42_W15.24mm_uPD27C8000D_Label_IC-OS-KARAOKE-V1.7` | `main-bios-v1.7` |
| Phylon modem | 32-pin | `CERDIP-32_W15.24mm_Window_TMS27C010A-12_Label_DSP14-4730` | `modem-phylon-dsp14-4730` |
| Phylon modem | 28-pin | `CERDIP-28_W15.24mm_Window_TI_Label_DSP14-V1.6.25` | `modem-phylon-dsp14-v1.6.25` |
| TDK modem | U9 | `DIP-32_W15.24mm_MX27C1000PC-70` | `modem-tdk-u9-mx27c1000pc` |

### Bagel related parts, 2026-12-10

- **`PT8A2514A`, Pericom toaster controller:** pins and functions from the Pericom datasheet PT0271-2 (2012-03-28), pages 2
  and 3. The DIP-8 is JEDEC MS-001 BA (page 6), so it uses KiCad's `DIP-8_W7.62mm`.
  - **Pins:** 1 ~DEFROST, 2 ~REHEAT, 3 BAGEL, 4 VCC, 5 RX, 6 OSC, 7 CX, 8 GND. RX is typed open emitter (it shorts to VCC in
    reheat) and CX open collector (it shorts to GND in defrost).
  - **Safety:** the datasheet's application circuit takes its low-voltage supply from a tap on the heater element, with no
    transformer, so the control side is at mains potential.
- **`HS-11036`, press-fit heat sink (a plain bagel):** 110 mm outside, 30 mm hole, 36 mm tall, from DS-HS-11036 rev A
  (`docs/datasheets/HS-11036.pdf`). Its thermal values are calculated, not measured.
  - **Symbols:** `HS-11036` is the part, with no pins: it is pressed on, or bonded with thermal epoxy (the datasheet's
    thermal figures are for the dry press fit). `HS-11036_Thermal` is for simulation only, with nodes T_MNT and T_A on
    `lib/spice/HS-11036.lib`; it stays off the board and the BOM.
  - **Footprint:** the origin is the 10 mm contact, so place it on the centre of the package to cool; the ring hangs over to
    -X. It has no courtyard and nothing on silk, so parts under it pass DRC: check by eye that neighbours are shorter than
    the cooled package. The model is lifted 3.68 mm, the top of a DIP; change its Z offset for other packages.
  - **Model:** `tools/build_bagel.py` (Blender) makes the coloured VRML and `artwork/bagel/HS-11036.blend`. The envelope is
    the datasheet's; the flat base, lumps, blisters and crust colours are artistic. The STEP is the smooth nominal torus.

![HS-11036](images/bagel-heatsink.png)
