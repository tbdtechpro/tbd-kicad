# tbd-kicad

[English](README.md) | [日本語](README.ja.md) | **Français** | [Español](README.es.md)

*Cette page a été traduite automatiquement par Claude. En cas de divergence, la [version anglaise](README.md) fait foi.*

Ici atterrissent les composants KiCad de tous mes projets, qu'il s'agisse d'un montage ESP32 du week-end ou de la rétro-ingénierie d'un karaoké complet des années 1990. Mettre ces composants au point prend beaucoup de temps (et pas mal de puissance de calcul), alors si les partager vous évite de tout refaire, c'est super.

C'est donc un joyeux mélange : cartes de développement, afficheurs, modules audio, breakouts, connecteurs, vieilles puces Roland, BOSS, Sega et Denon, et au moins un bagel. Une bonne part vient de mes recherches sur la Sega Super Prologue 21, mais vous n'avez pas besoin d'en posséder une pour que ce soit utile. Beaucoup de ces puces se retrouvent dans d'autres appareils : si vous réparez ou étudiez un module de sons Roland, le composant qu'il vous faut est peut-être déjà ici.

Vous y trouverez des symboles, des empreintes et des modèles 3D pour KiCad 9, ainsi que des notes sur l'origine des dimensions. Pour quelques puces spécifiques sans fiche technique publique, j'ai inclus des fiches techniques best-effort. Certaines mesures viennent directement du plan d'un fabricant, d'autres d'une photo : consultez donc les notes avant de commander des cartes.

Tout est généré par des scripts Python : une correction de mesure reconstruit donc toute la bibliothèque de façon cohérente. Utilisez-la sous CC-BY-SA 4.0 avec la KiCad library exception : les conceptions réalisées avec elle vous appartiennent, aucune mention d'attribution n'est nécessaire sur les cartes.

![Les lettres TBD en verre teinté, remplies de composants de la bibliothèque](docs/images/tbd-kicad-letters.png)

## Pour commencer

Il vous faut KiCad 9 ou plus récent. Ouvrez une fois l'Éditeur de symboles et l'Éditeur d'empreintes avant de commencer, afin que KiCad crée ses
listes de bibliothèques, puis fermez KiCad.

**1. Téléchargez la bibliothèque.** Placez-la dans un endroit où elle pourra rester, car KiCad lit les composants directement dans ce dossier :

```
git clone --depth 1 https://github.com/tbdtechpro/tbd-kicad.git
cd tbd-kicad
```

Pas de git ? Utilisez le bouton vert **Code** ci-dessus, choisissez **Download ZIP** et décompressez l'archive.

**2. Lancez l'installateur** correspondant à votre système, depuis ce dossier :

| Système | Shell | Commande |
|---|---|---|
| Linux, macOS | bash | `./install.sh` |
| Linux, macOS | zsh | `./install.zsh` |
| Windows | PowerShell | `powershell -ExecutionPolicy Bypass -File .\install.ps1` |

Il repère KiCad et ouvre une petite invite. Tapez `1` pour installer :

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

**3. Ouvrez KiCad** et cherchez `tbd` quand vous ajoutez un symbole ou une empreinte.

Les autres commandes de l'invite :

| Commande | Ce qu'elle fait |
|---|---|
| `status` | vérifie ce qui est configuré |
| `update` | télécharge les derniers composants (si vous avez cloné avec git) |
| `uninstall` | retire la bibliothèque de KiCad |
| `use 9.0` | choisit une version de KiCad, si vous en avez plusieurs |
| `help`, `quit` | |

Vous pouvez aussi vous passer de l'invite, par exemple `./install.sh install --yes` (dans PowerShell, `.\install.ps1 install -Yes`).
L'installateur n'ajoute qu'une variable de chemin et une ligne dans chacune des deux listes de bibliothèques de KiCad, et il enregistre une sauvegarde
à côté de chaque fichier qu'il modifie. Sous Linux et macOS, il faut `python3` ou `jq`.

