# tbd-kicad

[English](README.md) | [日本語](README.ja.md) | [Français](README.fr.md) | **Español**

*Esta página es una traducción automática hecha con Claude. Si hay diferencias, prevalece la [versión en inglés](README.md).*

Aquí van a parar las piezas de KiCad de todos mis proyectos, ya sea un montaje de fin de semana con un ESP32 o la ingeniería inversa de una máquina de karaoke entera de los años 90. Averiguar estas piezas lleva mucho tiempo (y bastante cómputo), así que si compartirlas te ahorra tener que repetirlo todo, genial.

Es un cajón de sastre: placas de desarrollo, pantallas, módulos de audio, breakouts, conectores, chips antiguos de Roland, BOSS, Sega y Denon, y al menos un bagel. Buena parte viene de investigar la Sega Super Prologue 21, pero no necesitas una para que te sea útil. Muchos de los mismos chips aparecen en otros equipos, así que si estás reparando o estudiando un módulo de sonido Roland, es posible que la pieza que necesitas ya esté aquí.

Encontrarás símbolos, huellas y modelos 3D para KiCad 9, además de notas sobre de dónde salieron las dimensiones. Para unos cuantos chips personalizados sin hoja de datos pública, he incluido versiones de mejor esfuerzo. Algunas medidas vienen directamente del plano de un fabricante y otras de una foto, así que revisa las notas antes de encargar placas.

Todo se genera a partir de scripts de Python, así que corregir una medida reconstruye toda la biblioteca de forma coherente. Úsala bajo CC-BY-SA 4.0 con la KiCad library exception: los diseños que hagas con ella son tuyos, y no hace falta atribución en las placas.

![Las letras TBD en cristal tintado, llenas de piezas de la biblioteca](docs/images/tbd-kicad-letters.png)

## Primeros pasos

Necesitas KiCad 9 o posterior. Antes de empezar, abre una vez el Editor de símbolos y el Editor de huellas de KiCad para que cree sus listas de bibliotecas, y luego cierra KiCad.

**1. Descarga la biblioteca.** Ponla en un lugar donde pueda quedarse, porque KiCad lee las piezas directamente de esa carpeta:

```
git clone --depth 1 https://github.com/tbdtechpro/tbd-kicad.git
cd tbd-kicad
```

¿No tienes git? Usa el botón verde **Code** de arriba, elige **Download ZIP** y descomprímelo.

**2. Ejecuta el instalador** de tu sistema desde esa carpeta:

| Sistema | Shell | Comando |
|---|---|---|
| Linux, macOS | bash | `./install.sh` |
| Linux, macOS | zsh | `./install.zsh` |
| Windows | PowerShell | `powershell -ExecutionPolicy Bypass -File .\install.ps1` |

Encuentra KiCad y abre un pequeño indicador interactivo. Escribe `1` para instalar:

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

**3. Abre KiCad** y busca `tbd` al añadir un símbolo o una huella.

Los demás comandos del indicador:

| Comando | Qué hace |
|---|---|
| `status` | comprueba lo que está configurado |
| `update` | descarga las últimas piezas (si clonaste con git) |
| `uninstall` | quita la biblioteca de KiCad |
| `use 9.0` | elige una versión de KiCad, si tienes varias |
| `help`, `quit` | |

También puedes saltarte el indicador, por ejemplo con `./install.sh install --yes` (en PowerShell, `.\install.ps1 install -Yes`).
El instalador solo añade una variable de ruta y una fila en cada una de las dos listas de bibliotecas de KiCad, y guarda una copia de seguridad junto a cada archivo que modifica. En Linux y macOS necesita `python3` o `jq`.