Pour tout configurer vous-même, voyez [Installation manuelle](#installation-manuelle).

## Composants

### Cartes de développement

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| PJRC Teensy 4.1 | `Teensy_4.1` | `Teensy41` | STEP + VRML coloré | bibliothèque XenGi (exacte) |
| Espressif ESP32-S3-DevKitC-1 (et clones N16R8) | `ESP32-S3-DevKitC-1` | `ESP32-S3-DevKitC-1` | VRML + STEP | bibliothèque Espressif (exacte) |
| Vicharak Shrike-lite v1 r0.5 (RP2040 + Renesas ForgeFPGA SLG47910) | `Shrike-lite` | `Shrike-lite` | VRML + STEP (d'après le STEP du fabricant) | carte KiCad du fabricant, CERN OHL (exacte) |
| DFRobot Beetle RP2350 (DFR1188) | `Beetle_RP2350_DFR1188` | `Beetle_RP2350_DFR1188_THT`, `_SMD` | VRML + STEP (THT) | CAO DFRobot (exacte) |
| Format Waveshare RP2040-Zero | `RP2040-Zero` | `RP2040-Zero` | VRML + STEP | plan Waveshare (broches de bord exactes, pastilles du dos approx.) |
| Waveshare RP2350B-Plus-W (format Pico 2 W, RP2350B) | `RP2350B-Plus-W` | `RP2350B-Plus-W` | VRML + STEP | plan + carte Waveshare (broches exactes, pastilles du dos ±0.3 mm) |

---

### Afficheurs

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| TFT SPI ILI9341 2.8", 14 broches (lcdwiki MSP2806/MSP2807) | `TFT_2.8in_ILI9341_SPI_MSP2806` | identique | VRML + STEP | plan lcdwiki (exact) |
| OLED SH1107 1.5" 128x128, I2C 4 broches (HiLetgo / GME128128-01-IIC) | `OLED_1.5in_SH1107_128x128_I2C` | identique | VRML + STEP | pied à coulisse (circuit imprimé, trous, barrette, verre) |
| OLED SSD1309 2.42" 128x64, I2C 5 broches (lcdwiki MC242GX) | `OLED_2.42in_SSD1309_128x64_I2C` | identique | VRML + STEP | plan coté lcdwiki (exact) |
| IPS rond GC9A01 1.28", 7 broches | `GC9A01_Round_1.28in_7pin` | identique | VRML + STEP | barrette exacte, contour d'après des photos |

---

### Audio

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| DAC I2S Adafruit PCM5102 / PCM5100 (6250 / 6251) | `Adafruit_PCM510x_I2S_DAC` | identique | VRML + STEP | Adafruit EagleCAD (exact) |
| DAC I2S Lonely Binary TK103 PCM5102A (barrette coudée) | `TK103_PCM5102A_I2S_DAC` | `TK103_Module_RA_Header` | STEP du fabricant, voir la note | STEP du fabricant (exact) |
| Prise jack stéréo 3.5 mm Kycon STX-3120-3B (Adafruit 1699) | `AudioJack_3.5mm_STX-3120-3B` | `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal` | VRML + STEP | plan Kycon (exact) |
| Amplificateur mono classe D 2.5 W Adafruit PAM8302A (2130) | `Adafruit_PAM8302_Mono_Amplifier` | identique | VRML + STEP | Adafruit EagleCAD (exact) |
| Shield MIDI pour Arduino UNO (3x DIN-5, 6N138, marquage K194725ASJH) | `MIDI_Shield_DIN5x3_6N138` | `MIDI_Shield_K194725ASJH` | VRML + STEP (d'après `projects/midi-shield`) | motif de barrettes UNO 6+6/8+8 (exact), composants d'après photos et pied à coulisse |

---

### Breakouts et modules

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Adaptateur de niveau bidirectionnel Adafruit TXB0104 (1875) | `Adafruit_TXB0104_Level_Shifter` | `Adafruit_TXB0104_Breakout` | VRML + STEP | Adafruit EagleCAD (exact) |
| Adaptateur de niveau 4 voies Adafruit BSS138, compatible I2C (757) | `Adafruit_BSS138_4ch_Level_Shifter` | `Adafruit_BSS138_Level_Shifter` | VRML + STEP | Adafruit EagleCAD (exact) |
| Module encodeur rotatif KY-040 (barrette coudée) | `KY-040_Rotary_Encoder_Module` | `KY-040_Module_RA_Header` | VRML + STEP | barrette exacte, carte d'après des photos |
| Breakout prise jack TRRS 3.5 mm ProtoSupplies | `TRRS_3.5mm_Jack_Breakout` | identique | VRML + STEP | dimensions de la fiche produit, photos |
| Module LED RGB WS2812 ProtoSupplies | `WS2812_RGB_LED_Module` | identique | VRML + STEP | dimensions de la fiche produit, photos |
| Module carte MicroSD ProtoSupplies (3.3 V, SPI) | `MicroSD_Card_Module_SPI_3V3` | identique | VRML + STEP | dimensions de la fiche produit, photos |
| Breakout USB-C femelle Teansic, embase 16 broches, barrette 6 broches | `USB-C_Breakout_16P_6pin` | identique | VRML + STEP | dimensions de la fiche produit, photos |

---

### Connecteurs et interrupteurs

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Embase DIN-5 180° pour circuit imprimé (comme sur le shield MIDI) | `Connector:DIN-5_180degree` standard | `DIN-5_180deg_PCB_Socket` | VRML + STEP (modèle CAO converti) | entraxe des broches au pied à coulisse, cosses d'après des photos |
| Embase DIN-5 180° Same Sky (CUI) SDS-50J | `Connector:DIN-5_180degree` standard | `DIN-5_180deg_SameSky_SDS-50J` | VRML + STEP (modèle CAO converti) | fiche technique SDS-J (exacte) |
| Embase USB 2.0 type A horizontale CUI UJ2-AH-4-TH | `Connector:USB_A` standard | `USB_A_CUI_UJ2-AH-4-TH_Horizontal` | VRML + STEP | motif de circuit du fabricant (exact), hauteur du boîtier nominale |
| Perle de ferrite sur fil Fair-Rite 2743001112, axiale 7.62 mm | `Device:FerriteBead` standard | `FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm` | VRML + STEP | fiche technique Fair-Rite (exacte) |
| Fiche banane de sécurité 4 mm Cal Test CT3151V1, verticale pour circuit imprimé | `Connector:Conn_01x01` ou `TestPoint` standard | `Banana_CalTest_CT3151V1_Vertical` | VRML + STEP | plan Cal Test (exact) |
| Prise tip jack Johnson / Cinch 105-075x, horizontale pour circuit imprimé | `Connector:TestPoint` standard | `TipJack_Johnson_105-075x_Horizontal_P10.16mm` | VRML + STEP | broches d'après la carte TBD100x100t, plan disponible uniquement sur demande |
| PPTC radial Bourns MF-R110 | `Device:Polyfuse` standard | `Fuse_Bourns_MF-R110` | VRML + STEP | fiche technique Bourns (exacte) |
| Perle de ferrite axiale API Delevan 4211R-29 | `Device:FerriteBead` standard | `FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm` | VRML + STEP | dimensions de la fiche produit |
| Bornier à vis Same Sky (CUI) TB001-500-04, 5 mm | `Connector:Screw_Terminal_01x04` standard | `TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm` | VRML + STEP | fiche technique TB001-500 (exacte) |
| Inductance de puissance radiale Bourns RLB0914 (p. ex. RLB0914-100KL 10 µH) | `Device:L` standard | `L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914` | VRML + STEP | fiche technique Bourns RLB (exacte) |
| Embases box header à collerette Adam Tech BHR-12-VUA / BHR-20-VUA (2x06, 2x10) | `Connector_Generic:Conn_02x06_Odd_Even`, `Conn_02x10_Odd_Even` standard | `IDC-Header_2x06_P2.54mm_Vertical_AdamTech_BHR-12-VUA`, `..._2x10_..._BHR-20-VUA` | VRML + STEP | plan Adam Tech (exact) ; l'empreinte `IDC-Header_2xNN_P2.54mm_Vertical` standard correspond à 0.1 mm près |
| Prise jack stéréo 1/4" à contact de coupure Neutrik NMJ6HCD2, horizontale | `Connector_Audio:AudioJack3_Switch` (ou `AudioJack3`) standard | `Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal` | VRML + STEP | plan Neutrik ST-NMJ6HCD2 (exact) ; l'empreinte standard du même nom correspond |
| Prise jack d'alimentation 2.0 mm Same Sky (CUI) PJ-102AH | `Connector:Barrel_Jack_Switch` standard | `BarrelJack_SameSky_PJ-102AH_Horizontal` | VRML + STEP | plan Same Sky (exact) ; `BarrelJack_CUI_PJ-102AH_Horizontal` standard correspond, pastille 1 = broche centrale |
| Condensateur film PET WIMA MKS2 1.0 µF 63 V (MKS2C041001F00KO), 5 mm | `Device:C` standard | `C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2` | VRML + STEP | fiche technique WIMA MKS 2 (exacte, 7.2 x 5.0 x 10.0 mm) |
| Micro haut-parleur Same Sky CMS-160925-078S-67, 16 x 9 x 2.5 mm, contacts à ressort | `Device:Speaker` standard | `Speaker_SameSky_CMS-160925-078S` | VRML + STEP (d'après le STEP du fabricant) | fiche technique Same Sky (exacte) |
| Interrupteur à glissière SPDT, entraxe 2.5 mm avec cosses (comme sur le shield MIDI) | `Switch:SW_SPDT` standard | `SW_Slide_SPDT_P2.5mm_Lugs` | VRML + STEP | entraxe et cosses d'après des photos |
| Bouton-poussoir tactile miniature 6 x 6 mm, 2 broches à 5.08 mm (lot de 10 ProtoSupplies) | `Switch:SW_Push` standard | `SW_Push_6x6mm_2pin_P5.08mm` | VRML + STEP | dimensions de la fiche produit |
| Barrettes verticales JST XH / PH à boîtier coloré (rouge, orange, vert, bleu, noir, jaune ; cartes harmony, DSP et 01-SE du SP21), une embase IDC grise 2x17 (02-SE CN4) et une barrette rouge 2x19 au pas de 2.0 mm (carte principale CN202) | `Connector_Generic:Conn_01xNN` standard | `Connector_JST:JST_XH_…_Vertical`, `JST_PH_…_Vertical`, `PinHeader_2x19_P2.00mm_Vertical` standard ; réglez le modèle 3D sur `${TBD_KICAD_DIR}/lib/3d/<stock name>_<Colour>.wrl` | VRML + STEP : le modèle standard, boîtier recoloré | bibliothèque KiCad (exacte) |

---

### Optocoupleurs

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Photocoupleur OPIC Sharp PC900V (entrée MIDI) | `PC900V` | `Package_DIP:DIP-6_W7.62mm` standard | standard | plan Sharp (exact) |
| Photocoupleur Toshiba TLP2962 15 MBd | `TLP2962` | `Package_DIP:DIP-8_W7.62mm` standard | standard | plan Toshiba (exact) |

---

### Circuits intégrés de la carte harmony Sega Super Prologue 21 (Roland 01-HR-SE)

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| DSP audio spécifique Roland RSP2 (Ricoh RF5C332), QFP 100 broches, best-effort | `RF5C332` (unité A signaux, B alimentation) | `QFP-100_14x20mm_P0.65mm_RF5C332` | corps PQFP standard | broches d'après les notes de service du Roland VS-880EX ; corps 14 x 20 mm, pas de 0.65 mm déduit de photos ; fiche technique maison dans `docs/datasheets/` |
| DSP d'effets spécifique Roland ESP2 (Toshiba TC170C140AF-003), QFP 144 broches, best-effort | `TC170C140AF-003` (unité A signaux, B alimentation) | `QFP-144_28x28mm_P0.65mm_TC170C140AF-003` | corps PQFP standard | broches d'après deux plans du VS-880EX ; corps 28 x 28 mm, pas de 0.65 mm déduit de photos ; fiche technique maison dans `docs/datasheets/` |
| Microcontrôleur Hitachi H8/3040 (HD6433040F, FP-100B) | `HD6433040F` | `Package_QFP:LQFP-100_14x14mm_P0.5mm` standard | standard | manuel matériel du H8/3040 (exact) ; le vrai boîtier fait 2.7 mm d'épaisseur |
| Circuit de reset Mitsubishi M51953AFP, SOP-8 8P2S-A | `M51953AFP` | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | fiche technique Renesas (exacte) ; l'empreinte convient aussi aux amplis op NEC uPC4570G2 et Mitsubishi M5218AFP |
| DRAM 256K x 4 Panasonic MN41C4256ASJ, SOJ-20 sur 26 positions | `MN41C4256ASJ` | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | fiche technique Panasonic (exacte) |
| DAC audio 18 bits NEC uPD63200GS, SOP-16 300 mil | `uPD63200GS` | `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` standard | standard | fiche technique NEC (corps de 5.6 mm, 0.3 mm plus large que le contour standard, même envergure) |
| ADC audio stéréo 16 bits AKM AK5345-VS, SOP-28, best-effort | `AK5345-VS` | `Package_SO:SOIC-28W_7.5x18.7mm_P1.27mm` standard | standard | aucune fiche technique de l'AK5345 n'existe en ligne ; brochage repris de son cousin 18 bits AK5340-VS (déduit), boîtier d'après le catalogue AKM |
| Triple inverseur non bufferisé Toshiba TC7WU04F, SOP8-P-1.27 | `TC7WU04F` | `SOP-8_3.1x5.0mm_P1.27mm` | VRML + STEP | fiche technique Toshiba (exacte) |
| Quadruple NAND Toshiba TC74HC00AF, SOP-14 EIAJ 5.3 mm | `74xx:74HC00` standard | `SOP-14_5.3x10.3mm_P1.27mm` | VRML + STEP | fiche technique Toshiba (exacte) |
| Doubles amplis op NEC uPC4570G2 / Mitsubishi M5218AFP, SOP-8 4.4 mm | ampli op double standard avec le brochage usuel, p. ex. `Amplifier_Operational:NJM4580` | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | fiches techniques NEC et Mitsubishi (exactes) |
| Oscillateur Seiko Epson SG-531P / SG-531PH monté en surface avec pattes formées | `Oscillator:SG-531` standard | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads` | VRML + STEP | fiche technique Epson (corps et positions des pattes exacts) ; portée des pattes d'après une photo de carte |
| EPROM UV ST M27C512-10F1 en FDIP28W, le DIP céramique à fenêtre de 600 mil (IC3, sur support) | `Memory_EPROM:27C512` standard | `Package_DIP:DIP-28_W15.24mm`, `_Socket` standard ; corps `CERDIP-28_W15.24mm_Window_M27C512` dans le repère du modèle DIP-28 standard, à empiler sur le support à sa hauteur | VRML + STEP : céramique en deux parties, fenêtre en quartz laissant voir la puce | fiche technique ST (FDIP28W, exacte) ; marquages du couvercle et disposition d'après une photo de carte |

---

### Circuits intégrés de la carte DSP Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| DSP d'effets Roland/BOSS LSP (Fujitsu MB87837, R15239206), QFP 80 broches, best-effort | `MB87837` (unité A signaux, B alimentation) | `QFP-80_14x20mm_P0.8mm_MB87837` | VRML + STEP, marqué comme sur la carte | broches d'après les notes de service Roland SC-8820 / SC-88Pro ; corps 14 x 20 mm, pas de 0.8 mm mesuré sur une photo, hauteur supposée ; fiche technique maison dans `docs/datasheets/` |
| BOSS R00671467 = Hitachi H8/336 (HD6433368L07F) en FP-80A, boîtier best-effort | `R00671467` (unité A signaux, B alimentation) | `QFP-80_14x14mm_P0.65mm_FP-80A_R00671467` | VRML + STEP : corps FP-80A de 2.7 mm, marqué | manuel de la série Hitachi H8/338 (broches et FP-80A exacts) ; fiche technique maison dans `docs/datasheets/` |
| ADC audio stéréo 18/16 bits Sanyo LC7886M, MFP-24 | `LC7886M` | `SOP-24_8.4x15.8mm_P1.27mm` | VRML + STEP | fiche technique Sanyo EN 3510A (exacte) |
| DAC audio stéréo 16 bits NEC uPD6376GS, SOP-16 300 mil | `uPD6376GS` | `Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` standard | standard | fiche technique NEC (même corps P16GM-50-300B que l'uPD63200GS) |
| DRAM 256K x 4 Sharp LH64256BK-70, SOJ-26/20 | `LH64256BK-70` (dérivé de `MN41C4256ASJ`) | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | fiche technique Sharp (même composant et même boîtier que le MN41C4256ASJ ; Sharp numérote les 26 positions, correspondance dans la description du symbole) |
| Seiko Epson SG-531P 33.8688 MHz (768 x 44.1 kHz), pattes formées | `Oscillator:SG-531` standard | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads` ; réglez le modèle 3D sur `Oscillator_SG-531P_SMD_33.8688MHz.wrl` | VRML + STEP | comme le modèle 50 MHz, marquage modifié |

---

### Circuits intégrés de la carte module de sons Sega Super Prologue 21 (Roland 01-SE, cœur SC-88)

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Générateur de sons Roland XP (Fujitsu MBCS30109B, R15239239), QFP 160 broches, best-effort | `MBCS30109` (unité A signaux, B alimentation) | `QFP-160_28x28mm_P0.65mm_MBCS30109` | VRML + STEP, marqué comme sur la carte | broches d'après les notes de service Roland SC-88 et G-800 ; corps 28 x 28 mm déduit d'une photo, hauteur supposée ; fiche technique maison dans `docs/datasheets/` |
| Gate array Roland (NEC uPD65622GF-138-3B9, R00349690), QFP 80 broches, best-effort | `uPD65622GF-138` (unité A signaux, B alimentation) | `QFP-80_14x20mm_P0.8mm_uPD65622GF-138` | VRML + STEP, marqué | broches d'après les notes de service du SC-88 ; boîtier NEC P80GF-80-3B9 (exact) ; fiche technique maison dans `docs/datasheets/` |
| Microcontrôleur Hitachi H8/510 (HD6415108F10, FP-112 ; IC15 de la 01-SE, CPU du SC-88) | `HD6415108F` | `QFP-112_20x20mm_P0.65mm_Hitachi_FP-112` | VRML + STEP, marqué comme sur la carte | manuel matériel du H8/510 (broches et FP-112 exacts) ; les pastilles du PQFP-112 standard s'arrêtent avant le bout des pattes, d'où l'utilisation des pastilles EIAJ |
| ROM masque 16 Mbit NEC uPD23C16000, SOP-44 600 mil (ROM d'ondes IC4/6/7/8 de la 01-SE, marquées D23C16000JGX) | `uPD23C16000GX` | `SOP-44_13.2x27.8mm_P1.27mm` | VRML + STEP ; variante IC8 `SOP-44_13.2x27.8mm_D23C16000JGX-238` | fiches techniques NEC uPD23C16000W / L (exactes ; la version J n'est pas documentée, même brochage supposé) |
| Support DIP 42 broches, 600 mil, à cadre ouvert (IC10, IC11, IC13 de la 01-SE) | (avec le composant) | `Package_DIP:DIP-42_W15.24mm_Socket` standard ; réglez le modèle 3D sur `DIP-42_W15.24mm_Socket_Open.wrl` | VRML + STEP | modélisé d'après le support DIP-28 de KiCad (le modèle « support » DIP-42 standard est un corps de puce) |
| EPROM UV 4M Toshiba TC574200D-10, CERDIP-40 600 mil à fenêtre (IC10 de la 01-SE, dans le support 42 broches) | aucun (le support porte les broches du schéma ; la broche N de la puce se trouve dans le trou N+1) | (dans le support) `CERDIP-40_W15.24mm_Window_TC574200D` comme second modèle avec un décalage de (0, -2.54, 4) | VRML + STEP : céramique en deux parties, fenêtre en quartz, marquage du couvercle | plan de contour Toshiba WDIP40-P-600B (exact) ; marquage d'après une photo de carte |
| SOP-20 EIAJ 300 mil, corps de 5.3 mm (IC12 de la 01-SE, le DAC audio) | (avec le symbole du composant) | `SOP-20_5.3x12.6mm_P1.27mm` | VRML + STEP | pas et envergure des pattes de 8.3 mm d'après une photo de carte ; corps EIAJ typique, non mesuré |
| Réseau de 4 résistances à puce, pattes en aile de mouette, 8 pattes à 1.27 mm, corps de 1.9 x 6.1 mm (RA1-RA6 de la 01-SE), fabricant inconnu | `Device:R_Pack04` standard | `R_Array_GullWing_4x_1.9x6.1mm_P1.27mm` | VRML + STEP | ESTIMÉ d'après une photo de carte |

---

### Circuits intégrés de la carte module de sons Sega Super Prologue 21 (Roland 02-SE)

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Roland R00677245 'RHR-2342' = Fujitsu MB87B105PF, XP en seconde source (IC5 de la 02-SE), QFP 160 broches, best-effort | `R00677245` (unité A signaux, B alimentation) | `QFP-160_28x28mm_P0.65mm_R00677245` | VRML + STEP, marqué comme sur la carte | brochage de l'XP, d'après les notes de service Roland G-800 ; pastilles identiques à celles de l'XP ; fiche technique maison dans `docs/datasheets/` |

---

### Composants de l'unité d'E/S (Denon GU-2902-2) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Double USART Fujitsu MB89371A(H) (deux voies 8251A), QFP 48 broches | `MB89371A` | `QFP-48_12x12mm_P0.8mm_MB89371A` | VRML + STEP, marqué comme sur la carte | broches d'après une fiche de circuit MB89371APF ; boîtier Fujitsu FPT-48P-M16 (correspond à la carte, sans être nommé par aucune source) |
| 2 prises RCA empilées, coudées (CN921) | `Connector:Conn_Coaxial` standard x2 ou un connecteur 3 broches | `RCA_Jack_2x1_Stacked_SameSky_RCJ-22_Horizontal` | VRML + STEP | plan Same Sky RCJ-22 (exact) |
| Prises RCA 2 x 2, coudées (CN923) | (comme ci-dessus) | `RCA_Jack_2x2_Stacked_Switchcraft_PJRAS2X2S01_Horizontal` | VRML + STEP (noir, comme sur la carte) | Switchcraft Bulletin 535 (exact) |
| Mini-DIN 4 broches (S-vidéo), coudé, blindé (CN922 et CN924, soit deux) | `Connector:Mini-DIN-4` standard | `MiniDIN-4_SameSky_MD-40SM_Horizontal` | VRML + STEP | implantation Same Sky MD-40SM antérieure à 2022 (exacte) |
| Embase DIN 8 broches (de remplacement pour CN925) | `Connector:DIN-8` standard | `DIN-8_262deg_SameSky_SDS-80J` | VRML + STEP | fiche technique Same Sky SDS-J (exacte) |
| SRAM 128K x 8 en SOP-32 525 mil (Samsung KM681000BLG, Toshiba TC518129CFWL, Epson SRM20100LM sur la GU-2824-3) | (symbole du composant) | `SOP-32_11.3x20.5mm_P1.27mm` | VRML + STEP, un neutre et trois marqués | pastilles standard ; corps typique 525 mil |
| Corps 3D pour des empreintes standard qui n'en fournissent pas : JST PHD B28B-PHDSS (vertical) et S26B-PHDSS (entrée latérale), et une prise modulaire blindée à 6 positions sur `RJ12_Amphenol_54601-x06_Horizontal` | | empreintes standard ; réglez le modèle (`JST_PHD_...`, `RJ11_6P_Shielded_17.6x17.0x15mm`) | VRML + STEP | catalogue JST PHD (exact) ; la prise d'après la photo de la carte (estimée) |
| Corps marqués pour des empreintes standard : H8/3003 (FP-112 ; lot 6A3 de la GU-2902-2, `_4J1` de la GU-2824-3), MB89363BH (`PQFP-80_14x20mm_P0.8mm`), CAT28C64BP (`DIP-28_W15.24mm`), TMS27C010A à fenêtre dans un support DIP-32 | | (empreinte standard ou de la bibliothèque ; réglez le modèle) | VRML + STEP | plans Hitachi, Fujitsu FPT-80P-M06 (candidat), Catalyst et TI ; marquages d'après la photo de la carte |
| Corps de ROM étiquetés ou marqués des cartes de la Super Prologue 21, 19 en tout : les puces des cartes harmonie, son, E/S, carte ROM et modem, et le BIOS | | (empreinte standard ou de la bibliothèque ; réglez le modèle, liste dans `docs/components.md`) | VRML + STEP | étiquettes redessinées en caractères simples d'après des photos des cartes, sans emblèmes de fabricants |

---

### Composants de la carte principale (837-11814) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| CN1, le connecteur de cartouche non monté : 2 x 67 au pas de 1.0 mm sur quatre colonnes décalées, ouverture de détrompage de 8 mm, trous et fentes de fixation | (symbole de connecteur) | `Sega_Cartridge_Slot_2x67_P1.00mm_Staggered_SP21_CN1` | | mesuré sur une photo de carte (grille de trous, rms 0.02 / 0.06 mm) ; pastilles estimées |
| CN11, une empreinte de 100 trous non montée : 2 x 50 à 1.0 mm sur quatre colonnes espacées de 1.5 mm, deux découpes en trou de serrure | (symbole de connecteur) | `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11` | | mesuré sur une photo de carte ; pastilles estimées |
| Sega 315-5746 (PLL d'horloge de la Saturn), 28 pattes et 6 languettes, environ 7 x 7 mm | (symbole du composant) | `QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746` | VRML + STEP, marqué | ESTIMÉ d'après une photo de carte ; aucun plan n'existe |
| Hitachi TTP-50D TSOP-II-50 400 mil (HM5241605TT17S, IC3 / IC4 / IC11) | (symbole du composant) | `TSOP-II-50_10.16x20.95mm_P0.8mm_Hitachi_TTP-50D` | VRML + STEP, un neutre et un marqué | fiches techniques Hitachi HM5241605 (exactes) ; pastilles TSOP-II de KiCad |
| Hitachi CP-40DA SOJ-40 400 mil (HM514270CJ7 IC19 ; Hyundai HY514260B JC-70 IC31 / IC32 / IC38) | (symbole du composant) | `SOJ-40_10.16x25.8mm_P1.27mm_Hitachi_CP-40DA` | VRML + STEP, un neutre et deux marqués | fiche Hitachi HM514270C (exacte), le Hyundai JC y étant compris ; pastilles SOJ de KiCad |
| Oscillateur CMS Epson SG-615P (X201 19.6608 MHz, X202 8.0000 MHz) | `Oscillator:SG-615` standard | `Oscillator_SeikoEpson_SG-615P` | VRML + STEP, un neutre et deux marqués | catalogue Epson (exact, avec les pastilles préconisées par Epson) |
| Hitachi FP-64 / FP-64B QFP-64 14 x 20 (HD404920FS = Sega SMPC 315-5744, IC9, dont les mesures correspondent à un FP-64) | (symbole du composant) | `QFP-64_14x20mm_P1.0mm_Hitachi_FP-64`, `..._FP-64B` | VRML + STEP, neutre ; le 315-5744 marqué sur FP-64 | Hitachi data book #U76 (exact) ; FP-64 retenu d'après l'envergure des pattes sur la photo de la carte |
| Embase blindée coudée 3M MDR série 102, 50 positions (demi-pas ; candidat pour CN501 / CN502) | `Connector_Generic:Conn_02x25_Odd_Even` standard | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` | VRML + STEP (simplifié) | 3M TS-0531-B (exact) ; les pattes de la carte elle-même n'ont pas été observées |
| Filtres CEM CMS orange à 3 bornes (EM2-EM35) | `Device:Filter_EMI_C` standard | `Filter_EMI_3Pin_SMD_P2.50mm_SP21` | VRML + STEP | ESTIMÉ d'après la photo ; composant non identifié |
| Corps marqués pour des empreintes standard : Sega 315-5688 / 315-5883 / 315-5890-02 / 315-5687 (YMF292-F) / 315-5778, ROM masque MPR-17450A (DIP-42) et MPR-17149/50/51 (SOP-44), Hitachi SH-2 HD6417095 (FP-144J), SH-1 HD6437097F (FP-112), YGR019B (FP-168), LSI L64111QC-30, WD33C93BJM (PLCC-44), Sony CXD1175AM / CXA1645M (SOP-24P-L01) | | (empreinte standard ou de la bibliothèque ; réglez le modèle) | VRML + STEP | plans Hitachi, Renesas et Sony quand ils existent, tailles EIAJ / JEDEC typiques pour les puces spécifiques Sega ; marquages d'après la photo de la carte |
| Corps 3D pour des empreintes standard dont les modèles manquent à cette installation de KiCad : JST PHD B18B (vertical), S16B / S18B (entrée latérale) ; JST VH B2P-VH (naturel et orange) ; un DIP-18 neutre ; une embase box header IDC 2 x 25 à verrous sur `IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical` ; un MC68EC000FN12 marqué sur `PLCC-68_24.2x24.2mm_P1.27mm` et un Sharp PQ30RV21 sur `TO-220-4_Horizontal_TabDown` | | empreintes standard ; réglez le modèle (même nom que le modèle standard, ou `PLCC-68_24.2x24.2mm_MC68EC000FN12`, `TO-220-4_Horizontal_TabDown_PQ30RV21`) | VRML + STEP | catalogue JST PHD (exact) ; PLCC et TO-220 JEDEC typiques ; l'embase à verrous générique ; marquages d'après la photo de la carte |

---

### Composants du modem TDK (EAAB0711-3 / P150 B) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Contrôleur de modem Rockwell C39R/U (C4000-13, U14), PLCC-84 | (symbole du composant) | `PLCC-84_29.3x29.3mm_P1.27mm_LongPads` | VRML + STEP, marqué comme sur la carte, sans l'emblème du fabricant | corps JEDEC MO-047 ; pastilles allongées jusqu'aux congés de soudure mesurés sur une photo de carte |
| Pompe de données de modem Rockwell RC144DPi (R6645-20, U15), PLCC-68 | (symbole du composant) | `PLCC-68_24.2x24.2mm_P1.27mm_LongPads` | VRML + STEP, marqué comme sur la carte | comme ci-dessus |
| Transformateur de ligne TDK A10-01, CMS, 10 pieds en aile de mouette (T1) | (symbole du composant) | `Transformer_TDK_A10-01_SMD-10_P2.54mm` | VRML + STEP, marqué | ESTIMÉ d'après une photo de carte (pieds mesurés ; hauteurs estimées) |
| Corps marqués pour les SOP du modem : Hitachi HD74HC08FP (5J1T ; U3 et deux autres) et HD74HC00FP (5G1T) sur `SOP-14_5.3x10.3mm_P1.27mm`, Samsung KM62256CLG-7L (U10) sur `SOP-28_8.4x18.16mm_P1.27mm` standard, Atmel AT24C02N (U8) sur `SOP-8_4.4x5.0mm_P1.27mm` | | (empreinte de la bibliothèque ou standard ; réglez le modèle) | VRML + STEP | corps EIAJ / JEDEC typiques ; marquages d'après la photo de la carte |
| Corps 3D pour des empreintes de remplacement : quartz KDK 35.251 MHz (Y1, sur `Oscillator_SMD_Fordahl_DFAS11-4Pin_7.0x5.0mm`), quartz KDS 9.830 MHz (Y2, sur `..._SeikoEpson_SG8002JC-4Pin_10.5x5.0mm`), prise 6P4C gris foncé non blindée (J3 / J4, sur `RJ25_Wayconn_MJEA-660X1_Horizontal`), boîtier scellé bleu (Z1, sur `Relay_SPDT_Omron_G6E`) | | empreintes standard ; réglez le modèle (`Crystal_SMD_KDK_35.251_OnDFAS11`, `Crystal_SMD_KDS_9.830_OnSG8002JC`, `ModularJack_6P4C_Unshielded_DarkGrey_OnMJEA-660X1`, `Relay_Box_Blue_7.4x14.2x10mm_OnG6E`) | VRML + STEP | ESTIMÉ d'après une photo de carte |

---

### Composants de la carte principale A (837-11135 'SATURN FOR KARAOKE') de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| CN1, une embase noire pour bord de carte : 70 contacts par paroi à 1.27 mm (140 au total) sur 72 positions avec un détrompeur central, pattes sur quatre rangées décalées | (symbole de connecteur) | `CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey` | VRML + STEP | positions, détrompeur et rangée de pattes avant mesurés sur une photo de carte ; rangées de pattes cachées supposées, pastilles estimées |
| Corps marqués pour les lots de cette carte sur les boîtiers de la 837-11814 : Sega 315-5690 (VDP2, PQFP-160), 315-5688 9502, 315-5687 9501 (YMF292-F), 315-5778 9503, 315-5744 5A3 (FP-64), MC68EC000FN12 0F90A (PLCC-68), Panasonic MN414270SJ-08 (SOJ-40), NEC uPD4502161G5-A12 (TSOP-II-50), HM5241605TT17S avec la ligne de lot non lue, Epson SRM20257LLM sur `SOP-28_8.4x18.16mm_P1.27mm` standard | | (empreinte standard ou de la bibliothèque ; réglez le modèle) | VRML + STEP | boîtiers comme ceux de la 837-11814 ; marquages d'après une photo de carte à 5.4 px/mm, caractères illisibles omis |
| Corps neutres : un DIP-42 plastique de 54.8 mm avec deux creux d'éjecteur (IC7), PQFP-168 et FP-144J (IC10, IC1 / IC2), la PLL 315-5746 (IC20) | | (empreinte standard ou de la bibliothèque ; réglez le modèle) | VRML + STEP | comme les corps marqués ; longueur du DIP-42 d'après la photo |

---

### Composants de la carte SCSI / audio MPEG GU-2825-1 (Denon, version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| B401, une fiche noire pour bord de carte à cheval sur le bord : le pendant du CN1 de la 837-11135, 70 contacts par face à 1.27 mm sur 72 positions avec un détrompeur central, pastilles CMS sur les deux faces numérotées comme celles de l'embase | (symbole de connecteur) | `CardEdge_Plug_2x70_P1.27mm_Straddle_CentreKey` | VRML + STEP | positions et détrompeur mesurés sur une photo de carte ; les pastilles se trouvent sous le boîtier et sont estimées |
| CN702A, un connecteur carte à carte vertical noir 2 x 35 à 1.27 mm (le pendant du CN702B de la GU-2825-2) | (symbole de connecteur) | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` (plus bas) ; réglez le modèle sur `BtoB_2x35_P1.27mm_Vertical_Housing_Black` | VRML + STEP | rangée de pattes et boîtier d'après la photo, identiques à ceux du CN702B ; son dessus n'a pas été observé |
| CN12A, une embase femelle marron 2 x 19 à 2.0 mm, à entrée par le dessus (le même composant que le CN12B de la GU-2825-3), et la rangée vide de 22 trous à 1.778 mm devant elle | (symbole de connecteur) | `PinSocket_2x19_P2.00mm_Vertical_AB` et `SIP-22_P1.778mm` (plus bas) | VRML + STEP (`PinSocket_2x19_P2.00mm_Vertical_Brown`) | les ouvertures, 19 par rangée à 2.0 mm, d'après la photo ; les 22 trous forment un emplacement distinct, un seul vu ouvert |
| CN17A, un JST ZH B15B-ZR orange (15 circuits, 1.5 mm, entrée par le dessus ; KiCad en fournit jusqu'au B12B) | (symbole de connecteur) | `JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical` | VRML + STEP | pastilles et contour ZH de KiCad étendus à 15 ; hauteur de montage de 5.6 mm selon JST |
| CN705, une embase à collerette marron 2 x 19 à 2.0 mm, pastilles A1-A19 / B1-B19 avec A1 à droite comme sur la sérigraphie | (symbole de connecteur) | `BoxHeader_2x19_P2.00mm_Vertical_AB` | VRML + STEP | rangées de broches et collerette d'après la photo, hauteur estimée |
| CN9A, une embase noire 2 x 25 à verrous d'éjection à 2.54 mm (le bus SCSI), 14 mm de haut | (symbole de connecteur) | `IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical` standard ; réglez le modèle sur `IDC-Header_2x25_P2.54mm_Latch_Vertical_H14_Black` | VRML + STEP | pas, rangées, hauteur, largeur et les trois fentes de paroi d'après la parallaxe de la photo ; verrous dessinés fermés |
| Corps marqués pour les lots de cette carte sur les boîtiers de la 837-11814 : WD33C93BJM 9432 E (PLCC-44), L64111QC MAD-UD2 (QFP-100, sans '-30'), MB89371AH 9421 Z44 (QFP-48), MB89363BH 9442 K19 (QFP-80, 0.8 mm), SG-615P 19.6608 / 8.0000 MHz lot 4440A, Sony CXD1175AM avec la ligne de lot non lue et un SOP-24 Sony neutre ; Toshiba TC74ACT541F 9443H sur le `SOP-20_5.3x12.6mm_P1.27mm` de tbd, National 74ACTQ543 P47AB sur `SOIC-24W_7.5x15.4mm_P1.27mm` standard, Hitachi HD74AC138FP / AC04FP / AC08FP lot 4G1T sur `SOIC-16W_5.3x10.2mm` standard et `SOP-14_5.3x10.3mm` de tbd | | (empreinte standard ou de la bibliothèque ; réglez le modèle) | VRML + STEP | boîtiers comme ceux de la 837-11814 ou typiques des fabricants ; marquages d'après une photo de carte à 16 px/mm, caractères illisibles omis |

---

### Composants de la carte ROM GU-2825-2 (Denon, version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| CN702B, une embase carte à carte verticale noire 2 x 35 à 1.27 mm (vers le CN702A de la GU-2825-1), pattes à 2.54 mm décalées sur quatre rangées | (symbole de connecteur) | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` | VRML + STEP (`BtoB_2x35_P1.27mm_Vertical_Socket_Black`) | pas des contacts et rangées, rangée de pattes visible et boîtier d'après les photos des deux cartes ; les trois rangées de pattes cachées supposées |
| RAX1 / RAX2, réseaux de résistances SIP-9 bleus à 1.778 mm (0.07 in) posés à plat | (symbole de réseau de résistances) | `R_Array_SIP9_P1.778mm_Flat` | VRML + STEP | pas, rangée de broches et corps d'après la photo ; broches cachées sous un condensateur comptées d'après la longueur du corps |
| CN911, une embase rouge 3 voies à entrée latérale 2.5 mm, dont la carte numérote les broches à l'inverse du S3B-XH-A de JST | (symbole de connecteur) | `JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal_ReverseNumbered` | modèle S3B-XH-A standard | pastilles du S3B-XH-A de KiCad avec une numérotation 3-2-1 |
| Corps pour cette carte : Hitachi HD74HC541FP 4F2T (SOP-20), un Toshiba SOP-20 neutre, TC74ACT541F avec le lot partiellement lu et HD74AC138FP avec le lot non lu sur des pastilles tbd / standard ; corps de remplacement pour sa pièce noire à deux bornes (X703, sur `Crystal_SMD_HC49-SD`), des condensateurs moulés noirs (sur `CP_EIA-7343-31_Kemet-D`), des inductances moulées (sur `L_2010_5025Metric` / `L_1812_4532Metric`) et un filtre tubulaire marron (sur le `Filter_EMI_3Pin_SMD_P2.50mm_SP21` de tbd) | | (empreinte de la bibliothèque ou standard ; réglez le modèle) | VRML + STEP | marquages et tailles d'après une photo de carte à ~17 px/mm ; caractères illisibles omis |

---

### Composants de la carte arrière GU-2825-3 (Denon, version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| CN12B, une embase femelle marron 2 x 19 à 2.0 mm, à entrée par le dessus, pastilles A1-A19 / B1-B19 comme sur sa sérigraphie | (symbole de connecteur) | `PinSocket_2x19_P2.00mm_Vertical_AB` | VRML + STEP (`PinSocket_2x19_P2.00mm_Vertical_Brown`) | 19 ouvertures par rangée et boîtier d'après la photo, hauteur estimée |
| IC67, une simple rangée vide de 22 trous métallisés à 1.778 mm (0.07 in) | (symbole du composant) | `SIP-22_P1.778mm` | aucun (emplacement vide) | trous, pas et contour d'après la photo |
| CN18, une embase DB-25 femelle, et CN19, une DE-9 mâle, coudées, verrous de carte alignés avec la rangée de broches arrière, rangée avant à 6.5 mm du bord de la carte | (symbole de connecteur) | `DSUB-25_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm`, `DSUB-9_Pins_..._EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm` | VRML + STEP | verrous, bord de carte et numéros des broches d'extrémité d'après la photo ; grille de broches, collerette et blindage standard |
| CN707 / CN708, embases coudées half-pitch 50 avec platines de pied rivetées et isolant à dessus ouvert | (symbole de connecteur) | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` (plus haut) ; réglez le modèle sur `Connector_HalfPitch50_RA_OpenTop_OnMDR102-50` | VRML + STEP | entraxe des rivets (46.4 / 46.8) et les deux rangées de pattes arrière d'après la photo, qui correspondent aux pastilles 3M ; collerette au bord de la carte, 6.8 mm en avant des rivets |
| Corps pour cette carte : Maxim MAX202CSE avec le code de date non lu (sur `SOIC-16_3.9x9.9mm_P1.27mm` standard), une diode SMA noire marquée 'B72' (sur `D_SMA`), un fusible CMS blanc de 6.3 x 2.5 mm (sur `Fuse_2920_7451Metric`, qui ne fournit aucun modèle) et un réseau SIP-11 noir debout (sur `R_Array_SIP11`) | | empreintes standard ; réglez le modèle (`SOIC-16_3.9x9.9mm_MAX202CSE_DateUnread`, `D_SMA_B72`, `Fuse_SMD_White_6.3x2.5mm_OnFuse_2920`, `R_Array_SIP11_Standing_Black`) | VRML + STEP | tailles, couleurs et marquages d'après la photo |

---

### Composants de la carte vidéo GU-2826-1 (Denon, version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| CN921A / B et CN923A-D, prises RCA simples coudées (noires), contact central à l'arrière, une cosse de masse sur le côté | (symbole de connecteur) | `RCA_Jack_Single_Horizontal_SideLug` | VRML + STEP (`RCA_Jack_Single_Horizontal_SideLug_Black`) | trous du contact central, lames des cosses et boîtiers d'après la photo après correction de la parallaxe ; hauteurs estimées |
| CN922, un mini-DIN 4 dont le blindage est mis à la masse par une languette à l'arrière, soudée dans un L de cuivre | (symbole de connecteur) | `MiniDIN-4_Horizontal_RearTab` | VRML + STEP (`MiniDIN-4_Horizontal_RearTab_Black`) | le L d'après la photo ; broches et pattes du blindage cachées, reprises du MD-40SM |
| CN920, une embase DE-9 femelle, coudée, verrous de carte à 7.96 mm du bord de la carte | (symbole de connecteur) | `DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset5.12mm_Housed_MountingHolesOffset7.96mm` | VRML + STEP | verrous et bord de carte d'après la photo ; rangées de broches supposées alignées avec les verrous, comme sur la GU-2825-3 |
| LF901 / LF902, filtres en bloc marron à 4 bornes | (symbole du composant) | `Filter_4Pin_Block_P5.00x3.50mm` | VRML + STEP (`Filter_4Pin_Block_Brown_7.0x5.2mm`) | corps et une rangée de pattes d'après la photo, l'autre rangée estimée ; composant non identifié |
| IC901, un contour de sérigraphie sans pastilles (rien de monté) | | `Outline_Silk_3.3x8.0mm_NoPads` | aucun | contour d'après la photo |
| Corps pour cette carte : condensateurs film trempés brun-rouge couchés à plat (sur `C_Rect_L7.0mm_W3.5mm_P5.00mm` standard), un condensateur trempé arrondi basculé hors de l'empreinte `C_Disc_D5.0mm_W2.5mm_P2.50mm`, des straps de fil nu (sur les empreintes `R_Axial_DIN..._P5.08` à `P20.32mm` standard) | | empreintes standard ; réglez le modèle (`C_Film_Dipped_RedBrown_BentFlat_OnC_Rect_P5.00mm`, `..._BentFlat_Lean_OnC_Rect_P5.00mm`, `C_Dipped_RedBrown_BentFlat_OnC_Disc_P2.50mm`, `Jumper_Wire_Bare_OnR_Axial_P5.08mm` ... `P20.32mm`) | VRML + STEP | positions et tailles d'après la photo après correction de la parallaxe |

---

### Composants de la carte de mixage GU-2831-1 (Denon, version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| JK001 / JK004 / JK005 / JKX1 / JKX2, paires de RCA empilées (noires, 18.0 x 13.5 x 27.5 mm) | (symbole de connecteur) | `RCA_Jack_2x1_Stacked_Horizontal_Black_18.0x13.5mm` | VRML + STEP | boîtier, hauteur et cosses arrière d'après la photo ; broches cachées, celles du RCJ-22 conservées |
| Corps pour cette carte : Toshiba TC9273F-004 (sur `SOP-28_8.4x18.16mm_P1.27mm` standard, qui convient au SOP28-P-450-1.27 de 450 mil), la prise verte « key control » (sur le `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal` de tbd), des potentiomètres de niveau gris-bleu à axe fendu (sur `Potentiometer_Alps_RK09K_Single_Horizontal` standard), un commutateur DIP type piano bleu (sur `SW_DIP_SPSTx08_Piano_10.8x21.88mm_W7.62mm_P2.54mm` standard) | | empreintes standard ou de la bibliothèque ; réglez le modèle (`SOP-28_8.4x18.16mm_TC9273F-004_LotUnread`, `Jack_3.5mm_Green_OnSTX-3120-3B`, `Potentiometer_BlueGrey_SlottedShaft_OnRK09K`, `SW_DIP_SPSTx08_Piano_Blue`) | VRML + STEP | TC9273F d'après la fiche technique Toshiba avec le marquage tiré de la photo ; le reste dimensionné et coloré d'après la photo, broches calées sur celles des pastilles |
| Corps pour l'IC64 de la GU-2825-3 : Hitachi HD74HC14FP lot 4F2T (sur le `SOP-14_5.3x10.3mm_P1.27mm` de tbd) | | réglez le modèle `SOP-14_5.3x10.3mm_HD74HC14FP_4F2T` | VRML + STEP | marquage lu sur la photo in situ de la GU-2831-1, où la carte se trouve par-dessus |

---

### Composants de la carte de la plaque frontale GU-2821-2 (Denon, version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| RL301, un relais de signal NEC EA2-12 DPDT (orange) | (symbole de relais) | `Relay_DPDT_NEC_EA2` | VRML + STEP (`Relay_DPDT_NEC_EA2-12_Orange`) | fiche technique NEC TOKIN EA2 (août 2002) ; couleur et marquage d'après la photo |
| LF011 et son jumeau, blocs verts à 3 sections avec ajusteurs fendus gris foncé (filtres LC réglables DÉDUITS) | (symbole du composant) | `Filter_Adjustable_3x_Block_8.4x26.2mm_P8.40mm` | VRML + STEP (`Filter_Adjustable_3x_Block_Green_8.4x26.2x12mm`) | corps, hauteur et ajusteurs d'après la photo ; broches cachées, supposées ; composant non identifié |

---

### Composants de la carte des volumes de façade GU-2831-3 (Denon, version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Corps pour cette carte : potentiomètres de façade sarcelle '103B' à axe en D métallique et ajustables bleus '103B' dans des cadres en métal plié à axe moleté (tous deux sur `Potentiometer_Alps_RK09K_Single_Horizontal` standard), l'interrupteur à poussoir à accrochage crème / bleu avec son ressort (sur `SW_Push_2P1T_Toggle_CK_PVA1xxH1xxxxxxV2` standard), l'interrupteur à glissière métallique avec deux trous dans son boîtier (sur `SW_E-Switch_EG1224_SPDT_Angled` standard), des perles trempées orange-brun (sur `R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal` standard) | | empreintes standard ; réglez le modèle (`Potentiometer_Teal_103B_DShaft_OnRK09K`, `Potentiometer_Blue_103B_KnurledShaft_Framed_OnRK09K`, `SW_Push_Latching_CreamBlue_Spring_OnPVA1`, `SW_Slide_Metal_TwoHoles_OnEG1224`, `Bead_Dipped_OrangeBrown_L7.0mm_OnR_Axial_P7.62mm`) | VRML + STEP | tailles, couleurs et marquages d'après la photo ; broches calées sur celles des pastilles |

---

### Composants du module DC-DC Yamaha XR650 (version A) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Corps pour ce module : le bloc Yamaha PCD-2012 'DC-DC CONVERTER' avec son étiquette (sur `Converter_DCDC_TRACO_THN30-xxxx_THT` standard, broches cachées), l'inductance à tambour noire '151' (sur `L_Bourns_SDR0604` standard, qui ne fournit aucun modèle), et des composants MiniMELF aux couleurs de la photo (diodes noires et en verre sur `D_MiniMELF`, résistances fauves sur `R_MiniMELF_MMA-0204`) | | empreintes standard ; réglez le modèle (`Converter_DCDC_Yamaha_PCD-2012_OnTHN30`, `L_Drum_Black_D5.6mm_151_OnSDR0604`, `D_MiniMELF_Black`, `D_MiniMELF_Glass`, `R_MiniMELF_Tan`) | VRML + STEP | tailles, couleurs et marquages d'après la photo ; hauteur et broches du bloc supposées |
| Corps des ajouts après coup : une boucle de fil noir isolé (JWX1 de la GU-2831-1, sur `R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal` standard) et un condensateur bleu D5 x 11 couché à plat (C1X8 de la GU-2825-1, sur `CP_Radial_D5.0mm_P2.50mm` standard) | | empreintes standard ; réglez le modèle (`Jumper_Wire_Insulated_Loop_Black_OnR_Axial_P5.08mm`, `CP_Blue_D5.0x11mm_LyingFlat_OnCP_Radial_D5.0mm_P2.50mm`) | VRML + STEP | d'après les photos des cartes |

---

### Composants de la carte fille CD 838-10834 (version A), du bloc d'alimentation et du 'Saturn PSU' de la Sega Super Prologue 21

Corps simples réalisés à partir de photos peu nettes de 800 px.

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| 838-10834 : le connecteur de lecteur 2 x 50 à 1.0 mm avec son équerre (sur le `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11` de tbd), un corps carte à carte 2 x 50 à 0.8 mm neutre (sur `Samtec_ERF8-050-XX.X-DV_2x50_P0.8mm_Socket` standard), un FP-112 neutre avec un logo de fabricant rond (sur l'empreinte Hitachi FP-112 de tbd) | | empreintes de la bibliothèque ou standard ; réglez le modèle (`Sega_Slot_2x50_P1.00mm_Black_Bracket`, `Samtec_ERF8-050_Plug_Plain_Black`, `QFP-112_20x20mm_Hitachi_FP-112_RoundLogo`) | VRML + STEP | tailles d'après la photo |
| Bloc d'alimentation : un relais noir de 10.6 x 25 x 14.7 (sur `Relay_SPDT_Omron_G2RL-1` standard), un disque de varistance olive rabattu par-dessus le bord (sur `RV_Disc_D15.5mm_W5.4mm_P7.5mm`), des corps VH noirs et blancs avec seulement les broches montées (sur les empreintes VH standard), un connecteur 2 broches noir à collerette (sur `JST_VH_B2P3-VH`), des condensateurs trempés orange couchés à plat ou rabattus et une résistance fauve debout avec une gaine verte | | empreintes standard ; réglez le modèle (`Relay_Black_10.6x25x14.7mm_OnG2RL-1`, `Varistor_Olive_D18mm_Bent_OnRV_Disc_P7.5mm`, `JST_VH_B5P-VH_1x05_P3.96mm_Vertical_Black_Pins135`, `JST_VH_B2P3-VH_1x02_P7.92mm_Vertical_Black` / `_White`, `JST_VH_B4P-VH_1x04_P3.96mm_Vertical_White_Pins14`, `Connector_2Pin_Flanged_Black_OnB2P3-VH`, `C_Dipped_Orange_Flat_OnC_Disc_P5.00mm`, `C_Disc_Orange_BentOver_OnC_Disc_P5.00mm`, `R_Axial_Upright_Tan_GreenSleeve_OnP2.54mm`) | VRML + STEP | tailles et couleurs d'après les photos |
| Saturn PSU : une self de ligne verticale à bobine séparée (sur Bourns 8100 standard), le transformateur à ruban jaune (sur Wuerth 750343373 standard), le petit dissipateur plié en L et la plaque pliée en Z (sur les pastilles AAVID TO-263 / Stonecold HS-132 standard telles que placées), un disque Y bleu couché à plat | | empreintes standard ; réglez le modèle (`Choke_SplitBobbin_Yellow_OnBourns_8100`, `Transformer_YellowTape_22.5x17.5mm_OnWuerth_750343373`, `Heatsink_Bent_L_Small_OnAAVID_573300D00010G`, `Heatsink_Bent_Z_Plate_OnStonecold_HS-132`, `C_Disc_Blue_Flat_OnC_Disc_P5.00mm`) | VRML + STEP | tailles d'après la photo ; dissipateurs construits selon le placement du relevé |

---

### Composants de l'unité d'affichage Denon GU-2902-1 (version B) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| `Denon_GU-2902-1_Meter_LED_Holder_3x11` : le support noir de LED de vumètre 3 x 11, 67.4 x 40.8 x 9.7 mm, en pièce sans pastilles (corps seul) dont le corps 3D porte les dômes de LED dans ses fenêtres | | `Denon_GU-2902-1_Meter_LED_Holder_3x11` | VRML + STEP | contour et fenêtres d'après une image vidéo, ramenés au niveau de la carte |
| Barres lumineuses LED rectangulaires de 21.3 x 6.2 x 5 mm, verte, rouge et vert pâle (sur `LED_Rectangular_W7.62mm_H4.55mm_P5.08mm_R3` standard), et un module 7 segments rouge à 3 chiffres de 0.56 pouce, 37.8 x 19 x 8 mm (sur `CA56-12EWA` standard, tourné de 90) | | empreintes standard ; réglez le modèle (`LED_LightBar_21.3x6.2x5mm_Green_OnRect7.62x4.55` / `_Red_` / `_PaleGreen_`, `Display_7Seg_3Digit_0.56in_37.8x19x8mm_Red_OnCA56-12`) | VRML + STEP | tailles et couleurs d'après la photo |

---

### Embase de manette Sega Saturn (telle que montée sur la carte du port manette SKC-1000 de la Sega Super Prologue 21)

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Embase de manette Saturn, 9 contacts à 2.0 mm, coudée, deux languettes de blindage `SH` ; le modèle est une seule embase, et `Sega_Saturn_Controller_Socket_Pair_P45.2mm` dessine le moulage double sur la première embase d'une paire | | `Sega_Saturn_Controller_Socket_1x09_P2.00mm_Horizontal` | VRML + STEP | pas, languettes, ouverture et bord de carte mesurés sur des photos ; perçages et pastilles choisis ici |

---

### Composants de la carte du lecteur CD (Hitachi JA00292 'MECHA PWB') de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Pilote CD 4 voies BTL ROHM BA6798S, SDIP-M24 avec ailette dissipatrice (1.778 mm, rangées espacées de 15.24, deux trous d'ailette de 4.2 mm) | | `SDIP-24_W15.24mm_P1.778mm_ROHM_SDIP-M24` | VRML + STEP, marqué | fiche technique ; trous d'ailette et marquage d'après des photos de carte |
| QFP-56, 10 x 10 mm, 0.65 mm (neutre, creux de repère de la broche 1) | | `QFP-56_10x10mm_P0.65mm` | VRML + STEP | nombre de pattes et envergure d'après une photo en gros plan ; pastilles comme le PQFP-52 MO-112 de KiCad |
| SSOP-16, 4.4 x 6.6 mm, 0.8 mm (classe ROHM SSOP-A16) | | `SSOP-16_4.4x6.6mm_P0.8mm` | VRML + STEP | catalogue de boîtiers ROHM et une photo de carte |
| Embase pour câble plat, 20 contacts à 1.0 mm sur deux rangées THT décalées, gris pâle | | `FFC_1x20_P1.00mm_THT_Staggered_Horizontal` | VRML + STEP | mesuré sur des photos ; hauteur supposée |
| Bobine ajustable blindée de 7 mm, broches 3 + 2 et deux pattes de boîtier `SH` | | `L_Shielded_Adjustable_7.4x7.4mm_P2.20x4.65mm` | VRML + STEP | points de soudure mesurés sur une photo ; hauteur supposée |
| Ajustables verticaux blancs à réglage latéral marqués 23L / 24T (sur `Potentiometer_Runtron_RM-063_Horizontal` standard), un Hitachi FP-64A QFP-64 avec l'emblème rond (sur `PQFP-64_14x14mm_P0.8mm` standard), un composant trempé brun couché à plat (sur `C_Disc_D7.5mm_W2.5mm_P5.00mm` standard), un connecteur FFC 16 voies 1.0 mm beige (sur `TE_1-84952-6_1x16-1MP_P1.0mm_Horizontal` standard) | | empreintes standard ; réglez le modèle (`Trimmer_6mm_Upright_White_23L_OnRM-063` / `_24T_`, `QFP-64_14x14mm_Hitachi_FP-64A_RoundLogo`, `CP_Dipped_Brown_8.5x3.2mm_Flat_OnC_Disc_P5.00mm`, `FFC_1x16_P1.00mm_Beige_OnTE_1-84952-6`) | VRML + STEP | tailles et couleurs d'après les photos |

---

### Composants de la carte modem Phylon (SKC-1000) de la Sega Super Prologue 21

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| PLCC-44 à pastilles longues (extrémités extérieures à ±9.45 mm) ; corps : Signetics P80C32IBAA avec son impression | | `PLCC-44_16.6x16.6mm_P1.27mm_LongPads` | VRML + STEP, marqué | extrémités des pastilles et marquage mesurés sur une photo de carte |
| Phylon 0202 et PHY115P-2 en PLCC-68 (sur `PLCC-68_24.2x24.2mm_P1.27mm_LongPads`) | | réglez le modèle (`PLCC-68_24.2x24.2mm_Phylon_0202`, `PLCC-68_24.2x24.2mm_Phylon_PHY115P-2`) | VRML + STEP, marqué | marquages mesurés sur une photo de carte |
| Éclateur à gaz à trois électrodes, Ø8 x 13 mm, couché à plat, trois pattes à 5.0 mm | | `GDT_3Electrode_D8.0mm_L13.0mm_P5.00mm_Horizontal` | VRML + STEP | corps mesuré sur des photos ; pattes déduites |
| Prise modulaire 6 positions à entrée latérale, broches de circuit à 1.27 mm sur deux rangées espacées de 2.54, grise, 13 mm de haut | | `ModularJack_6P6C_Horizontal_P1.27mm_Staggered` | VRML + STEP | pas d'après les légendes des broches de la carte ; corps mesuré sur des photos |
| Une seule empreinte SO pour corps de 3.9 et 5.3 mm : 8, 14 et 16 broches, pastilles de 3.6 mm de long, 12.0 mm de l'extérieur à l'extérieur | | `SO-8_3.9-5.3mm_P1.27mm_LongPads`, `SO-14_...`, `SO-16_...` | SOIC standard | mesuré sur une photo de carte |
| Barrettes à entrée latérale 2.0 mm avec fenêtres dessus, 13 voies beige et 6 voies blanche (sur JST PH de type S standard), un transformateur de ligne EI-30 couché à plat avec une bande de cuivre (sur `Transformer_CHK_EI30-2VA_1xSec` standard), un condensateur film trempé rouge (sur `C_Rect_L18.0mm_W5.0mm_P15.00mm_FKS3_FKP3` standard), une varistance à disque vert foncé (sur `RV_Disc_D12mm_W5mm_P7.5mm` standard), une perle trempée jaune (sur `R_0805_2012Metric` standard) | | empreintes standard ; réglez le modèle (`Header_1x13_P2.00mm_SideEntry_Windowed_Beige_OnJST_PH_S13B`, `Header_1x06_..._White_OnJST_PH_S6B`, `Transformer_EI30_LyingFlat_CopperBand_OnCHK_EI30-2VA`, `C_Film_Dipped_Red_18x4.5x12.5mm_OnC_Rect_P15.00mm`, `Varistor_Disc_DarkGreen_D10mm_W3mm_OnRV_Disc_P7.5mm`, `Bead_Dipped_Yellow_D3.6mm_Leaded_OnR_0805`) | VRML + STEP | tailles et couleurs d'après les photos |

---

### Tout ce qui touche au bagel

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Contrôleur de grille-pain Pericom PT8A2514A (minuterie, décongélation, réchauffage, bagel), DIP-8 | `PT8A2514A` | `Package_DIP:DIP-8_W7.62mm` standard | standard | fiche technique Pericom (exacte) |
| Dissipateur à emmanchement HS-11036 : un bagel nature, 110 x 36 mm | `HS-11036` ; `HS-11036_Thermal` pour SPICE | `Heatsink_Bagel_HS-11036_D110mm_H36mm` | VRML coloré + STEP | fiche technique maison dans `docs/datasheets/` (enveloppe nominale) |

---

### Couverts par la bibliothèque standard de KiCad

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| PSRAM QSPI 8 Mo APMemory APS6404L / ESP-PSRAM64H (extension du Teensy 4.1) | `Memory_RAM:APS6404L-SQRx-SN` standard | `Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` standard | standard | fiche technique (SOP-8 150 mil) |
| Quadruple buffer de bus TI SN74AHCT125N | `74xx:74AHCT125` standard | `Package_DIP:DIP-14_W7.62mm` standard | standard | fiche technique |
| Optocoupleur à trigger de Schmitt onsemi H11L1M | `Isolator:H11L1` standard | `Package_DIP:DIP-6_W7.62mm` standard | standard | fiche technique |
| Régulateur à découpage Recom R-78E5.0-0.5, SIP-3 | `Regulator_Switching:R-78E5.0-0.5` standard | `Converter_DCDC:Converter_DCDC_RECOM_R-78E-0.5_THT` standard | standard | fiche technique |
| Prise jack stéréo 3.5 mm Same Sky SJ1-3523N | `Connector_Audio:AudioJack3` standard | `Connector_Audio:Jack_3.5mm_CUI_SJ1-3523N_Horizontal` standard | standard | fiche technique |
| Supports DIP TE 2485264-2 (14) et 1-2199298-1 (6) | (avec le circuit intégré) | `Package_DIP:DIP-14_W7.62mm_Socket`, `DIP-6_W7.62mm_Socket` standard | standard | plans TE |
| LED 3 mm Lite-On LTL-4221N / LTL-4231N | `Device:LED` standard | `LED_THT:LED_D3.0mm` standard | standard | fiche technique (T-1) |
| Résistances à couche métallique Yageo MFR-25 1/4 W | `Device:R` standard | `Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal` standard | standard | |
| MLCC Vishay K104K15X7RF5TL2 0.1 µF 2.5 mm | `Device:C` standard | `Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm` standard | standard | fiche technique de la série K |
| Barrettes Würth 61304011121 / 61302011821, support Samtec SSW-122-01-T-S | `Connector_Generic:Conn_01xNN` standard | `PinHeader_1x40`, `PinSocket_1x20`, `PinSocket_1x22` standard | standard | fiches techniques |
| Embase box header 3M N2516-6002RB 2x8 | `Connector_Generic:Conn_02x08_Odd_Even` standard | `Connector_IDC:IDC-Header_2x08_P2.54mm_Vertical` standard | standard | |
| Panasonic EEU-FC1J470 (47 µF 63 V, 8 x 11.5, 3.5 mm) et EEU-FC1H220 (22 µF 50 V, 5 x 11, 2 mm) | `Device:C_Polarized` standard | `Capacitor_THT:CP_Radial_D8.0mm_P3.50mm`, `CP_Radial_D5.0mm_P2.00mm` standard | standard | données du distributeur |
| Transistors numériques Rohm DTA114E / DTC114E, Toshiba 2SA1162 / 2SC2712 (Q2-Q9 de la carte harmony, marquages lus, non vérifiés) | `Transistor_BJT:DTA114E`, `DTC114E`, `Device:Q_PNP_BEC` / `Q_NPN_BEC` standard | `Package_TO_SOT_SMD:SOT-23`, `SC-59` standard | standard | codes de marquage |
| Embases fil-à-carte à collerette (CN7-CN17 de la carte harmony, PH4P) : pas d'environ 2.5 et 2.0 mm, non mesuré | `Connector_Generic:Conn_01xNN` standard | `Connector_JST:JST_XH_BnB-XH-A_1xNN_P2.50mm_Vertical`, `JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical` standard, comme candidates | standard | pas estimé d'après des photos |

---

### Cartes de prototypage

| Composant | Symbole | Empreinte | 3D | Source de la géométrie |
|---|---|---|---|---|
| Circuit imprimé de prototypage soudable ElectroCookie pleine taille | (mécanique) | `ElectroCookie_Breadboard_Full` | | plan du fabricant (exact), rails d'après des photos |
| Carte de prototypage MCU ProtoSupplies PSB-1 avec entrée DC | (mécanique) | `ProtoSupplies_PSB-1`, `ProtoSupplies_PSB-1_DCKit` | STEP de la carte (nue / avec le kit) ; le support DCKit montre les composants du kit | plan du fabricant, rendus de CAO, la carte elle-même |
| Éléments du PSB-1 servant à redessiner la carte | | `ProtoSupplies_PSB-1_Grid`, `PSB-1_Header_2x20_Breakout`, `PSB-1_Header_2x10_Staggered_Breakout` | | idem |
| Entretoise hexagonale M3, 6 mm (mécanique, utilisée dans l'aperçu des composants) | (mécanique) | `Standoff_M3_H6mm` | VRML + STEP | nominal |

Sont également inclus : des empreintes de logos en sérigraphie en deux tailles chacune (`Logo_TBD_*`, `Logo_Star_*`), des polygones pleins sur F.SilkS
sans pastilles, générés par `tools/gen_logos.py` à partir d'un PNG. Pointez le script vers vos propres visuels pour en créer d'autres.

`docs/components.md` décrit chaque composant, indique la source de chaque dimension et signale ce qui n'est encore qu'estimé.

## Installation manuelle

L'installateur décrit dans [Pour commencer](#pour-commencer) fait tout cela à votre place.

Nécessite KiCad 9.0 (les fichiers utilisent les formats 9.0).

1. Clonez ou téléchargez ce dépôt dans un emplacement durable, par exemple `~/kicad/tbd-kicad`.
2. Dans KiCad, ouvrez *Préférences > Configurer les chemins* et ajoutez une variable `TBD_KICAD_DIR` dont la valeur est ce répertoire.
   Les empreintes référencent leurs modèles 3D sous la forme `${TBD_KICAD_DIR}/lib/3d/...`, donc sans elle les modèles ne s'affichent pas.
   Les fiches techniques best-effort de `docs/datasheets/` sont liées depuis leurs symboles via la même variable.
   Des traductions automatiques japonaises (`_ja`), françaises (`_fr`) et espagnoles (`_es`) se trouvent à côté ; l'édition anglaise fait foi.
3. *Préférences > Gérer les bibliothèques de symboles*, onglet Bibliothèques globales : ajoutez `${TBD_KICAD_DIR}/lib/tbd.kicad_sym` avec le surnom `tbd`.
4. *Préférences > Gérer les bibliothèques d'empreintes*, onglet Bibliothèques globales : ajoutez `${TBD_KICAD_DIR}/lib/tbd.pretty` avec le surnom `tbd`.

Gardez le surnom `tbd` : le champ Empreinte de chaque symbole est prérempli sous la forme `tbd:<footprint>`, si bien que placer un symbole vous donne
l'empreinte et le modèle 3D sans autre affectation. Pour utiliser la bibliothèque dans un seul projet plutôt que globalement,
copiez `projects/teensy-panel/sym-lib-table` et `fp-lib-table` à côté du fichier de votre projet et modifiez les chemins.

Vous n'utilisez pas de variable de chemin ? Ajoutez les bibliothèques par chemin absolu et faites un rechercher-remplacer de `${TBD_KICAD_DIR}` dans
`lib/tbd.pretty/*.kicad_mod` ; rien d'autre dans le dépôt n'en dépend.

## Conventions

- **La numérotation des broches suit la sérigraphie du module ou le plan du fabricant**, comptée comme vous liriez la carte (les
  symboles Teensy et ESP32 gardent leur numérotation d'origine). Les noms de broches sont ceux imprimés sur le module.
- **Les modules à barrettes coudées** (KY-040, TK103) ont une empreinte *support* (carrier) : une rangée 1xN de trous avec le module
  perpendiculaire, côté -Y. Le modèle 3D montre le module debout.
- **Les modules à barrettes droites** sont modélisés posés sur des barrettes mâles soudées, la carte à 2,54 mm au-dessus du support.
- **Les cartes de prototypage** nomment leurs pastilles d'après le réseau auquel elles appartiennent (`L12` pour les trous A-E de la rangée 12 sur
  l'ElectroCookie, `G`, `V1`-`V7`, `VIN`, `a7` sur le PSB-1), de sorte que chaque trou d'une bande ou d'un rail porte le même numéro
  de pastille. Les lignes de cuivre de ces empreintes ne sont qu'une décoration pour la vue 3D ; KiCad 9 ne considère pas comme
  connectées des pastilles de même numéro, donc ajoutez des pistes au niveau de la carte le long des bandes si vous voulez que le chevelu
  comprenne la carte (`projects/teensy-panel` montre comment).
- **Les trous de fixation** sont non métallisés, sauf si la carte du fabricant les métallise (ceux d'Adafruit le sont).
- **Les empreintes de logos** sont réservées à la carte, exclues de la nomenclature et des fichiers de position ; retournez-les pour la face arrière.

## Quelle est la précision ?

« Exact » signifie que la géométrie provient de la CAO du fabricant, d'un plan coté ou d'un fichier STEP ; ces composants se percent en toute confiance.
Les éléments mesurés d'après des photos (contour et trous du GC9A01, taille de la carte du KY-040, pastilles du dos du RP2040-Zero, longueur des rails
de l'ElectroCookie, positions des composants de la section d'entrée du PSB-1) sont proches mais doivent être vérifiés au pied à coulisse avant de découper une
façade. Les empreintes du PSB-1 gardent les sept colonnes de bus V comme des réseaux séparés parce que les rendus du fabricant les montrent comme des cuivres
séparés ; mesurez votre carte et réglez `V_COMMON = True` dans `tools/psb1_geometry.py` si elles sont reliées.

Si vous trouvez une erreur, ouvrez une issue avec une mesure ou un plan et elle sera corrigée dans le générateur.

## Projets d'exemple

- **`projects/teensy-panel`** : une façade pour Teensy 4.1 (afficheur rond, encodeur, DAC I2S) construite sur la carte ElectroCookie.
  Le circuit imprimé est un guide de montage plutôt qu'un fichier de fabrication : supports, modules et chaque fil de liaison routé de trou à trou et
  rendu comme du fil 22 AWG dans le visualisateur 3D, avec un plan de câblage (`WIRING.md`) et une liste de coupe (`WIRES.md`).
- **`projects/parts-preview`** : la carte de l'image ci-dessous, tous les autres composants placés pour les voir dans le visualisateur 3D ;
  le PSB-1 repose sur des entretoises de 6 mm comme une carte séparée, avec les petits breakouts enfichés dessus.
- **`projects/midi-shield`** : le shield MIDI Arduino K194725ASJH redessiné : schéma (entrée 6N138, sortie TX, THRU, interrupteur de téléversement,
  reset, D2-D13 et A0-A5 ramenés sur les rangées de prototypage), un routage deux couches dans le vrai repère de vue de dessus, et la source de
  l'empreinte `MIDI_Shield_K194725ASJH` et de `lib/3d/MIDI_Shield_K194725ASJH.step`. Ajoute aussi les empreintes de l'embase DIN-5 et de
  l'interrupteur à glissière avec lesquelles il est construit.
- **`projects/psb-1`** : le ProtoSupplies PSB-1 lui-même redessiné dans KiCad : schéma de la section d'entrée DC et des barrettes,
  le routage complet avec chaque bus, bande et piste de breakout, et deux fichiers de carte, `psb-1.kicad_pcb` avec le kit de composants monté
  et `psb-1-bare.kicad_pcb` tel que vendu. `lib/3d/ProtoSupplies_PSB-1*.step` en sont exportés.

![Tous les composants placés sur une carte d'aperçu](docs/images/parts-preview.png)

![teensy-panel dans le visualisateur 3D](docs/images/teensy-panel.png)

![midi-shield dans le visualisateur 3D](docs/images/midi-shield.png)

## Organisation et régénération

```
install.sh, .zsh, .ps1    les installateurs
lib/tbd.kicad_sym         tous les symboles             <- tools/gen_lib.py
lib/tbd.pretty/           toutes les empreintes         <- tools/gen_lib.py, tools/gen_logos.py
lib/3d/                   modèles VRML + STEP           <- tools/build_models.py (FreeCAD) ; STEP du Teensy de XenGi ;
                                                           *_<Colour> <- tools/colour_stock_models.py (modèles de KiCad)
lib/spice/                modèles de simulation
lib/vendor/               fichiers amont lus par le générateur, avec leurs licences
artwork/                  sources des logos et logos.json ; rom-bodies/ contient les spécifications des ROM étiquetées
docs/components.md        référence des composants et sources des dimensions
projects/                 projets d'exemple             <- tools/gen_teensy_panel.py, gen_parts_preview.py, gen_psb1.py
tools/                    les générateurs (Python 3, module pcbnew de KiCad pour les projets, FreeCAD pour les modèles)
```

```
python3 tools/gen_lib.py                        # symboles et empreintes
freecad.cmd tools/build_models.py               # corps 3D (à lancer depuis un chemin lisible par FreeCAD ; les versions snap ne voient pas /tmp)
EPROM_LABEL=<spec.json> freecad.cmd tools/build_models.py    # un seul corps de puce à partir d'une spécification : une EPROM étiquetée ou le marquage de lot propre à une ROM (artwork/rom-bodies/)
blender -b --factory-startup -P tools/build_bagel.py    # le bagel HS-11036 : VRML, .blend et image (Blender 5)
python3 tools/colour_stock_models.py           # copies à boîtier coloré des modèles standard JST, IDC et barrettes (variantes listées dans le script)
python3 tools/gen_logos.py artwork/logos.json   # empreintes de logos (nécessite potrace)
python3 tools/gen_teensy_panel.py               # projects/teensy-panel
python3 tools/gen_parts_preview.py              # projects/parts-preview
python3 tools/gen_psb1.py                       # projects/psb-1 (géométrie partagée avec gen_lib.py dans tools/psb1_geometry.py)
python3 -I tools/eagle_dump.py <board.brd>      # pastilles, contour et réseaux d'une carte EagleCAD, pour de nouveaux composants
```

Ajouter un composant revient à ajouter un bloc dans `gen_lib.py` (liste des broches du symbole, coordonnées des pastilles, contour) et, si vous voulez un corps,
un constructeur dans `build_models.py`. Vérifications avant de valider un commit : `kicad-cli sym export svg`, `kicad-cli fp export svg`,
`kicad-cli sch erc` sur le schéma d'exemple et `kicad-cli pcb render` sur les cartes d'exemple.

## Fichiers des fabricants

Les sources amont redistribuables se trouvent dans `lib/vendor/` : la bibliothèque Teensy de XenGi (MIT), la bibliothèque KiCad d'Espressif
(CC-BY-SA 4.0, convertie depuis le format KiCad 10) et les cartes EagleCAD d'Adafruit (CC-BY-SA 3.0). Les fichiers et la documentation
des fabricants sans conditions de redistribution claires ne sont pas dupliqués ici ; `docs/components.md` indique d'où ils viennent.
C'est pourquoi l'empreinte du TK103 n'a pas de modèle 3D.

## Licence

Contenu de la bibliothèque sous CC-BY-SA 4.0 avec la KiCad library exception, outils sous MIT, éléments intégrés sous leurs propres conditions.
Voir `LICENSE.md`.