Si prefieres configurarlo tú mismo, consulta [Instalación manual](#instalación-manual).

## Piezas

### Placas de desarrollo

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| PJRC Teensy 4.1 | `Teensy_4.1` | `Teensy41` | STEP + VRML en color | biblioteca de XenGi (exacta) |
| Espressif ESP32-S3-DevKitC-1 (y clones N16R8) | `ESP32-S3-DevKitC-1` | `ESP32-S3-DevKitC-1` | VRML + STEP | biblioteca de Espressif (exacta) |
| Vicharak Shrike-lite v1 r0.5 (RP2040 + Renesas ForgeFPGA SLG47910) | `Shrike-lite` | `Shrike-lite` | VRML + STEP (a partir del STEP del fabricante) | placa KiCad del fabricante, CERN OHL (exacta) |
| DFRobot Beetle RP2350 (DFR1188) | `Beetle_RP2350_DFR1188` | `Beetle_RP2350_DFR1188_THT`, `_SMD` | VRML + STEP (THT) | CAD de DFRobot (exacto) |
| Formato Waveshare RP2040-Zero | `RP2040-Zero` | `RP2040-Zero` | VRML + STEP | plano de Waveshare (pines del borde exactos, pads traseros aprox.) |
| Waveshare RP2350B-Plus-W (formato Pico 2 W, RP2350B) | `RP2350B-Plus-W` | `RP2350B-Plus-W` | VRML + STEP | plano de Waveshare + placa (pines exactos, pads traseros +/-0.3 mm) |

---

### Pantallas

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| TFT SPI ILI9341 de 2.8", 14 pines (lcdwiki MSP2806/MSP2807) | `TFT_2.8in_ILI9341_SPI_MSP2806` | igual | VRML + STEP | plano de lcdwiki (exacto) |
| OLED SH1107 128x128 de 1.5", I2C de 4 pines (HiLetgo / GME128128-01-IIC) | `OLED_1.5in_SH1107_128x128_I2C` | igual | VRML + STEP | pie de rey (PCB, agujeros, regleta, cristal) |
| OLED SSD1309 128x64 de 2.42", I2C de 5 pines (lcdwiki MC242GX) | `OLED_2.42in_SSD1309_128x64_I2C` | igual | VRML + STEP | plano de dimensiones de lcdwiki (exacto) |
| IPS redonda GC9A01 de 1.28", 7 pines | `GC9A01_Round_1.28in_7pin` | igual | VRML + STEP | regleta exacta, contorno a partir de fotos |

---

### Audio

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| DAC I2S Adafruit PCM5102 / PCM5100 (6250 / 6251) | `Adafruit_PCM510x_I2S_DAC` | igual | VRML + STEP | EagleCAD de Adafruit (exacto) |
| DAC I2S Lonely Binary TK103 PCM5102A (regleta en ángulo recto) | `TK103_PCM5102A_I2S_DAC` | `TK103_Module_RA_Header` | STEP del fabricante, ver nota | STEP del fabricante (exacto) |
| Jack estéreo de 3.5 mm Kycon STX-3120-3B (Adafruit 1699) | `AudioJack_3.5mm_STX-3120-3B` | `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal` | VRML + STEP | plano de Kycon (exacto) |
| Amplificador mono clase D de 2.5 W Adafruit PAM8302A (2130) | `Adafruit_PAM8302_Mono_Amplifier` | igual | VRML + STEP | EagleCAD de Adafruit (exacto) |
| Shield MIDI para Arduino UNO (3x DIN-5, 6N138, marcado K194725ASJH) | `MIDI_Shield_DIN5x3_6N138` | `MIDI_Shield_K194725ASJH` | VRML + STEP (a partir de `projects/midi-shield`) | patrón de regletas 6+6/8+8 del UNO (exacto), piezas a partir de fotos y pie de rey |

---

### Breakouts y módulos

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Convertidor de nivel bidireccional Adafruit TXB0104 (1875) | `Adafruit_TXB0104_Level_Shifter` | `Adafruit_TXB0104_Breakout` | VRML + STEP | EagleCAD de Adafruit (exacto) |
| Convertidor de nivel de 4 canales compatible con I2C Adafruit BSS138 (757) | `Adafruit_BSS138_4ch_Level_Shifter` | `Adafruit_BSS138_Level_Shifter` | VRML + STEP | EagleCAD de Adafruit (exacto) |
| Módulo encoder rotativo KY-040 (regleta en ángulo recto) | `KY-040_Rotary_Encoder_Module` | `KY-040_Module_RA_Header` | VRML + STEP | regleta exacta, placa a partir de fotos |
| Breakout de jack TRRS de 3.5 mm de ProtoSupplies | `TRRS_3.5mm_Jack_Breakout` | igual | VRML + STEP | tamaño de la ficha del producto, fotos |
| Módulo LED RGB WS2812 de ProtoSupplies | `WS2812_RGB_LED_Module` | igual | VRML + STEP | tamaño de la ficha del producto, fotos |
| Módulo de tarjeta MicroSD de ProtoSupplies (3.3 V, SPI) | `MicroSD_Card_Module_SPI_3V3` | igual | VRML + STEP | tamaño de la ficha del producto, fotos |
| Breakout USB-C hembra de Teansic, receptáculo de 16 pines, regleta de 6 pines | `USB-C_Breakout_16P_6pin` | igual | VRML + STEP | tamaño de la ficha del producto, fotos |

---

### Conectores e interruptores

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Zócalo DIN-5 de 180° para PCB (como el del shield MIDI) | estándar `Connector:DIN-5_180degree` | `DIN-5_180deg_PCB_Socket` | VRML + STEP (modelo CAD convertido) | separación de pines con pie de rey, lengüetas a partir de fotos |
| Receptáculo DIN-5 de 180° Same Sky (CUI) SDS-50J | estándar `Connector:DIN-5_180degree` | `DIN-5_180deg_SameSky_SDS-50J` | VRML + STEP (modelo CAD convertido) | hoja de datos SDS-J (exacta) |
| Receptáculo USB 2.0 tipo A CUI UJ2-AH-4-TH, horizontal | estándar `Connector:USB_A` | `USB_A_CUI_UJ2-AH-4-TH_Horizontal` | VRML + STEP | patrón de PCB del fabricante (exacto), altura de la carcasa nominal |
| Ferrita en terminal (bead on lead) Fair-Rite 2743001112, axial de 7.62 mm | estándar `Device:FerriteBead` | `FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm` | VRML + STEP | hoja de datos de Fair-Rite (exacta) |
| Conector banana hembra de seguridad de 4 mm Cal Test CT3151V1, PCB vertical | estándar `Connector:Conn_01x01` o `TestPoint` | `Banana_CalTest_CT3151V1_Vertical` | VRML + STEP | plano de Cal Test (exacto) |
| Jack de punta (tip jack) Johnson / Cinch 105-075x, PCB horizontal | estándar `Connector:TestPoint` | `TipJack_Johnson_105-075x_Horizontal_P10.16mm` | VRML + STEP | pines de la placa TBD100x100t, plano solo bajo petición |
| PPTC radial Bourns MF-R110 | estándar `Device:Polyfuse` | `Fuse_Bourns_MF-R110` | VRML + STEP | hoja de datos de Bourns (exacta) |
| Ferrita axial API Delevan 4211R-29 | estándar `Device:FerriteBead` | `FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm` | VRML + STEP | dimensiones de la ficha del producto |
| Bloque de terminales de tornillo Same Sky (CUI) TB001-500-04, 5 mm | estándar `Connector:Screw_Terminal_01x04` | `TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm` | VRML + STEP | hoja de datos TB001-500 (exacta) |
| Inductor de potencia radial Bourns RLB0914 (p. ej. RLB0914-100KL de 10 µH) | estándar `Device:L` | `L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914` | VRML + STEP | hoja de datos de Bourns RLB (exacta) |
| Regletas de caja con carcasa Adam Tech BHR-12-VUA / BHR-20-VUA (2x06, 2x10) | estándar `Connector_Generic:Conn_02x06_Odd_Even`, `Conn_02x10_Odd_Even` | `IDC-Header_2x06_P2.54mm_Vertical_AdamTech_BHR-12-VUA`, `..._2x10_..._BHR-20-VUA` | VRML + STEP | plano de Adam Tech (exacto); la `IDC-Header_2xNN_P2.54mm_Vertical` estándar coincide con una diferencia de 0.1 mm como máximo |
| Jack estéreo de 1/4" con conmutador Neutrik NMJ6HCD2, horizontal | estándar `Connector_Audio:AudioJack3_Switch` (o `AudioJack3`) | `Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal` | VRML + STEP | plano ST-NMJ6HCD2 de Neutrik (exacto); la huella estándar del mismo nombre coincide |
| Conector jack de alimentación DC de 2.0 mm Same Sky (CUI) PJ-102AH | estándar `Connector:Barrel_Jack_Switch` | `BarrelJack_SameSky_PJ-102AH_Horizontal` | VRML + STEP | plano de Same Sky (exacto); la `BarrelJack_CUI_PJ-102AH_Horizontal` estándar coincide, pad 1 = pin central |
| Condensador de película de PET WIMA MKS2 de 1.0 µF 63 V (MKS2C041001F00KO), 5 mm | estándar `Device:C` | `C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2` | VRML + STEP | hoja de datos de WIMA MKS 2 (exacta, 7.2 x 5.0 x 10.0 mm) |
| Microaltavoz Same Sky CMS-160925-078S-67, 16 x 9 x 2.5 mm, contactos de resorte | estándar `Device:Speaker` | `Speaker_SameSky_CMS-160925-078S` | VRML + STEP (a partir del STEP del fabricante) | hoja de datos de Same Sky (exacta) |
| Interruptor deslizante SPDT, paso de 2.5 mm con lengüetas (como el del shield MIDI) | estándar `Switch:SW_SPDT` | `SW_Slide_SPDT_P2.5mm_Lugs` | VRML + STEP | paso y lengüetas a partir de fotos |
| Pulsador táctil en miniatura de 6 x 6 mm, 2 patillas a 5.08 mm (pack de 10 de ProtoSupplies) | estándar `Switch:SW_Push` | `SW_Push_6x6mm_2pin_P5.08mm` | VRML + STEP | dimensiones de la ficha del producto |
| Regletas verticales JST XH / PH con carcasas de colores (rojo, naranja, verde, azul, negro, amarillo; las placas SP21 harmony, DSP y 01-SE), una regleta de caja IDC gris de 2x17 (02-SE CN4) y una regleta de pines roja de 2x19 y 2.0 mm (placa principal CN202) | estándar `Connector_Generic:Conn_01xNN` | estándar `Connector_JST:JST_XH_…_Vertical`, `JST_PH_…_Vertical`, `PinHeader_2x19_P2.00mm_Vertical`; asigna el modelo 3D a `${TBD_KICAD_DIR}/lib/3d/<stock name>_<Colour>.wrl` | VRML + STEP: el modelo estándar, con la carcasa recoloreada | biblioteca de KiCad (exacta) |

---

### Optoacopladores

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Fotoacoplador OPIC Sharp PC900V (entrada MIDI) | `PC900V` | estándar `Package_DIP:DIP-6_W7.62mm` | estándar | plano de Sharp (exacto) |
| Fotoacoplador Toshiba TLP2962 de 15 MBd | `TLP2962` | estándar `Package_DIP:DIP-8_W7.62mm` | estándar | plano de Toshiba (exacto) |

---

### CI de la placa harmony de la Sega Super Prologue 21 (Roland 01-HR-SE)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| DSP de audio personalizado Roland RSP2 (Ricoh RF5C332), QFP de 100 pines, de mejor esfuerzo | `RF5C332` (unidad A señales, B alimentación) | `QFP-100_14x20mm_P0.65mm_RF5C332` | cuerpo PQFP estándar | pines de las notas de servicio del Roland VS-880EX; cuerpo de 14 x 20 mm, paso de 0.65 mm inferido a partir de fotos; hoja de datos propia en `docs/datasheets/` |
| DSP de efectos personalizado Roland ESP2 (Toshiba TC170C140AF-003), QFP de 144 pines, de mejor esfuerzo | `TC170C140AF-003` (unidad A señales, B alimentación) | `QFP-144_28x28mm_P0.65mm_TC170C140AF-003` | cuerpo PQFP estándar | pines de dos planos del VS-880EX; cuerpo de 28 x 28 mm, paso de 0.65 mm inferido a partir de fotos; hoja de datos propia en `docs/datasheets/` |
| Microcontrolador Hitachi H8/3040 (HD6433040F, FP-100B) | `HD6433040F` | estándar `Package_QFP:LQFP-100_14x14mm_P0.5mm` | estándar | manual de hardware del H8/3040 (exacto); el cuerpo real tiene 2.7 mm de grosor |
| CI de reinicio Mitsubishi M51953AFP, SOP-8 8P2S-A | `M51953AFP` | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | hoja de datos de Renesas (exacta); la huella también sirve para los amplificadores operacionales NEC uPC4570G2 y Mitsubishi M5218AFP |
| DRAM de 256K x 4 Panasonic MN41C4256ASJ, SOJ-20 en 26 posiciones | `MN41C4256ASJ` | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | hoja de datos de Panasonic (exacta) |
| DAC de audio de 18 bits NEC uPD63200GS, SOP-16 300 mil | `uPD63200GS` | estándar `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` | estándar | hoja de datos de NEC (cuerpo de 5.6 mm, 0.3 mm más ancho que el contorno estándar, misma distancia entre terminales) |
| ADC de audio estéreo de 16 bits AKM AK5345-VS, SOP-28, de mejor esfuerzo | `AK5345-VS` | estándar `Package_SO:SOIC-28W_7.5x18.7mm_P1.27mm` | estándar | no existe ninguna hoja de datos del AK5345 en línea; mapa de pines tomado de su hermano de 18 bits AK5340-VS (inferido), encapsulado del catálogo de AKM |
| Triple inversor sin búfer Toshiba TC7WU04F, SOP8-P-1.27 | `TC7WU04F` | `SOP-8_3.1x5.0mm_P1.27mm` | VRML + STEP | hoja de datos de Toshiba (exacta) |
| Cuádruple NAND Toshiba TC74HC00AF, EIAJ SOP-14 de 5.3 mm | estándar `74xx:74HC00` | `SOP-14_5.3x10.3mm_P1.27mm` | VRML + STEP | hoja de datos de Toshiba (exacta) |
| Amplificadores operacionales duales NEC uPC4570G2 / Mitsubishi M5218AFP, SOP-8 de 4.4 mm | amplificador operacional dual estándar con la distribución de pines habitual, p. ej. `Amplifier_Operational:NJM4580` | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | hojas de datos de NEC y Mitsubishi (exactas) |
| Oscilador Seiko Epson SG-531P / SG-531PH montado en superficie con terminales conformados | estándar `Oscillator:SG-531` | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads` | VRML + STEP | hoja de datos de Epson (cuerpo y posiciones de los terminales exactos); alcance de los terminales a partir de una foto de la placa |
| EPROM UV ST M27C512-10F1 en FDIP28W, el DIP cerámico de 600 mil con ventana (IC3, en un zócalo) | estándar `Memory_EPROM:27C512` | estándar `Package_DIP:DIP-28_W15.24mm`, `_Socket`; cuerpo `CERDIP-28_W15.24mm_Window_M27C512` en el marco de referencia del modelo DIP-28 estándar, para apilarlo sobre el zócalo a su altura | VRML + STEP: cerámica en dos piezas, ventana de cuarzo que deja ver el chip (die) | hoja de datos de ST (FDIP28W, exacta); marcas de la tapa y disposición a partir de una foto de la placa |

---

### CI de la placa DSP de la Sega Super Prologue 21

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| DSP de efectos Roland/BOSS LSP (Fujitsu MB87837, R15239206), QFP de 80 pines, de mejor esfuerzo | `MB87837` (unidad A señales, B alimentación) | `QFP-80_14x20mm_P0.8mm_MB87837` | VRML + STEP, con las marcas como en la placa | pines de las notas de servicio del Roland SC-8820 / SC-88Pro; cuerpo de 14 x 20 mm, paso de 0.8 mm medido en una foto, altura supuesta; hoja de datos propia en `docs/datasheets/` |
| BOSS R00671467 = Hitachi H8/336 (HD6433368L07F) en FP-80A, encapsulado de mejor esfuerzo | `R00671467` (unidad A señales, B alimentación) | `QFP-80_14x14mm_P0.65mm_FP-80A_R00671467` | VRML + STEP: cuerpo FP-80A de 2.7 mm, marcado | manual de la serie H8/338 de Hitachi (pines y FP-80A exactos); hoja de datos propia en `docs/datasheets/` |
| ADC de audio estéreo de 18/16 bits Sanyo LC7886M, MFP-24 | `LC7886M` | `SOP-24_8.4x15.8mm_P1.27mm` | VRML + STEP | hoja de datos de Sanyo EN 3510A (exacta) |
| DAC de audio estéreo de 16 bits NEC uPD6376GS, SOP-16 300 mil | `uPD6376GS` | estándar `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` | estándar | hoja de datos de NEC (mismo cuerpo P16GM-50-300B que el uPD63200GS) |
| DRAM de 256K x 4 Sharp LH64256BK-70, SOJ-26/20 | `LH64256BK-70` (derivado de `MN41C4256ASJ`) | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | hoja de datos de Sharp (misma pieza y encapsulado que el MN41C4256ASJ; Sharp numera las 26 posiciones, la correspondencia está en la descripción del símbolo) |
| Seiko Epson SG-531P de 33.8688 MHz (768 x 44.1 kHz), terminales conformados | estándar `Oscillator:SG-531` | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads`; asigna el modelo 3D a `Oscillator_SG-531P_SMD_33.8688MHz.wrl` | VRML + STEP | como el modelo de 50 MHz, con otro marcado |

---

### CI de la placa del módulo de sonido de la Sega Super Prologue 21 (Roland 01-SE, núcleo SC-88)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Generador de tonos Roland XP (Fujitsu MBCS30109B, R15239239), QFP de 160 pines, de mejor esfuerzo | `MBCS30109` (unidad A señales, B alimentación) | `QFP-160_28x28mm_P0.65mm_MBCS30109` | VRML + STEP, con las marcas como en la placa | pines de las notas de servicio del Roland SC-88 y G-800; cuerpo de 28 x 28 mm inferido a partir de una foto, altura supuesta; hoja de datos propia en `docs/datasheets/` |
| Matriz de puertas (gate array) Roland (NEC uPD65622GF-138-3B9, R00349690), QFP de 80 pines, de mejor esfuerzo | `uPD65622GF-138` (unidad A señales, B alimentación) | `QFP-80_14x20mm_P0.8mm_uPD65622GF-138` | VRML + STEP, marcado | pines de las notas de servicio del SC-88; encapsulado NEC P80GF-80-3B9 (exacto); hoja de datos propia en `docs/datasheets/` |
| Microcontrolador Hitachi H8/510 (HD6415108F10, FP-112; 01-SE IC15, CPU del SC-88) | `HD6415108F` | `QFP-112_20x20mm_P0.65mm_Hitachi_FP-112` | VRML + STEP, con las marcas como en la placa | manual de hardware del H8/510 (pines y FP-112 exactos); los pads del PQFP-112 estándar terminan antes de las puntas de los terminales, por lo que se usa el patrón de pads EIAJ |
| ROM de máscara de 16 Mbit NEC uPD23C16000, SOP-44 600 mil (ROM de ondas de la 01-SE IC4/6/7/8, marcadas D23C16000JGX) | `uPD23C16000GX` | `SOP-44_13.2x27.8mm_P1.27mm` | VRML + STEP; variante para IC8 `SOP-44_13.2x27.8mm_D23C16000JGX-238` | hojas de datos del NEC uPD23C16000W / L (exactas; la versión J no está documentada, se supone la misma distribución de pines) |
| Zócalo DIP de 42 pines, 600 mil, de marco abierto (01-SE IC10, IC11, IC13) | (con la pieza) | estándar `Package_DIP:DIP-42_W15.24mm_Socket`; asigna el modelo 3D a `DIP-42_W15.24mm_Socket_Open.wrl` | VRML + STEP | modelado a partir del zócalo DIP-28 de KiCad (el modelo "zócalo" DIP-42 estándar es un cuerpo de chip) |
| EPROM UV de 4M Toshiba TC574200D-10, CERDIP-40 de 600 mil con ventana (01-SE IC10, en el zócalo de 42 pines) | ninguno (el zócalo lleva los pines del esquema; el pin N del chip va en el agujero N+1) | (en el zócalo) `CERDIP-40_W15.24mm_Window_TC574200D` como segundo modelo con desplazamiento (0, -2.54, 4) | VRML + STEP: cerámica en dos piezas, ventana de cuarzo, marcado de la tapa | plano de contorno de Toshiba WDIP40-P-600B (exacto); marcado a partir de una foto de la placa |
| SOP-20 EIAJ de 300 mil, cuerpo de 5.3 mm (01-SE IC12, el conversor D/A de audio) | (con el símbolo de la pieza) | `SOP-20_5.3x12.6mm_P1.27mm` | VRML + STEP | paso y distancia entre terminales de 8.3 mm a partir de una foto de la placa; cuerpo típico EIAJ, no medido |
| Red de 4 resistencias en chip con terminales en ala de gaviota, 8 terminales a 1.27 mm, cuerpo de 1.9 x 6.1 mm (01-SE RA1-RA6), fabricante desconocido | estándar `Device:R_Pack04` | `R_Array_GullWing_4x_1.9x6.1mm_P1.27mm` | VRML + STEP | ESTIMADO a partir de una foto de la placa |

---

### CI de la placa del módulo de sonido de la Sega Super Prologue 21 (Roland 02-SE)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Roland R00677245 'RHR-2342' = Fujitsu MB87B105PF, XP de segunda fuente (02-SE IC5), QFP de 160 pines, de mejor esfuerzo | `R00677245` (unidad A señales, B alimentación) | `QFP-160_28x28mm_P0.65mm_R00677245` | VRML + STEP, con las marcas como en la placa | distribución de pines del XP, según las notas de servicio del Roland G-800; patrón de pads como el del XP; hoja de datos propia en `docs/datasheets/` |

---

### Piezas de la unidad de E/S de la Sega Super Prologue 21 (Denon GU-2902-2)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| USART dual Fujitsu MB89371A(H) (dos canales 8251A), QFP de 48 pines | `MB89371A` | `QFP-48_12x12mm_P0.8mm_MB89371A` | VRML + STEP, con las marcas como en la placa | pines de una hoja del CI MB89371APF; encapsulado Fujitsu FPT-48P-M16 (coincide con la placa, no lo nombra ninguna fuente) |
| 2 conectores RCA apilados, en ángulo recto (CN921) | estándar `Connector:Conn_Coaxial` x2 o un conector de 3 pines | `RCA_Jack_2x1_Stacked_SameSky_RCJ-22_Horizontal` | VRML + STEP | plano de Same Sky RCJ-22 (exacto) |
| Conectores RCA de 2 x 2, en ángulo recto (CN923) | (como arriba) | `RCA_Jack_2x2_Stacked_Switchcraft_PJRAS2X2S01_Horizontal` | VRML + STEP (negro, como en la placa) | Switchcraft Bulletin 535 (exacto) |
| Mini-DIN de 4 pines (S-video), en ángulo recto, apantallado (CN922, CN924 como dos) | estándar `Connector:Mini-DIN-4` | `MiniDIN-4_SameSky_MD-40SM_Horizontal` | VRML + STEP | disposición del Same Sky MD-40SM anterior a 2022 (exacta) |
| Zócalo DIN de 8 pines (sustituto de CN925) | estándar `Connector:DIN-8` | `DIN-8_262deg_SameSky_SDS-80J` | VRML + STEP | hoja de datos Same Sky SDS-J (exacta) |
| SRAM de 128K x 8 en SOP-32 de 525 mil (Samsung KM681000BLG, Toshiba TC518129CFWL, Epson SRM20100LM en la GU-2824-3) | (símbolo de la pieza) | `SOP-32_11.3x20.5mm_P1.27mm` | VRML + STEP, liso y tres marcados | pads estándar; cuerpo típico de 525 mil |
| Cuerpos 3D para huellas estándar que no traen ninguno: JST PHD B28B-PHDSS (vertical) y S26B-PHDSS (entrada lateral), y un conector modular apantallado de 6 posiciones sobre `RJ12_Amphenol_54601-x06_Horizontal` | | huellas estándar; asigna el modelo (`JST_PHD_...`, `RJ11_6P_Shielded_17.6x17.0x15mm`) | VRML + STEP | catálogo de JST PHD (exacto); el conector según la foto de la placa (estimado) |
| Cuerpos marcados para huellas estándar: H8/3003 (FP-112; lote 6A3 de la GU-2902-2, `_4J1` de la GU-2824-3), MB89363BH (`PQFP-80_14x20mm_P0.8mm`), CAT28C64BP (`DIP-28_W15.24mm`), TMS27C010A con ventana en un zócalo DIP-32 | | (huella estándar o de la biblioteca; asigna el modelo) | VRML + STEP | planos de Hitachi, Fujitsu FPT-80P-M06 (candidato), Catalyst y TI; marcados a partir de la foto de la placa |
| Cuerpos de ROM con etiqueta o marcado de las placas de la Super Prologue 21, 19 en total: los chips de las placas de armonía, sonido, E/S, tarjeta ROM y módem, y la BIOS | | (huella estándar o de la biblioteca; asigna el modelo, lista en `docs/components.md`) | VRML + STEP | etiquetas redibujadas con tipografía sencilla a partir de fotos de las placas, sin emblemas de fabricantes |

---

### Piezas de la placa principal de la Sega Super Prologue 21 (837-11814)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| CN1, la ranura de cartucho sin montar: 2 x 67 a 1.0 mm en cuatro columnas escalonadas, hueco de llave de 8 mm, agujeros de montaje y ranuras | (símbolo de conector) | `Sega_Cartridge_Slot_2x67_P1.00mm_Staggered_SP21_CN1` | | medido en una foto de la placa (rejilla de agujeros rms 0.02 / 0.06 mm); pads estimados |
| CN11, una huella sin montar de 100 agujeros: 2 x 50 a 1.0 mm en cuatro columnas separadas 1.5 mm, dos recortes en forma de ojo de cerradura | (símbolo de conector) | `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11` | | medido en una foto de la placa; pads estimados |
| Sega 315-5746 (PLL de reloj de la Saturn), 28 terminales y 6 pestañas, de unos 7 x 7 mm | (símbolo de la pieza) | `QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746` | VRML + STEP, marcado | ESTIMADO a partir de una foto de la placa; no existe ningún plano |
| Hitachi TTP-50D TSOP-II-50 de 400 mil (HM5241605TT17S, IC3 / IC4 / IC11) | (símbolo de la pieza) | `TSOP-II-50_10.16x20.95mm_P0.8mm_Hitachi_TTP-50D` | VRML + STEP, liso y marcado | hojas de datos de Hitachi HM5241605 (exactas); pads TSOP-II de KiCad |
| Hitachi CP-40DA SOJ-40 de 400 mil (HM514270CJ7 IC19; Hyundai HY514260B JC-70 IC31 / IC32 / IC38) | (símbolo de la pieza) | `SOJ-40_10.16x25.8mm_P1.27mm_Hitachi_CP-40DA` | VRML + STEP, liso y dos marcados | hoja del Hitachi HM514270C (exacta), con el Hyundai JC dentro de ella; pads SOJ de KiCad |
| Oscilador SMD Epson SG-615P (X201 19.6608 MHz, X202 8.0000 MHz) | estándar `Oscillator:SG-615` | `Oscillator_SeikoEpson_SG-615P` | VRML + STEP, liso y dos marcados | catálogo de Epson (exacto, con el patrón de pads de Epson) |
| Hitachi FP-64 / FP-64B QFP-64 de 14 x 20 (HD404920FS = Sega SMPC 315-5744, IC9, mide como FP-64) | (símbolo de la pieza) | `QFP-64_14x20mm_P1.0mm_Hitachi_FP-64`, `..._FP-64B` | VRML + STEP, liso; el 315-5744 marcado sobre FP-64 | libro de datos de Hitachi n.º U76 (exacto); FP-64 elegido por la distancia entre terminales en la foto de la placa |
| Receptáculo apantallado de 50 posiciones en ángulo recto de la serie 3M MDR 102 (medio paso; candidato para CN501 / CN502) | estándar `Connector_Generic:Conn_02x25_Odd_Even` | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` | VRML + STEP (simplificado) | 3M TS-0531-B (exacto); no se han visto los terminales de la propia placa |
| Filtros EMI SMD naranjas de 3 terminales (EM2-EM35) | estándar `Device:Filter_EMI_C` | `Filter_EMI_3Pin_SMD_P2.50mm_SP21` | VRML + STEP | ESTIMADO a partir de la foto; pieza no identificada |
| Cuerpos marcados para huellas estándar: Sega 315-5688 / 315-5883 / 315-5890-02 / 315-5687 (YMF292-F) / 315-5778, ROM de máscara MPR-17450A (DIP-42) y MPR-17149/50/51 (SOP-44), Hitachi SH-2 HD6417095 (FP-144J), SH-1 HD6437097F (FP-112), YGR019B (FP-168), LSI L64111QC-30, WD33C93BJM (PLCC-44), Sony CXD1175AM / CXA1645M (SOP-24P-L01) | | (huella estándar o de la biblioteca; asigna el modelo) | VRML + STEP | planos de Hitachi, Renesas y Sony cuando existen, tamaños típicos EIAJ / JEDEC para los integrados a medida de Sega; marcados a partir de la foto de la placa |
| Cuerpos 3D para huellas estándar cuyos modelos no trae esta instalación de KiCad: JST PHD B18B (vertical), S16B / S18B (entrada lateral); JST VH B2P-VH (natural y naranja); un DIP-18 liso; una regleta de caja IDC de 2 x 25 con enganches sobre `IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical`; MC68EC000FN12 marcado sobre `PLCC-68_24.2x24.2mm_P1.27mm` y Sharp PQ30RV21 sobre `TO-220-4_Horizontal_TabDown` | | huellas estándar; asigna el modelo (el mismo nombre que el modelo estándar, o `PLCC-68_24.2x24.2mm_MC68EC000FN12`, `TO-220-4_Horizontal_TabDown_PQ30RV21`) | VRML + STEP | catálogo de JST PHD (exacto); PLCC y TO-220 de JEDEC típicos; la regleta con enganches genérica; marcados a partir de la foto de la placa |

---

### Piezas del módem TDK de la Sega Super Prologue 21 (EAAB0711-3 / P150 B)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Controlador de módem Rockwell C39R/U (C4000-13, U14), PLCC-84 | (símbolo de la pieza) | `PLCC-84_29.3x29.3mm_P1.27mm_LongPads` | VRML + STEP, con las marcas como en la placa, sin el emblema del fabricante | cuerpo JEDEC MO-047; pads alargados hasta los filetes de soldadura medidos en una foto de la placa |
| Data pump de módem Rockwell RC144DPi (R6645-20, U15), PLCC-68 | (símbolo de la pieza) | `PLCC-68_24.2x24.2mm_P1.27mm_LongPads` | VRML + STEP, con las marcas como en la placa | como arriba |
| Transformador de línea TDK A10-01, SMD, 10 patas en ala de gaviota (T1) | (símbolo de la pieza) | `Transformer_TDK_A10-01_SMD-10_P2.54mm` | VRML + STEP, marcado | ESTIMADO a partir de una foto de la placa (patas medidas; alturas estimadas) |
| Cuerpos marcados para los SOP del módem: Hitachi HD74HC08FP (5J1T; U3 y dos más) y HD74HC00FP (5G1T) sobre `SOP-14_5.3x10.3mm_P1.27mm`, Samsung KM62256CLG-7L (U10) sobre `SOP-28_8.4x18.16mm_P1.27mm` estándar, Atmel AT24C02N (U8) sobre `SOP-8_4.4x5.0mm_P1.27mm` | | (huella de la biblioteca o estándar; asigna el modelo) | VRML + STEP | cuerpos típicos EIAJ / JEDEC; marcados a partir de la foto de la placa |
| Cuerpos 3D para huellas sustitutas: cristal KDK de 35.251 MHz (Y1, sobre `Oscillator_SMD_Fordahl_DFAS11-4Pin_7.0x5.0mm`), cristal KDS de 9.830 MHz (Y2, sobre `..._SeikoEpson_SG8002JC-4Pin_10.5x5.0mm`), conector 6P4C gris oscuro sin apantallar (J3 / J4, sobre `RJ25_Wayconn_MJEA-660X1_Horizontal`), caja azul sellada (Z1, sobre `Relay_SPDT_Omron_G6E`) | | huellas estándar; asigna el modelo (`Crystal_SMD_KDK_35.251_OnDFAS11`, `Crystal_SMD_KDS_9.830_OnSG8002JC`, `ModularJack_6P4C_Unshielded_DarkGrey_OnMJEA-660X1`, `Relay_Box_Blue_7.4x14.2x10mm_OnG6E`) | VRML + STEP | ESTIMADO a partir de una foto de la placa |

---

### Piezas de la placa principal A de la Sega Super Prologue 21 (837-11135 'SATURN FOR KARAOKE')

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| CN1, un zócalo de borde de tarjeta negro: 70 contactos por pared a 1.27 mm (140 en total) en 72 posiciones con una llave central, terminales en cuatro filas escalonadas | (símbolo de conector) | `CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey` | VRML + STEP | posiciones, llave y la fila frontal de terminales medidas en una foto de la placa; las filas de terminales ocultas supuestas, pads estimados |
| Cuerpos marcados con los lotes de esta placa sobre los encapsulados de la 837-11814: Sega 315-5690 (VDP2, PQFP-160), 315-5688 9502, 315-5687 9501 (YMF292-F), 315-5778 9503, 315-5744 5A3 (FP-64), MC68EC000FN12 0F90A (PLCC-68), Panasonic MN414270SJ-08 (SOJ-40), NEC uPD4502161G5-A12 (TSOP-II-50), HM5241605TT17S con la línea de lote sin leer, Epson SRM20257LLM sobre `SOP-28_8.4x18.16mm_P1.27mm` estándar | | (huella estándar o de la biblioteca; asigna el modelo) | VRML + STEP | encapsulados como los de la 837-11814; marcados a partir de una foto de la placa de 5.4 px/mm, caracteres ilegibles omitidos |
| Cuerpos lisos: un DIP-42 de plástico de 54.8 mm con dos hoyuelos de expulsión (IC7), PQFP-168 y FP-144J (IC10, IC1 / IC2), el PLL 315-5746 (IC20) | | (huella estándar o de la biblioteca; asigna el modelo) | VRML + STEP | como los cuerpos marcados; la longitud del DIP-42 a partir de la foto |

---

### Piezas de la tarjeta SCSI / audio MPEG GU-2825-1 de la Sega Super Prologue 21 (Denon, versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| B401, un conector macho de borde de tarjeta negro a caballo sobre el borde de la placa: la pareja del CN1 de la 837-11135, 70 contactos por cara a 1.27 mm en 72 posiciones con llave central, pads SMD en ambas caras numerados como los del zócalo | (símbolo de conector) | `CardEdge_Plug_2x70_P1.27mm_Straddle_CentreKey` | VRML + STEP | posiciones y llave medidas en una foto de la placa; los pads quedan bajo la carcasa y son estimados |
| CN702A, un conector placa a placa vertical negro de 2 x 35 a 1.27 mm (la pareja del CN702B de la GU-2825-2) | (símbolo de conector) | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` (abajo); asigna el modelo `BtoB_2x35_P1.27mm_Vertical_Housing_Black` | VRML + STEP | la fila de terminales y la carcasa a partir de la foto, coincidentes con las del CN702B; no se ha visto su parte superior |
| CN12A, un zócalo marrón de entrada superior de 2 x 19 a 2.0 mm (la misma pieza que el CN12B de la GU-2825-3), y la fila vacía de 22 agujeros a 1.778 mm delante de él | (símbolo de conector) | `PinSocket_2x19_P2.00mm_Vertical_AB` y `SIP-22_P1.778mm` (abajo) | VRML + STEP (`PinSocket_2x19_P2.00mm_Vertical_Brown`) | las aberturas, 19 por fila a 2.0 mm, a partir de la foto; los 22 agujeros son un emplazamiento aparte, uno visto abierto |
| CN17A, un JST ZH B15B-ZR naranja (15 circuitos, 1.5 mm, entrada superior; KiCad incluye hasta B12B) | (símbolo de conector) | `JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical` | VRML + STEP | pads y contorno ZH de KiCad ampliados a 15; altura de montaje de JST de 5.6 mm |
| CN705, una regleta marrón con carcasa de 2 x 19 a 2.0 mm, pads A1-A19 / B1-B19 con A1 a la derecha, igual que la serigrafía | (símbolo de conector) | `BoxHeader_2x19_P2.00mm_Vertical_AB` | VRML + STEP | filas de pines y carcasa a partir de la foto, altura estimada |
| CN9A, una regleta negra de 2 x 25 con enganches expulsores a 2.54 mm (el bus SCSI), de 14 mm de alto | (símbolo de conector) | estándar `IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical`; asigna el modelo `IDC-Header_2x25_P2.54mm_Latch_Vertical_H14_Black` | VRML + STEP | paso, filas, altura, anchura y las tres ranuras de la pared a partir del paralaje de la foto; enganches dibujados cerrados |
| Cuerpos marcados con los lotes de esta tarjeta sobre los encapsulados de la 837-11814: WD33C93BJM 9432 E (PLCC-44), L64111QC MAD-UD2 (QFP-100, sin '-30'), MB89371AH 9421 Z44 (QFP-48), MB89363BH 9442 K19 (QFP-80, 0.8 mm), SG-615P 19.6608 / 8.0000 MHz lote 4440A, Sony CXD1175AM con la línea de lote sin leer y un Sony SOP-24 liso; Toshiba TC74ACT541F 9443H sobre `SOP-20_5.3x12.6mm_P1.27mm` de tbd, National 74ACTQ543 P47AB sobre `SOIC-24W_7.5x15.4mm_P1.27mm` estándar, Hitachi HD74AC138FP / AC04FP / AC08FP lote 4G1T sobre `SOIC-16W_5.3x10.2mm` estándar y `SOP-14_5.3x10.3mm` de tbd | | (huella estándar o de la biblioteca; asigna el modelo) | VRML + STEP | encapsulados como los de la 837-11814 o los típicos de cada fabricante; marcados a partir de una foto de la placa de 16 px/mm, caracteres ilegibles omitidos |

---

### Piezas de la tarjeta ROM GU-2825-2 de la Sega Super Prologue 21 (Denon, versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| CN702B, un zócalo placa a placa vertical negro de 2 x 35 a 1.27 mm (hacia el CN702A de la GU-2825-1), terminales a 2.54 mm escalonados en cuatro filas | (símbolo de conector) | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` | VRML + STEP (`BtoB_2x35_P1.27mm_Vertical_Socket_Black`) | paso de contactos y filas, la fila visible de terminales y la carcasa a partir de las fotos de ambas tarjetas; las tres filas de terminales ocultas supuestas |
| RAX1 / RAX2, redes de resistencias SIP-9 azules a 1.778 mm (0.07 in) tumbadas | (símbolo de red de resistencias) | `R_Array_SIP9_P1.778mm_Flat` | VRML + STEP | paso, fila de pines y cuerpo a partir de la foto; pines ocultos bajo un condensador contados a partir de la longitud del cuerpo |
| CN911, una regleta roja de 3 vías de 2.5 mm de entrada lateral cuya placa la numera al revés que la S3B-XH-A de JST | (símbolo de conector) | `JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal_ReverseNumbered` | modelo S3B-XH-A estándar | patrón de pads S3B-XH-A de KiCad con los pads numerados 3-2-1 |
| Cuerpos para esta tarjeta: Hitachi HD74HC541FP 4F2T (SOP-20), un Toshiba SOP-20 liso, TC74ACT541F con el lote leído a medias y HD74AC138FP con el lote sin leer sobre patrones de pads de tbd / estándar; cuerpos sustitutos para su pieza negra de dos terminales (X703, sobre `Crystal_SMD_HC49-SD`), condensadores moldeados negros (sobre `CP_EIA-7343-31_Kemet-D`), inductores moldeados (sobre `L_2010_5025Metric` / `L_1812_4532Metric`) y un filtro tubular marrón (sobre `Filter_EMI_3Pin_SMD_P2.50mm_SP21` de tbd) | | (huella de la biblioteca o estándar; asigna el modelo) | VRML + STEP | marcados y tamaños a partir de una foto de la placa de ~17 px/mm; caracteres ilegibles omitidos |

---

### Piezas de la tarjeta trasera GU-2825-3 de la Sega Super Prologue 21 (Denon, versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| CN12B, un zócalo marrón de entrada superior de 2 x 19 a 2.0 mm, pads A1-A19 / B1-B19 según su serigrafía | (símbolo de conector) | `PinSocket_2x19_P2.00mm_Vertical_AB` | VRML + STEP (`PinSocket_2x19_P2.00mm_Vertical_Brown`) | 19 aberturas por fila y la carcasa a partir de la foto, altura estimada |
| IC67, una sola fila vacía de 22 agujeros metalizados a 1.778 mm (0.07 in) | (símbolo de la pieza) | `SIP-22_P1.778mm` | ninguno (emplazamiento vacío) | agujeros, paso y contorno a partir de la foto |
| CN18, un zócalo DB-25, y CN19, un conector macho DE-9, en ángulo recto, con los bloqueos a la placa alineados con la fila de pines trasera, fila frontal a 6.5 mm del borde de la placa | (símbolo de conector) | `DSUB-25_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm`, `DSUB-9_Pins_..._EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm` | VRML + STEP | bloqueos, borde de la placa y los números de pin de los extremos a partir de la foto; rejilla de pines, brida y carcasa estándar |
| CN707 / CN708, receptáculos de 50 posiciones a medio paso en ángulo recto con placas de pie remachadas y un aislante de parte superior abierta | (símbolo de conector) | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` (arriba); asigna el modelo `Connector_HalfPitch50_RA_OpenTop_OnMDR102-50` | VRML + STEP | la separación de remaches (46.4 / 46.8) y las dos filas traseras de terminales a partir de la foto coinciden con el patrón de pads de 3M; brida en el borde de la placa, 6.8 mm por delante de los remaches |
| Cuerpos para esta tarjeta: Maxim MAX202CSE con el código de fecha sin leer (sobre `SOIC-16_3.9x9.9mm_P1.27mm` estándar), un diodo SMA negro marcado 'B72' (sobre `D_SMA`), un fusible SMD blanco de 6.3 x 2.5 mm (sobre `Fuse_2920_7451Metric`, que no trae modelo) y una red SIP-11 negra en vertical (sobre `R_Array_SIP11`) | | huellas estándar; asigna el modelo (`SOIC-16_3.9x9.9mm_MAX202CSE_DateUnread`, `D_SMA_B72`, `Fuse_SMD_White_6.3x2.5mm_OnFuse_2920`, `R_Array_SIP11_Standing_Black`) | VRML + STEP | tamaños, colores y marcados a partir de la foto |

---

### Piezas de la tarjeta de vídeo GU-2826-1 de la Sega Super Prologue 21 (Denon, versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| CN921A / B y CN923A-D, conectores RCA simples en ángulo recto (negros), contacto central en la parte trasera, una lengüeta de masa en el lateral | (símbolo de conector) | `RCA_Jack_Single_Horizontal_SideLug` | VRML + STEP (`RCA_Jack_Single_Horizontal_SideLug_Black`) | agujeros del contacto central, láminas de las lengüetas y carcasas a partir de la foto con el paralaje corregido; alturas estimadas |
| CN922, un mini-DIN 4 cuyo apantallamiento se conecta a masa mediante una pestaña trasera, soldada en una L de cobre | (símbolo de conector) | `MiniDIN-4_Horizontal_RearTab` | VRML + STEP (`MiniDIN-4_Horizontal_RearTab_Black`) | la L a partir de la foto; pines y patas del apantallamiento ocultos, tomados del MD-40SM |
| CN920, un zócalo DE-9, en ángulo recto, con los bloqueos a la placa a 7.96 mm del borde de la placa | (símbolo de conector) | `DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset5.12mm_Housed_MountingHolesOffset7.96mm` | VRML + STEP | bloqueos y borde de la placa a partir de la foto; filas de pines supuestas alineadas con los bloqueos, como en la GU-2825-3 |
| LF901 / LF902, filtros de bloque marrones de 4 terminales | (símbolo de la pieza) | `Filter_4Pin_Block_P5.00x3.50mm` | VRML + STEP (`Filter_4Pin_Block_Brown_7.0x5.2mm`) | cuerpo y una fila de terminales a partir de la foto, la otra fila estimada; pieza no identificada |
| IC901, un contorno de serigrafía sin patrón de pads (nada montado) | | `Outline_Silk_3.3x8.0mm_NoPads` | ninguno | contorno a partir de la foto |
| Cuerpos para esta tarjeta: condensadores de película dipped rojo-marrón doblados y tumbados (sobre `C_Rect_L7.0mm_W3.5mm_P5.00mm` estándar), un condensador dipped redondeado inclinado respecto a su patrón de pads `C_Disc_D5.0mm_W2.5mm_P2.50mm`, puentes de cable desnudo (sobre los patrones estándar `R_Axial_DIN..._P5.08` a `P20.32mm`) | | huellas estándar; asigna el modelo (`C_Film_Dipped_RedBrown_BentFlat_OnC_Rect_P5.00mm`, `..._BentFlat_Lean_OnC_Rect_P5.00mm`, `C_Dipped_RedBrown_BentFlat_OnC_Disc_P2.50mm`, `Jumper_Wire_Bare_OnR_Axial_P5.08mm` ... `P20.32mm`) | VRML + STEP | posiciones y tamaños a partir de la foto con el paralaje corregido |

---

### Piezas de la placa de mezcla GU-2831-1 de la Sega Super Prologue 21 (Denon, versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| JK001 / JK004 / JK005 / JKX1 / JKX2, pares RCA apilados (negros, 18.0 x 13.5 x 27.5 mm) | (símbolo de conector) | `RCA_Jack_2x1_Stacked_Horizontal_Black_18.0x13.5mm` | VRML + STEP | carcasa, altura y lengüetas traseras a partir de la foto; pines ocultos, se conservan los del RCJ-22 |
| Cuerpos para esta placa: Toshiba TC9273F-004 (sobre `SOP-28_8.4x18.16mm_P1.27mm` estándar, que encaja con el SOP28-P-450-1.27 de 450 mil), el jack verde de control de tono (key control) (sobre `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal` de tbd), potenciómetros de nivel gris azulado con ejes ranurados (sobre `Potentiometer_Alps_RK09K_Single_Horizontal` estándar), un interruptor DIP tipo piano azul (sobre `SW_DIP_SPSTx08_Piano_10.8x21.88mm_W7.62mm_P2.54mm` estándar) | | huellas estándar o de la biblioteca; asigna el modelo (`SOP-28_8.4x18.16mm_TC9273F-004_LotUnread`, `Jack_3.5mm_Green_OnSTX-3120-3B`, `Potentiometer_BlueGrey_SlottedShaft_OnRK09K`, `SW_DIP_SPSTx08_Piano_Blue`) | VRML + STEP | TC9273F a partir de la hoja de datos de Toshiba con el marcado de la foto; el resto con tamaño y color a partir de la foto, pines los de los patrones de pads |
| Cuerpo para el IC64 de la GU-2825-3: Hitachi HD74HC14FP lote 4F2T (sobre `SOP-14_5.3x10.3mm_P1.27mm` de tbd) | | asigna el modelo `SOP-14_5.3x10.3mm_HD74HC14FP_4F2T` | VRML + STEP | marcado leído en la foto in situ de la GU-2831-1, donde la tarjeta queda sobre él |

---

### Piezas de la placa del panel frontal GU-2821-2 de la Sega Super Prologue 21 (Denon, versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| RL301, un relé de señal DPDT NEC EA2-12 (naranja) | (símbolo de relé) | `Relay_DPDT_NEC_EA2` | VRML + STEP (`Relay_DPDT_NEC_EA2-12_Orange`) | hoja de datos del NEC TOKIN EA2 (agosto de 2002); color y marcado a partir de la foto |
| LF011 y su gemelo, bloques verdes de 3 secciones con ajustadores ranurados gris oscuro (filtros LC ajustables INFERIDOS) | (símbolo de la pieza) | `Filter_Adjustable_3x_Block_8.4x26.2mm_P8.40mm` | VRML + STEP (`Filter_Adjustable_3x_Block_Green_8.4x26.2x12mm`) | cuerpo, altura y ajustadores a partir de la foto; pines ocultos, supuestos; pieza no identificada |

---

### Piezas de la placa frontal de volumen GU-2831-3 de la Sega Super Prologue 21 (Denon, versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Cuerpos para esta placa: potenciómetros frontales verde azulado '103B' con ejes en D metálicos y trimmers azules '103B' en marcos de metal doblado con ejes moleteados (ambos sobre `Potentiometer_Alps_RK09K_Single_Horizontal` estándar), el pulsador con enclavamiento crema / azul con su resorte (sobre `SW_Push_2P1T_Toggle_CK_PVA1xxH1xxxxxxV2` estándar), el interruptor deslizante metálico con dos agujeros en la carcasa (sobre `SW_E-Switch_EG1224_SPDT_Angled` estándar), perlas dipped naranja-marrón (sobre `R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` estándar) | | huellas estándar; asigna el modelo (`Potentiometer_Teal_103B_DShaft_OnRK09K`, `Potentiometer_Blue_103B_KnurledShaft_Framed_OnRK09K`, `SW_Push_Latching_CreamBlue_Spring_OnPVA1`, `SW_Slide_Metal_TwoHoles_OnEG1224`, `Bead_Dipped_OrangeBrown_L7.0mm_OnR_Axial_P7.62mm`) | VRML + STEP | tamaños, colores y marcados a partir de la foto; pines los de los patrones de pads |

---

### Piezas del módulo CC-CC Yamaha XR650 de la Sega Super Prologue 21 (versión A)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Cuerpos para este módulo: el módulo (brick) Yamaha PCD-2012 'DC-DC CONVERTER' con su etiqueta (sobre `Converter_DCDC_TRACO_THN30-xxxx_THT` estándar, pines ocultos), el inductor de tambor negro '151' (sobre `L_Bourns_SDR0604` estándar, que no trae modelo), y piezas MiniMELF en los colores de la foto (diodos negros y de vidrio sobre `D_MiniMELF`, resistencias beige sobre `R_MiniMELF_MMA-0204`) | | huellas estándar; asigna el modelo (`Converter_DCDC_Yamaha_PCD-2012_OnTHN30`, `L_Drum_Black_D5.6mm_151_OnSDR0604`, `D_MiniMELF_Black`, `D_MiniMELF_Glass`, `R_MiniMELF_Tan`) | VRML + STEP | tamaños, colores y marcados a partir de la foto; altura y pines del módulo supuestos |
| Cuerpos de las modificaciones posteriores (retrofit): un lazo de cable aislado negro (GU-2831-1 JWX1, sobre `R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal` estándar) y un condensador azul D5 x 11 doblado y tumbado (GU-2825-1 C1X8, sobre `CP_Radial_D5.0mm_P2.50mm` estándar) | | huellas estándar; asigna el modelo (`Jumper_Wire_Insulated_Loop_Black_OnR_Axial_P5.08mm`, `CP_Blue_D5.0x11mm_LyingFlat_OnCP_Radial_D5.0mm_P2.50mm`) | VRML + STEP | a partir de las fotos de las placas |

---

### Piezas de la placa hija de CD 838-10834, la unidad de alimentación y la 'Saturn PSU' de la Sega Super Prologue 21 (versión A)

Cuerpos sencillos a partir de fotos borrosas de 800 px.

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| 838-10834: la ranura de unidad de 2 x 50 a 1.0 mm con su soporte (sobre `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11` de tbd), un cuerpo placa a placa liso de 2 x 50 a 0.8 mm (sobre `Samtec_ERF8-050-XX.X-DV_2x50_P0.8mm_Socket` estándar), un FP-112 liso con un logotipo redondo del fabricante (sobre el patrón de pads Hitachi FP-112 de tbd) | | huellas de la biblioteca o estándar; asigna el modelo (`Sega_Slot_2x50_P1.00mm_Black_Bracket`, `Samtec_ERF8-050_Plug_Plain_Black`, `QFP-112_20x20mm_Hitachi_FP-112_RoundLogo`) | VRML + STEP | tamaños a partir de la foto |
| Unidad de alimentación: un relé negro de 10.6 x 25 x 14.7 (sobre `Relay_SPDT_Omron_G2RL-1` estándar), un varistor de disco verde oliva doblado sobre el borde (sobre `RV_Disc_D15.5mm_W5.4mm_P7.5mm`), cuerpos VH negros y blancos con solo los pines montados (sobre los patrones VH estándar), un conector negro de 2 pines con brida (sobre `JST_VH_B2P3-VH`), condensadores dipped naranjas tumbados o doblados y una resistencia beige de pie con un manguito verde | | huellas estándar; asigna el modelo (`Relay_Black_10.6x25x14.7mm_OnG2RL-1`, `Varistor_Olive_D18mm_Bent_OnRV_Disc_P7.5mm`, `JST_VH_B5P-VH_1x05_P3.96mm_Vertical_Black_Pins135`, `JST_VH_B2P3-VH_1x02_P7.92mm_Vertical_Black` / `_White`, `JST_VH_B4P-VH_1x04_P3.96mm_Vertical_White_Pins14`, `Connector_2Pin_Flanged_Black_OnB2P3-VH`, `C_Dipped_Orange_Flat_OnC_Disc_P5.00mm`, `C_Disc_Orange_BentOver_OnC_Disc_P5.00mm`, `R_Axial_Upright_Tan_GreenSleeve_OnP2.54mm`) | VRML + STEP | tamaños y colores a partir de las fotos |
| Saturn PSU: una bobina de choque de línea vertical de carrete dividido (sobre el Bourns 8100 estándar), el transformador con cinta amarilla (sobre el Wuerth 750343373 estándar), el pequeño disipador en L doblado y la placa en Z doblada (sobre patrones de pads estándar AAVID TO-263 / Stonecold HS-132 tal como están colocados), un disco azul Y tumbado | | huellas estándar; asigna el modelo (`Choke_SplitBobbin_Yellow_OnBourns_8100`, `Transformer_YellowTape_22.5x17.5mm_OnWuerth_750343373`, `Heatsink_Bent_L_Small_OnAAVID_573300D00010G`, `Heatsink_Bent_Z_Plate_OnStonecold_HS-132`, `C_Disc_Blue_Flat_OnC_Disc_P5.00mm`) | VRML + STEP | tamaños a partir de la foto; los disipadores construidos para la colocación del estudio |

---

### Piezas de la unidad de pantalla Denon GU-2902-1 de la Sega Super Prologue 21 (versión B)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| `Denon_GU-2902-1_Meter_LED_Holder_3x11`: el soporte negro de LED del medidor de 3 x 11, de 67.4 x 40.8 x 9.7 mm, como pieza solo de cuerpo (sin pads) cuyo cuerpo 3D lleva las cúpulas de los LED en sus ventanas | | `Denon_GU-2902-1_Meter_LED_Holder_3x11` | VRML + STEP | contorno y ventanas a partir de un fotograma de video, referidos al plano de la placa |
| Barras de luz LED rectangulares de 21.3 x 6.2 x 5 mm, verdes, rojas y verde pálido (sobre `LED_Rectangular_W7.62mm_H4.55mm_P5.08mm_R3` estándar), y un módulo rojo de 7 segmentos y 3 dígitos de 0.56 pulgadas de 37.8 x 19 x 8 mm (sobre `CA56-12EWA` estándar, girado 90) | | huellas estándar; asigna el modelo (`LED_LightBar_21.3x6.2x5mm_Green_OnRect7.62x4.55` / `_Red_` / `_PaleGreen_`, `Display_7Seg_3Digit_0.56in_37.8x19x8mm_Red_OnCA56-12`) | VRML + STEP | tamaños y colores a partir de la foto |

---

### Zócalo de controlador de la Sega Saturn (tal como va montado en la placa del puerto de mandos SKC-1000 de la Sega Super Prologue 21)

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Zócalo de controlador de la Saturn, 9 contactos a 2.0 mm, en ángulo recto, dos pestañas de blindaje `SH`; el modelo es un solo zócalo, y `Sega_Saturn_Controller_Socket_Pair_P45.2mm` dibuja el moldeado de dos zócalos sobre el primer zócalo de un par | | `Sega_Saturn_Controller_Socket_1x09_P2.00mm_Horizontal` | VRML + STEP | paso, pestañas, boca y borde de la placa medidos en fotos; taladros y pads elegidos aquí |

---

### Piezas de la placa de la unidad de CD (Hitachi JA00292 'MECHA PWB') de la Sega Super Prologue 21

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Driver de CD BTL de 4 canales ROHM BA6798S, SDIP-M24 con aleta disipadora (1.778 mm, filas a 15.24, dos agujeros de aleta de 4.2 mm) | | `SDIP-24_W15.24mm_P1.778mm_ROHM_SDIP-M24` | VRML + STEP, marcado | hoja de datos; agujeros de la aleta y marcado a partir de fotos de la placa |
| QFP-56, 10 x 10 mm, 0.65 mm (liso, hoyuelo de pin 1) | | `QFP-56_10x10mm_P0.65mm` | VRML + STEP | número de terminales y distancia entre ellos a partir de una foto de cerca; patrón de pads como el PQFP-52 MO-112 de KiCad |
| SSOP-16, 4.4 x 6.6 mm, 0.8 mm (clase ROHM SSOP-A16) | | `SSOP-16_4.4x6.6mm_P0.8mm` | VRML + STEP | catálogo de encapsulados de ROHM y una foto de la placa |
| Zócalo de cable plano, 20 contactos a 1.0 mm en dos filas THT escalonadas, gris claro | | `FFC_1x20_P1.00mm_THT_Staggered_Horizontal` | VRML + STEP | medido en fotos; altura supuesta |
| Bobina ajustable apantallada de 7 mm, pines 3 + 2 y dos lengüetas de la carcasa `SH` | | `L_Shielded_Adjustable_7.4x7.4mm_P2.20x4.65mm` | VRML + STEP | puntos de soldadura medidos en una foto; altura supuesta |
| Trimmers blancos verticales de ajuste lateral marcados 23L / 24T (sobre `Potentiometer_Runtron_RM-063_Horizontal` estándar), un Hitachi FP-64A QFP-64 con el emblema redondo (sobre `PQFP-64_14x14mm_P0.8mm` estándar), una pieza marrón dipped tumbada (sobre `C_Disc_D7.5mm_W2.5mm_P5.00mm` estándar), un conector FFC beige de 16 vías a 1.0 mm (sobre `TE_1-84952-6_1x16-1MP_P1.0mm_Horizontal` estándar) | | huellas estándar; asigna el modelo (`Trimmer_6mm_Upright_White_23L_OnRM-063` / `_24T_`, `QFP-64_14x14mm_Hitachi_FP-64A_RoundLogo`, `CP_Dipped_Brown_8.5x3.2mm_Flat_OnC_Disc_P5.00mm`, `FFC_1x16_P1.00mm_Beige_OnTE_1-84952-6`) | VRML + STEP | tamaños y colores a partir de las fotos |

---

### Piezas de la placa de módem Phylon (SKC-1000) de la Sega Super Prologue 21

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| PLCC-44 con pads largos (extremos exteriores a ±9.45 mm); cuerpo: Signetics P80C32IBAA con su impresión | | `PLCC-44_16.6x16.6mm_P1.27mm_LongPads` | VRML + STEP, marcado | extremos de los pads y marcado medidos en una foto de la placa |
| Phylon 0202 y PHY115P-2 en PLCC-68 (sobre `PLCC-68_24.2x24.2mm_P1.27mm_LongPads`) | | asigna el modelo (`PLCC-68_24.2x24.2mm_Phylon_0202`, `PLCC-68_24.2x24.2mm_Phylon_PHY115P-2`) | VRML + STEP, marcado | marcados medidos en una foto de la placa |
| Descargador de gas de tres electrodos, Ø8 x 13 mm, tumbado, tres terminales a 5.0 mm | | `GDT_3Electrode_D8.0mm_L13.0mm_P5.00mm_Horizontal` | VRML + STEP | cuerpo medido en fotos; terminales inferidos |
| Conector modular de 6 posiciones de entrada lateral, pines de PCB a 1.27 mm en dos filas separadas 2.54, gris, de 13 mm de alto | | `ModularJack_6P6C_Horizontal_P1.27mm_Staggered` | VRML + STEP | paso a partir de las leyendas de pines de la placa; cuerpo medido en fotos |
| Un único patrón de pads SO para cuerpos de 3.9 y 5.3 mm: 8, 14 y 16 pines, pads de 3.6 mm de largo, 12.0 mm de exterior a exterior | | `SO-8_3.9-5.3mm_P1.27mm_LongPads`, `SO-14_...`, `SO-16_...` | SOIC estándar | medido en una foto de la placa |
| Regletas de entrada lateral de 2.0 mm con ventanas superiores, de 13 vías beige y de 6 vías blanca (sobre JST PH tipo S estándar), un transformador de línea EI-30 tumbado con una banda de cobre (sobre `Transformer_CHK_EI30-2VA_1xSec` estándar), un condensador de película rojo dipped (sobre `C_Rect_L18.0mm_W5.0mm_P15.00mm_FKS3_FKP3` estándar), un varistor de disco verde oscuro (sobre `RV_Disc_D12mm_W5mm_P7.5mm` estándar), una perla amarilla dipped (sobre `R_0805_2012Metric` estándar) | | huellas estándar; asigna el modelo (`Header_1x13_P2.00mm_SideEntry_Windowed_Beige_OnJST_PH_S13B`, `Header_1x06_..._White_OnJST_PH_S6B`, `Transformer_EI30_LyingFlat_CopperBand_OnCHK_EI30-2VA`, `C_Film_Dipped_Red_18x4.5x12.5mm_OnC_Rect_P15.00mm`, `Varistor_Disc_DarkGreen_D10mm_W3mm_OnRV_Disc_P7.5mm`, `Bead_Dipped_Yellow_D3.6mm_Leaded_OnR_0805`) | VRML + STEP | tamaños y colores a partir de las fotos |

---

### Todo sobre bagels

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| Controlador de tostadora Pericom PT8A2514A (temporizador, descongelar, recalentar, bagel), DIP-8 | `PT8A2514A` | estándar `Package_DIP:DIP-8_W7.62mm` | estándar | hoja de datos de Pericom (exacta) |
| Disipador de calor a presión HS-11036: un bagel liso, de 110 x 36 mm | `HS-11036`; `HS-11036_Thermal` para SPICE | `Heatsink_Bagel_HS-11036_D110mm_H36mm` | VRML en color + STEP | hoja de datos propia en `docs/datasheets/` (envolvente nominal) |

---

### Cubierto por las bibliotecas estándar de KiCad

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| PSRAM QSPI de 8 MB APMemory APS6404L / ESP-PSRAM64H (complemento para el Teensy 4.1) | estándar `Memory_RAM:APS6404L-SQRx-SN` | estándar `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` | estándar | hoja de datos (SOP-8 de 150 mil) |
| Búfer de bus cuádruple TI SN74AHCT125N | estándar `74xx:74AHCT125` | estándar `Package_DIP:DIP-14_W7.62mm` | estándar | hoja de datos |
| Optoacoplador con disparador Schmitt onsemi H11L1M | estándar `Isolator:H11L1` | estándar `Package_DIP:DIP-6_W7.62mm` | estándar | hoja de datos |
| Regulador conmutado Recom R-78E5.0-0.5, SIP-3 | estándar `Regulator_Switching:R-78E5.0-0.5` | estándar `Converter_DCDC:Converter_DCDC_RECOM_R-78E-0.5_THT` | estándar | hoja de datos |
| Jack estéreo de 3.5 mm Same Sky SJ1-3523N | estándar `Connector_Audio:AudioJack3` | estándar `Connector_Audio:Jack_3.5mm_CUI_SJ1-3523N_Horizontal` | estándar | hoja de datos |
| Zócalos DIP TE 2485264-2 (14) y 1-2199298-1 (6) | (con el CI) | estándar `Package_DIP:DIP-14_W7.62mm_Socket`, `DIP-6_W7.62mm_Socket` | estándar | planos de TE |
| LED de 3 mm Lite-On LTL-4221N / LTL-4231N | estándar `Device:LED` | estándar `LED_THT:LED_D3.0mm` | estándar | hoja de datos (T-1) |
| Resistencias de película metálica de 1/4 W Yageo MFR-25 | estándar `Device:R` | estándar `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal` | estándar | |
| MLCC de 0.1 µF y 2.5 mm Vishay K104K15X7RF5TL2 | estándar `Device:C` | estándar `Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm` | estándar | hoja de datos de la serie K |
| Regletas Würth 61304011121 / 61302011821, regleta hembra Samtec SSW-122-01-T-S | estándar `Connector_Generic:Conn_01xNN` | estándar `PinHeader_1x40`, `PinSocket_1x20`, `PinSocket_1x22` | estándar | hojas de datos |
| Regleta de caja 3M N2516-6002RB de 2x8 | estándar `Connector_Generic:Conn_02x08_Odd_Even` | estándar `Connector_IDC:IDC-Header_2x08_P2.54mm_Vertical` | estándar | |
| Panasonic EEU-FC1J470 (47 µF 63 V, 8 x 11.5, 3.5 mm) y EEU-FC1H220 (22 µF 50 V, 5 x 11, 2 mm) | estándar `Device:C_Polarized` | estándar `Capacitor_THT:CP_Radial_D8.0mm_P3.50mm`, `CP_Radial_D5.0mm_P2.00mm` | estándar | datos del distribuidor |
| Transistores digitales Rohm DTA114E / DTC114E, Toshiba 2SA1162 / 2SC2712 (placa harmony Q2-Q9, marcados leídos, no verificados) | estándar `Transistor_BJT:DTA114E`, `DTC114E`, `Device:Q_PNP_BEC` / `Q_NPN_BEC` | estándar `Package_TO_SOT_SMD:SOT-23`, `SC-59` | estándar | códigos de marcado |
| Regletas con carcasa de cable a placa (placa harmony CN7-CN17, PH4P): paso de unos 2.5 y 2.0 mm, no medido | estándar `Connector_Generic:Conn_01xNN` | estándar `Connector_JST:JST_XH_BnB-XH-A_1xNN_P2.50mm_Vertical`, `JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical` como candidatas | estándar | paso estimado a partir de fotos |

---

### Placas de prototipado

| Pieza | Símbolo | Huella | 3D | Fuente de la geometría |
|---|---|---|---|---|
| PCB de breadboard soldable de tamaño completo ElectroCookie | (mecánico) | `ElectroCookie_Breadboard_Full` | | plano del fabricante (exacto), raíles a partir de fotos |
| Placa de prototipos para MCU con entrada de CC ProtoSupplies PSB-1 | (mecánico) | `ProtoSupplies_PSB-1`, `ProtoSupplies_PSB-1_DCKit` | STEP de la placa (desnuda / con el kit); el portador DCKit muestra las piezas del kit | plano del fabricante, renders CAD, la propia placa |
| Piezas del PSB-1 usadas para redibujar la placa | | `ProtoSupplies_PSB-1_Grid`, `PSB-1_Header_2x20_Breakout`, `PSB-1_Header_2x10_Staggered_Breakout` | | igual |
| Separador hexagonal M3 de 6 mm (mecánico, usado en la vista previa de piezas) | (mecánico) | `Standoff_M3_H6mm` | VRML + STEP | nominal |

También se incluyen: huellas de logotipos de serigrafía en dos tamaños cada una (`Logo_TBD_*`, `Logo_Star_*`), polígonos rellenos en F.SilkS sin pads, creadas con `tools/gen_logos.py` a partir de un PNG. Apunta el script a tu propia ilustración para crear más.

`docs/components.md` describe cada pieza, enumera la fuente de cada dimensión y señala lo que sigue siendo solo una estimación.

## Instalación manual

El instalador de [Primeros pasos](#primeros-pasos) hace todo esto por ti.

Requiere KiCad 9.0 (los archivos usan los formatos de 9.0).

1. Clona o descarga este repositorio en un lugar permanente, por ejemplo `~/kicad/tbd-kicad`.
2. En KiCad, abre *Preferencias > Configurar rutas* y añade una variable `TBD_KICAD_DIR` cuyo valor sea ese directorio.
   Las huellas hacen referencia a sus modelos 3D como `${TBD_KICAD_DIR}/lib/3d/...`, así que sin ella los modelos no se muestran.
   Las hojas de datos de mejor esfuerzo de `docs/datasheets/` se enlazan desde sus símbolos mediante la misma variable.
   Junto a ellas hay traducciones automáticas al japonés (`_ja`), al francés (`_fr`) y al español (`_es`); prevalece la edición en inglés.
3. *Preferencias > Gestionar bibliotecas de símbolos*, pestaña Global: añade `${TBD_KICAD_DIR}/lib/tbd.kicad_sym` con el apodo `tbd`.
4. *Preferencias > Gestionar bibliotecas de huellas*, pestaña Global: añade `${TBD_KICAD_DIR}/lib/tbd.pretty` con el apodo `tbd`.

Conserva el apodo `tbd`: el campo Huella de cada símbolo viene rellenado como `tbd:<footprint>`, así que al colocar un símbolo obtienes la huella y el modelo 3D sin ninguna asignación adicional. Para usar la biblioteca en un solo proyecto en lugar de globalmente, copia `projects/teensy-panel/sym-lib-table` y `fp-lib-table` junto al archivo de tu proyecto y edita las rutas.

¿No usas una variable de ruta? Añade las bibliotecas con su ruta absoluta y haz una búsqueda y reemplazo de `${TBD_KICAD_DIR}` en `lib/tbd.pretty/*.kicad_mod`; nada más del repositorio depende de ella.

## Convenciones

- **La numeración de los pines sigue la serigrafía del módulo o el plano del fabricante**, contada como leerías la placa (los símbolos del Teensy y del ESP32 conservan su numeración original). Los nombres de los pines son los impresos en el módulo.
- **Los módulos con regletas en ángulo recto** (KY-040, TK103) tienen una huella *portadora*: una fila 1xN de agujeros con el módulo en posición perpendicular en el lado -Y. El modelo 3D muestra el módulo de pie.
- **Los módulos con regletas rectas** se modelan montados sobre regletas macho soldadas, con la placa 2.54 mm por encima del portador.
- **Las placas de prototipado** nombran sus pads según la red a la que pertenecen (`L12` para los agujeros A-E de la fila 12 de la tira en la ElectroCookie, `G`, `V1`-`V7`, `VIN`, `a7` en la PSB-1), de modo que todos los agujeros de una tira o un raíl llevan el mismo número de pad. Las líneas de cobre de esas huellas son decoración para la vista 3D; KiCad 9 no trata como conectados los pads con el mismo número, así que añade pistas a nivel de placa a lo largo de las tiras si quieres que el ratsnest entienda la placa (`projects/teensy-panel` muestra cómo).
- **Los agujeros de montaje** no son metalizados salvo que la placa del fabricante los metalice (los de Adafruit sí lo están).
- **Las huellas de logotipo** son solo de placa, excluidas de la lista de materiales (BOM) y de los archivos de posición; voltéalas para la cara trasera.

## Qué precisión tiene

Exacto significa que la geometría procede de CAD del fabricante, un plano acotado o un archivo STEP; puedes fiarte de esas piezas para taladrar. Los elementos medidos a partir de fotos (contorno y agujeros de la GC9A01, tamaño de la placa del KY-040, pads traseros de la RP2040-Zero, longitud de los raíles de la ElectroCookie, posiciones de los componentes de la sección de entrada del PSB-1) se aproximan bastante, pero conviene comprobarlos con un pie de rey antes de cortar un panel. Las huellas del PSB-1 mantienen las siete columnas de bus V como redes separadas porque los renders del fabricante las muestran como cobre separado; mide tu placa y pon `V_COMMON = True` en `tools/psb1_geometry.py` si están unidas.

Si encuentras un error, abre un issue con una medida o un plano y se corrige en el generador.

## Proyectos de ejemplo

- **`projects/teensy-panel`**: un panel frontal para Teensy 4.1 (pantalla redonda, encoder, DAC I2S) montado sobre la placa ElectroCookie. La PCB es una guía de montaje más que un archivo de fabricación: zócalos, módulos y cada cable puente trazado de agujero a agujero y renderizado como cable de 22 AWG en el visor 3D, con un mapa de cableado (`WIRING.md`) y una lista de cortes (`WIRES.md`).
- **`projects/parts-preview`**: la placa de la imagen de abajo, con todas las demás piezas colocadas para verlas en el visor 3D; el PSB-1 va sobre separadores de 6 mm como placa independiente, con los breakouts pequeños enchufados.
- **`projects/midi-shield`**: el shield MIDI K194725ASJH para Arduino redibujado: esquema (entrada 6N138, salida TX, THRU, interruptor de carga, reset, D2-D13 y A0-A5 sacados a las filas de prototipado), un diseño enrutado de dos capas en el sistema de referencia de vista superior real, y el origen de la huella `MIDI_Shield_K194725ASJH` y de `lib/3d/MIDI_Shield_K194725ASJH.step`. También añade las huellas del zócalo DIN-5 y del interruptor deslizante con los que está construido.
- **`projects/psb-1`**: el propio ProtoSupplies PSB-1 redibujado en KiCad: esquema de la sección de entrada de CC y las regletas, el diseño completo con todas las pistas de bus, de tira y de breakout, y dos archivos de placa, `psb-1.kicad_pcb` con el kit de componentes montado y `psb-1-bare.kicad_pcb` tal como se vende. `lib/3d/ProtoSupplies_PSB-1*.step` se exportan a partir de ellos.

![Todas las piezas colocadas en una placa de vista previa](docs/images/parts-preview.png)

![teensy-panel en el visor 3D](docs/images/teensy-panel.png)

![midi-shield en el visor 3D](docs/images/midi-shield.png)

## Estructura y regeneración

```
install.sh, .zsh, .ps1    los instaladores
lib/tbd.kicad_sym         todos los símbolos            <- tools/gen_lib.py
lib/tbd.pretty/           todas las huellas             <- tools/gen_lib.py, tools/gen_logos.py
lib/3d/                   modelos VRML + STEP           <- tools/build_models.py (FreeCAD); STEP del Teensy de XenGi;
                                                           *_<Colour> <- tools/colour_stock_models.py (modelos de KiCad)
lib/spice/                modelos de simulación
lib/vendor/               archivos originales que lee el generador, con sus licencias
artwork/                  fuentes de los logotipos y logos.json; rom-bodies/ contiene las especificaciones de las ROM con etiqueta
docs/components.md        referencia de las piezas y fuentes de las dimensiones
projects/                 proyectos de ejemplo          <- tools/gen_teensy_panel.py, gen_parts_preview.py, gen_psb1.py
tools/                    los generadores (Python 3, el módulo pcbnew de KiCad para los proyectos y FreeCAD para los modelos)
```

```
python3 tools/gen_lib.py                        # símbolos y huellas
freecad.cmd tools/build_models.py               # cuerpos 3D (ejecútalo desde una ruta que FreeCAD pueda leer; las instalaciones snap no ven /tmp)
EPROM_LABEL=<spec.json> freecad.cmd tools/build_models.py    # un cuerpo de chip a partir de una especificación: una EPROM con etiqueta o el marcado de lote propio de una ROM (artwork/rom-bodies/)
blender -b --factory-startup -P tools/build_bagel.py    # el bagel HS-11036: VRML, .blend e imagen (Blender 5)
python3 tools/colour_stock_models.py           # copias con carcasa de colores de modelos estándar de JST, IDC y regletas de pines (las variantes están listadas en el script)
python3 tools/gen_logos.py artwork/logos.json   # huellas de logotipos (requiere potrace)
python3 tools/gen_teensy_panel.py               # projects/teensy-panel
python3 tools/gen_parts_preview.py              # projects/parts-preview
python3 tools/gen_psb1.py                       # projects/psb-1 (geometría compartida con gen_lib.py en tools/psb1_geometry.py)
python3 -I tools/eagle_dump.py <board.brd>      # pads, contorno y redes de una placa EagleCAD, para piezas nuevas
```

Añadir una pieza significa añadir un bloque a `gen_lib.py` (lista de pines del símbolo, coordenadas de los pads, contorno) y, si quieres un cuerpo, un constructor en `build_models.py`. Comprobaciones que uso antes de hacer commit: `kicad-cli sym export svg`, `kicad-cli fp export svg`, `kicad-cli sch erc` sobre el esquema de ejemplo y `kicad-cli pcb render` sobre las placas de ejemplo.

## Archivos de fabricantes

Las fuentes originales redistribuibles están en `lib/vendor/`: la biblioteca del Teensy de XenGi (MIT), la biblioteca de KiCad de Espressif (CC-BY-SA 4.0, convertida desde el formato de KiCad 10) y las placas EagleCAD de Adafruit (CC-BY-SA 3.0). Los archivos y la documentación de fabricantes sin condiciones claras de redistribución no se duplican aquí; `docs/components.md` indica de dónde salieron. Por eso la huella del TK103 no tiene modelo 3D.

## Licencia

Contenido de la biblioteca bajo CC-BY-SA 4.0 con la KiCad library exception, herramientas bajo MIT, elementos incluidos de terceros bajo sus propios términos. Consulta `LICENSE.md`.
