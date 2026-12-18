# tbd-kicad

[English](README.md) | **日本語** | [Français](README.fr.md) | [Español](README.es.md)

*このページはClaudeによる機械翻訳です。内容が食い違う場合は[英語版](README.md)が優先します。*

自分のプロジェクトで起こしたKiCadパーツは、最終的に全部ここに流れ着きます。週末にさくっと組むESP32ものもあれば、1990年代の通信カラオケ機を丸ごとリバースエンジニアリングするようなものもあります。パーツを起こすにはかなりの時間が（ついでにそこそこの計算資源も）かかるので、ここに置いたもので誰かが同じ作業をやり直さずに済むなら最高です。

というわけで中身はごった煮です。開発ボード、ディスプレイ、オーディオモジュール、ブレイクアウト基板、コネクタ、Roland・BOSS・Sega・Denonの古いチップ、それになぜかベーグルも少なくとも一つ。かなりの部分はSega Super Prologue 21を調べる過程で出てきたものですが、実機を持っていなくても使えます。同じチップの多くはほかの機材にも載っているので、Rolandの音源モジュールを修理したり解析したりしているなら、探しているパーツがもうここにあるかもしれません。

KiCad 9用のシンボル、フットプリント、3Dモデルに加えて、寸法の出どころのメモも付けています。公開データシートのないカスタムチップのいくつかには、ベストエフォートで書き起こしたデータシートも入れました。メーカー図面からそのまま取った寸法もあれば写真から起こした寸法もあるので、基板を発注する前にメモを確認してください。

全部Pythonスクリプトから生成しているので、寸法を直せばライブラリ全体が矛盾なく作り直されます。ライセンスはKiCad library exception付きのCC-BY-SA 4.0です。これを使って作った設計は作った人のもので、基板にクレジットを入れる必要もありません。

![ライブラリのパーツをぎっしり詰めた、色付きガラスの「TBD」の文字](docs/images/tbd-kicad-letters.png)

## クイックスタート

KiCad 9以降が必要です。始める前に、KiCadのシンボル エディターとフットプリント エディターを一度ずつ開いてください。これでKiCadがライブラリ一覧を用意するので、そのあとKiCadを閉じます。

**1. ライブラリをダウンロードします。** KiCadはパーツをそのフォルダから直接読み込むので、今後動かさない場所に置いてください。

```
git clone --depth 1 https://github.com/tbdtechpro/tbd-kicad.git
cd tbd-kicad
```

gitがない場合は、このページ上部にある緑の**Code**ボタンから**Download ZIP**を選んで、ZIPを展開してください。

**2. インストーラを実行します。** そのフォルダで、使っているシステム用のコマンドを実行してください。

| システム | シェル | コマンド |
|---|---|---|
| Linux、macOS | bash | `./install.sh` |
| Linux、macOS | zsh | `./install.zsh` |
| Windows | PowerShell | `powershell -ExecutionPolicy Bypass -File .\install.ps1` |

インストーラはKiCadを自動で見つけて、小さなプロンプトを表示します。`1`と入力するとインストールが始まります。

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

**3. KiCadを開きます。** シンボルやフットプリントを追加するときに`tbd`で検索してください。

プロンプトではほかに次のコマンドが使えます。

| コマンド | 内容 |
|---|---|
| `status` | 何が設定済みかを確認する |
| `update` | 最新のパーツをダウンロードする（gitでクローンした場合） |
| `uninstall` | ライブラリをKiCadから取り外す |
| `use 9.0` | KiCadが複数入っているときに、使うバージョンを選ぶ |
| `help`、`quit` | |

プロンプトを使わずに実行することもできます。例えば`./install.sh install --yes`です（PowerShellでは`.\install.ps1 install -Yes`）。インストーラが追加するのは、パス変数1つと、KiCadの2つのライブラリ一覧にそれぞれ1行ずつだけです。変更するファイルには、すべて隣にバックアップを保存します。LinuxとmacOSでは`python3`か`jq`が必要です。

インストーラを使わずに自分で設定したい場合は、[手動でインストール](#手動でインストール)を参照してください。

## パーツ一覧

### 開発ボード

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| PJRC Teensy 4.1 | `Teensy_4.1` | `Teensy41` | STEP + 着色VRML | XenGiのライブラリ（正確） |
| Espressif ESP32-S3-DevKitC-1（N16R8のクローン品も） | `ESP32-S3-DevKitC-1` | `ESP32-S3-DevKitC-1` | VRML + STEP | Espressifのライブラリ（正確） |
| Vicharak Shrike-lite v1 r0.5（RP2040 + Renesas ForgeFPGA SLG47910） | `Shrike-lite` | `Shrike-lite` | VRML + STEP（メーカー提供STEPから） | メーカーのKiCad基板データ、CERN OHL（正確） |
| DFRobot Beetle RP2350（DFR1188） | `Beetle_RP2350_DFR1188` | `Beetle_RP2350_DFR1188_THT`、`_SMD` | VRML + STEP（THT） | DFRobot CAD（正確） |
| Waveshare RP2040-Zeroのフォームファクタ | `RP2040-Zero` | `RP2040-Zero` | VRML + STEP | Waveshare図面（端のピンは正確、裏面パッドは概略） |
| Waveshare RP2350B-Plus-W（Pico 2 Wのフォームファクタ、RP2350B） | `RP2350B-Plus-W` | `RP2350B-Plus-W` | VRML + STEP | Waveshare図面と基板（ピンは正確、裏面パッドは+/-0.3 mm） |

---

### ディスプレイ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| 2.8" ILI9341 SPI TFT、14ピン（lcdwiki MSP2806/MSP2807） | `TFT_2.8in_ILI9341_SPI_MSP2806` | 同名 | VRML + STEP | lcdwiki図面（正確） |
| 1.5" SH1107 128x128 OLED、I2C 4ピン（HiLetgo / GME128128-01-IIC） | `OLED_1.5in_SH1107_128x128_I2C` | 同名 | VRML + STEP | ノギス（基板、穴、ピンヘッダ、ガラス） |
| 2.42" SSD1309 128x64 OLED、I2C 5ピン（lcdwiki MC242GX） | `OLED_2.42in_SSD1309_128x64_I2C` | 同名 | VRML + STEP | lcdwikiの外形寸法図（正確） |
| 1.28"丸型GC9A01 IPS、7ピン | `GC9A01_Round_1.28in_7pin` | 同名 | VRML + STEP | ピンヘッダは正確、外形は写真から |

---

### オーディオ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Adafruit PCM5102 / PCM5100 I2S DAC（6250 / 6251） | `Adafruit_PCM510x_I2S_DAC` | 同名 | VRML + STEP | Adafruit EagleCAD（正確） |
| Lonely Binary TK103 PCM5102A I2S DAC（L字ピンヘッダ） | `TK103_PCM5102A_I2S_DAC` | `TK103_Module_RA_Header` | メーカー提供STEP、注記参照 | メーカー提供STEP（正確） |
| Kycon STX-3120-3B、3.5 mmステレオジャック（Adafruit 1699） | `AudioJack_3.5mm_STX-3120-3B` | `Jack_3.5mm_Kycon_STX-3120-3B_Horizontal` | VRML + STEP | Kycon図面（正確） |
| Adafruit PAM8302A、2.5 W D級モノラルアンプ（2130） | `Adafruit_PAM8302_Mono_Amplifier` | 同名 | VRML + STEP | Adafruit EagleCAD（正確） |
| Arduino UNO用MIDIシールド（DIN-5×3、6N138、基板表記K194725ASJH） | `MIDI_Shield_DIN5x3_6N138` | `MIDI_Shield_K194725ASJH` | VRML + STEP（`projects/midi-shield`から） | UNOの6+6/8+8ヘッダ配置（正確）、部品は写真とノギスから |

---

### ブレイクアウト基板・モジュール

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Adafruit TXB0104、双方向レベルシフタ（1875） | `Adafruit_TXB0104_Level_Shifter` | `Adafruit_TXB0104_Breakout` | VRML + STEP | Adafruit EagleCAD（正確） |
| Adafruit BSS138、I2C対応4チャンネルレベルシフタ（757） | `Adafruit_BSS138_4ch_Level_Shifter` | `Adafruit_BSS138_Level_Shifter` | VRML + STEP | Adafruit EagleCAD（正確） |
| KY-040ロータリーエンコーダモジュール（L字ピンヘッダ） | `KY-040_Rotary_Encoder_Module` | `KY-040_Module_RA_Header` | VRML + STEP | ピンヘッダは正確、基板は写真から |
| ProtoSupplies、3.5 mm TRRSジャックのブレイクアウト基板 | `TRRS_3.5mm_Jack_Breakout` | 同名 | VRML + STEP | 販売ページ記載のサイズ、写真 |
| ProtoSupplies、WS2812 RGB LEDモジュール | `WS2812_RGB_LED_Module` | 同名 | VRML + STEP | 販売ページ記載のサイズ、写真 |
| ProtoSupplies、MicroSDカードモジュール（3.3 V、SPI） | `MicroSD_Card_Module_SPI_3V3` | 同名 | VRML + STEP | 販売ページ記載のサイズ、写真 |
| Teansic、USB-C（メス）ブレイクアウト基板、16ピンレセプタクル、6ピンヘッダ | `USB-C_Breakout_16P_6pin` | 同名 | VRML + STEP | 販売ページ記載のサイズ、写真 |

---

### コネクタ・スイッチ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| DIN-5 180°基板用ソケット（MIDIシールドに載っているもの） | 標準の`Connector:DIN-5_180degree` | `DIN-5_180deg_PCB_Socket` | VRML + STEP（CADモデルを変換） | ピン間隔はノギス、固定脚は写真から |
| Same Sky (CUI) SDS-50J、DIN-5 180°レセプタクル | 標準の`Connector:DIN-5_180degree` | `DIN-5_180deg_SameSky_SDS-50J` | VRML + STEP（CADモデルを変換） | SDS-Jデータシート（正確） |
| CUI UJ2-AH-4-TH、USB 2.0タイプAレセプタクル、横向き | 標準の`Connector:USB_A` | `USB_A_CUI_UJ2-AH-4-TH_Horizontal` | VRML + STEP | メーカーの基板パターン（正確）、シェル高さは公称値 |
| Fair-Rite 2743001112、リード付きフェライトビーズ、アキシャル7.62 mm | 標準の`Device:FerriteBead` | `FerriteBead_Axial_L4.45mm_D3.5mm_P7.62mm` | VRML + STEP | Fair-Riteデータシート（正確） |
| Cal Test CT3151V1、4 mm安全バナナジャック、基板に垂直実装 | 標準の`Connector:Conn_01x01`または`TestPoint` | `Banana_CalTest_CT3151V1_Vertical` | VRML + STEP | Cal Test図面（正確） |
| Johnson / Cinch 105-075x、チップジャック、基板に水平実装 | 標準の`Connector:TestPoint` | `TipJack_Johnson_105-075x_Horizontal_P10.16mm` | VRML + STEP | ピンはTBD100x100t基板から、図面は要請求 |
| Bourns MF-R110、ラジアルPPTC | 標準の`Device:Polyfuse` | `Fuse_Bourns_MF-R110` | VRML + STEP | Bournsデータシート（正確） |
| API Delevan 4211R-29、アキシャルフェライトビーズ | 標準の`Device:FerriteBead` | `FerriteBead_Axial_L13.84mm_D3.5mm_P20.32mm` | VRML + STEP | 販売ページ記載の寸法 |
| Same Sky (CUI) TB001-500-04、ねじ端子台、5 mm | 標準の`Connector:Screw_Terminal_01x04` | `TerminalBlock_SameSky_TB001-500-04_1x04_P5.00mm` | VRML + STEP | TB001-500データシート（正確） |
| Bourns RLB0914、ラジアルパワーインダクタ（例：RLB0914-100KL 10 µH） | 標準の`Device:L` | `L_Radial_D8.7mm_H12.0mm_P5.00mm_Bourns_RLB0914` | VRML + STEP | Bourns RLBデータシート（正確） |
| Adam Tech BHR-12-VUA / BHR-20-VUA、シュラウド付きボックスヘッダ（2x06、2x10） | 標準の`Connector_Generic:Conn_02x06_Odd_Even`、`Conn_02x10_Odd_Even` | `IDC-Header_2x06_P2.54mm_Vertical_AdamTech_BHR-12-VUA`、`..._2x10_..._BHR-20-VUA` | VRML + STEP | Adam Tech図面（正確）。標準の`IDC-Header_2xNN_P2.54mm_Vertical`とも0.1 mm以内で一致 |
| Neutrik NMJ6HCD2、1/4"スイッチ付きステレオジャック、横向き | 標準の`Connector_Audio:AudioJack3_Switch`（または`AudioJack3`） | `Jack_6.35mm_Neutrik_NMJ6HCD2_Horizontal` | VRML + STEP | Neutrik図面ST-NMJ6HCD2（正確）。同名の標準フットプリントとも一致 |
| Same Sky (CUI) PJ-102AH、2.0 mm DCジャック | 標準の`Connector:Barrel_Jack_Switch` | `BarrelJack_SameSky_PJ-102AH_Horizontal` | VRML + STEP | Same Sky図面（正確）。標準の`BarrelJack_CUI_PJ-102AH_Horizontal`とも一致、パッド1 = センターピン |
| WIMA MKS2、1.0 µF 63 V PETフィルムコンデンサ（MKS2C041001F00KO）、5 mm | 標準の`Device:C` | `C_Rect_L7.2mm_W5.0mm_H10.0mm_P5.00mm_WIMA_MKS2` | VRML + STEP | WIMA MKS 2データシート（正確、7.2 x 5.0 x 10.0 mm） |
| Same Sky CMS-160925-078S-67、マイクロスピーカー、16 x 9 x 2.5 mm、バネ接点 | 標準の`Device:Speaker` | `Speaker_SameSky_CMS-160925-078S` | VRML + STEP（メーカー提供STEPから） | Same Skyデータシート（正確） |
| SPDTスライドスイッチ、2.5 mmピッチ、固定脚付き（MIDIシールドに載っているもの） | 標準の`Switch:SW_SPDT` | `SW_Slide_SPDT_P2.5mm_Lugs` | VRML + STEP | ピッチと固定脚は写真から |
| 小型6 x 6 mmタクトスイッチ、2本足5.08 mm間隔（ProtoSupplies 10個入り） | 標準の`Switch:SW_Push` | `SW_Push_6x6mm_2pin_P5.08mm` | VRML + STEP | 販売ページ記載の寸法 |
| ハウジング色違いのJST XH / PH縦型ヘッダ（赤、橙、緑、青、黒、黄。SP21のハーモニー基板、DSP基板、01-SE基板で使用）、グレーの2x17 IDCボックスヘッダ（02-SE CN4）、赤の2x19 2.0 mmピンヘッダ（メイン基板CN202） | 標準の`Connector_Generic:Conn_01xNN` | 標準の`Connector_JST:JST_XH_…_Vertical`、`JST_PH_…_Vertical`、`PinHeader_2x19_P2.00mm_Vertical`。3Dモデルを`${TBD_KICAD_DIR}/lib/3d/<stock name>_<Colour>.wrl`に設定 | VRML + STEP：標準モデルのハウジングを色替え | KiCadライブラリ（正確） |

---

### フォトカプラ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Sharp PC900V、OPICフォトカプラ（MIDI入力） | `PC900V` | 標準の`Package_DIP:DIP-6_W7.62mm` | 標準 | Sharp図面（正確） |
| Toshiba TLP2962、15 MBdフォトカプラ | `TLP2962` | 標準の`Package_DIP:DIP-8_W7.62mm` | 標準 | Toshiba図面（正確） |

---

### Sega Super Prologue 21：ハーモニー基板（Roland 01-HR-SE）のIC

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Roland RSP2カスタムオーディオDSP（Ricoh RF5C332）、100ピンQFP、ベストエフォート | `RF5C332`（ユニットAが信号、Bが電源） | `QFP-100_14x20mm_P0.65mm_RF5C332` | 標準のPQFP本体 | ピン配置はRoland VS-880EXのサービスノートから。本体14 x 20 mm、0.65 mmピッチは写真から推測。自作データシートを`docs/datasheets/`に収録 |
| Roland ESP2カスタムエフェクトDSP（Toshiba TC170C140AF-003）、144ピンQFP、ベストエフォート | `TC170C140AF-003`（ユニットAが信号、Bが電源） | `QFP-144_28x28mm_P0.65mm_TC170C140AF-003` | 標準のPQFP本体 | ピン配置はVS-880EXの図面2枚から。本体28 x 28 mm、0.65 mmピッチは写真から推測。自作データシートを`docs/datasheets/`に収録 |
| Hitachi H8/3040マイコン（HD6433040F、FP-100B） | `HD6433040F` | 標準の`Package_QFP:LQFP-100_14x14mm_P0.5mm` | 標準 | H8/3040ハードウェアマニュアル（正確）。実物の本体厚は2.7 mm |
| Mitsubishi M51953AFP、リセットIC、SOP-8 8P2S-A | `M51953AFP` | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | Renesasデータシート（正確）。このフットプリントはNEC uPC4570G2、Mitsubishi M5218AFPオペアンプにも使える |
| Panasonic MN41C4256ASJ、256K x 4 DRAM、SOJ-20（26ポジション） | `MN41C4256ASJ` | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | Panasonicデータシート（正確） |
| NEC uPD63200GS、18ビットオーディオDAC、SOP-16 300 mil | `uPD63200GS` | 標準の`Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` | 標準 | NECデータシート（本体5.6 mmで標準の外形より0.3 mm広いが、スパンは同じ） |
| AKM AK5345-VS、16ビットステレオオーディオADC、SOP-28、ベストエフォート | `AK5345-VS` | 標準の`Package_SO:SOIC-28W_7.5x18.7mm_P1.27mm` | 標準 | AK5345のデータシートはネット上に存在しない。ピン配置は18ビットの兄弟品AK5340-VSから流用（推測）、パッケージはAKMカタログから |
| Toshiba TC7WU04F、アンバッファインバータ3回路、SOP8-P-1.27 | `TC7WU04F` | `SOP-8_3.1x5.0mm_P1.27mm` | VRML + STEP | Toshibaデータシート（正確） |
| Toshiba TC74HC00AF、4回路NAND、EIAJ SOP-14 5.3 mm | 標準の`74xx:74HC00` | `SOP-14_5.3x10.3mm_P1.27mm` | VRML + STEP | Toshibaデータシート（正確） |
| NEC uPC4570G2 / Mitsubishi M5218AFP、デュアルオペアンプ、SOP-8 4.4 mm | 一般的なピン配置の標準デュアルオペアンプ（例：`Amplifier_Operational:NJM4580`） | `SOP-8_4.4x5.0mm_P1.27mm` | VRML + STEP | NEC、Mitsubishiのデータシート（正確） |
| Seiko Epson SG-531P / SG-531PH発振器、リードをフォーミングして表面実装 | 標準の`Oscillator:SG-531` | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads` | VRML + STEP | Epsonデータシート（本体、リード位置は正確）。リードの張り出しは基板写真から |
| ST M27C512-10F1 UV EPROM、FDIP28W（600 milの窓付きセラミックDIP）、IC3、ソケット実装 | 標準の`Memory_EPROM:27C512` | 標準の`Package_DIP:DIP-28_W15.24mm`、`_Socket`。本体`CERDIP-28_W15.24mm_Window_M27C512`は標準DIP-28モデルと同じ座標系で、ソケットの高さに合わせて重ねる | VRML + STEP：2ピース構造のセラミック、石英窓からダイが見える | STデータシート（FDIP28W、正確）。蓋の刻印とレイアウトは基板写真から |

---

### Sega Super Prologue 21：DSP基板のIC

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Roland/BOSS LSPエフェクトDSP（Fujitsu MB87837、R15239206）、80ピンQFP、ベストエフォート | `MB87837`（ユニットAが信号、Bが電源） | `QFP-80_14x20mm_P0.8mm_MB87837` | VRML + STEP、実機どおりの刻印入り | ピン配置はRoland SC-8820 / SC-88Proのサービスノートから。本体14 x 20 mm、0.8 mmピッチは写真上で実測、高さは仮定。自作データシートを`docs/datasheets/`に収録 |
| BOSS R00671467 = Hitachi H8/336（HD6433368L07F）、FP-80A、ベストエフォートの一式 | `R00671467`（ユニットAが信号、Bが電源） | `QFP-80_14x14mm_P0.65mm_FP-80A_R00671467` | VRML + STEP：厚さ2.7 mmのFP-80A本体、刻印入り | Hitachi H8/338シリーズのマニュアル（ピンとFP-80Aは正確）。自作データシートを`docs/datasheets/`に収録 |
| Sanyo LC7886M、18/16ビットステレオオーディオADC、MFP-24 | `LC7886M` | `SOP-24_8.4x15.8mm_P1.27mm` | VRML + STEP | SanyoデータシートEN 3510A（正確） |
| NEC uPD6376GS、16ビットステレオオーディオDAC、SOP-16 300 mil | `uPD6376GS` | 標準の`Package_SO:SOIC-16W_5.3x10.2mm_P1.27mm` | 標準 | NECデータシート（uPD63200GSと同じP16GM-50-300B本体） |
| Sharp LH64256BK-70、256K x 4 DRAM、SOJ-26/20 | `LH64256BK-70`（`MN41C4256ASJ`から派生） | `SOJ-20-26_7.62x17.15mm_P1.27mm` | VRML + STEP | Sharpデータシート（MN41C4256ASJと同じ部品・パッケージ。Sharpは26ポジションすべてに番号を振っており、対応表はシンボルの説明に記載） |
| Seiko Epson SG-531P、33.8688 MHz（768 x 44.1 kHz）、リードフォーミング | 標準の`Oscillator:SG-531` | `Oscillator_SeikoEpson_SG-531P_SMD_FormedLeads`。3Dモデルを`Oscillator_SG-531P_SMD_33.8688MHz.wrl`に設定 | VRML + STEP | 50 MHzモデルと同じ、刻印のみ変更 |

---

### Sega Super Prologue 21：音源モジュール基板（Roland 01-SE、SC-88コア）のIC

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Roland XP音源チップ（Fujitsu MBCS30109B、R15239239）、160ピンQFP、ベストエフォート | `MBCS30109`（ユニットAが信号、Bが電源） | `QFP-160_28x28mm_P0.65mm_MBCS30109` | VRML + STEP、実機どおりの刻印入り | ピン配置はRoland SC-88、G-800のサービスノートから。本体28 x 28 mmは写真から推測、高さは仮定。自作データシートを`docs/datasheets/`に収録 |
| Rolandゲートアレイ（NEC uPD65622GF-138-3B9、R00349690）、80ピンQFP、ベストエフォート | `uPD65622GF-138`（ユニットAが信号、Bが電源） | `QFP-80_14x20mm_P0.8mm_uPD65622GF-138` | VRML + STEP、刻印入り | ピン配置はSC-88のサービスノートから。NEC P80GF-80-3B9パッケージ（正確）。自作データシートを`docs/datasheets/`に収録 |
| Hitachi H8/510マイコン（HD6415108F10、FP-112。01-SEのIC15、SC-88のCPU） | `HD6415108F` | `QFP-112_20x20mm_P0.65mm_Hitachi_FP-112` | VRML + STEP、実機どおりの刻印入り | H8/510ハードウェアマニュアル（ピンとFP-112は正確）。標準のPQFP-112はパッドがリード先端より手前で終わるため、EIAJのランドを採用 |
| NEC uPD23C16000、16 MbitマスクROM、SOP-44 600 mil（01-SEのウェーブROM IC4/6/7/8、刻印D23C16000JGX） | `uPD23C16000GX` | `SOP-44_13.2x27.8mm_P1.27mm` | VRML + STEP。IC8用のバリエーション`SOP-44_13.2x27.8mm_D23C16000JGX-238` | NEC uPD23C16000W / Lデータシート（正確。J版は資料がなく、同じピン配置と仮定） |
| 42ピンDIPソケット、600 mil、オープンフレーム（01-SEのIC10、IC11、IC13） | （実装する部品側） | 標準の`Package_DIP:DIP-42_W15.24mm_Socket`。3Dモデルを`DIP-42_W15.24mm_Socket_Open.wrl`に設定 | VRML + STEP | KiCadのDIP-28ソケットを手本にモデリング（標準のDIP-42「ソケット」モデルは実はチップ本体） |
| Toshiba TC574200D-10、4M UV EPROM、窓付きCERDIP-40 600 mil（01-SEのIC10、42ピンソケット実装） | なし（回路図上のピンはソケット側が担当。チップのピンNはソケットの穴N+1に入る） | （ソケット側）`CERDIP-40_W15.24mm_Window_TC574200D`を2つ目のモデルとしてオフセット(0, -2.54, 4)で追加 | VRML + STEP：2ピース構造のセラミック、石英窓、蓋の刻印 | Toshiba外形図WDIP40-P-600B（正確）。刻印は基板写真から |
| EIAJ 300 mil SOP-20、本体5.3 mm（01-SEのIC12、オーディオD/A） | （部品のシンボルを使用） | `SOP-20_5.3x12.6mm_P1.27mm` | VRML + STEP | ピッチと8.3 mmのリードスパンは基板写真から。本体はEIAJの一般的な寸法で、実測ではない |
| 4素子ガルウィングチップ抵抗ネットワーク、1.27 mmピッチ8リード、本体1.9 x 6.1 mm（01-SEのRA1-RA6）、メーカー不明 | 標準の`Device:R_Pack04` | `R_Array_GullWing_4x_1.9x6.1mm_P1.27mm` | VRML + STEP | 基板写真からの「推定」 |

---

### Sega Super Prologue 21：音源モジュール基板（Roland 02-SE）のIC

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Roland R00677245 'RHR-2342' = Fujitsu MB87B105PF、XPのセカンドソース（02-SEのIC5）、160ピンQFP、ベストエフォート | `R00677245`（ユニットAが信号、Bが電源） | `QFP-160_28x28mm_P0.65mm_R00677245` | VRML + STEP、実機どおりの刻印入り | XPのピン配置（Roland G-800のサービスノートによる）。ランドはXPと共通。自作データシートを`docs/datasheets/`に収録 |

---

### Sega Super Prologue 21：I/Oユニット（Denon GU-2902-2）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Fujitsu MB89371A(H)、デュアルUSART（8251A相当×2チャンネル）、48ピンQFP | `MB89371A` | `QFP-48_12x12mm_P0.8mm_MB89371A` | VRML + STEP、実機どおりの刻印入り | ピン配置はMB89371APFのICシートから。パッケージはFujitsu FPT-48P-M16（基板とは一致するが、この名称を挙げた資料はない） |
| RCAジャック2段重ね、L字（CN921） | 標準の`Connector:Conn_Coaxial`×2、または3ピンコネクタ | `RCA_Jack_2x1_Stacked_SameSky_RCJ-22_Horizontal` | VRML + STEP | Same Sky RCJ-22図面（正確） |
| RCAジャック2 x 2、L字（CN923） | （同上） | `RCA_Jack_2x2_Stacked_Switchcraft_PJRAS2X2S01_Horizontal` | VRML + STEP（実機どおり黒） | Switchcraft Bulletin 535（正確） |
| 4ピンmini-DIN（S端子）、L字、シールド付き（CN922、CN924は2個分） | 標準の`Connector:Mini-DIN-4` | `MiniDIN-4_SameSky_MD-40SM_Horizontal` | VRML + STEP | Same Sky MD-40SMの2022年以前のレイアウト（正確） |
| 8ピンDINソケット（CN925の代用） | 標準の`Connector:DIN-8` | `DIN-8_262deg_SameSky_SDS-80J` | VRML + STEP | Same Sky SDS-Jデータシート（正確） |
| 525 mil SOP-32の128K x 8 SRAM（Samsung KM681000BLG、Toshiba TC518129CFWL、GU-2824-3のEpson SRM20100LM） | （部品のシンボル） | `SOP-32_11.3x20.5mm_P1.27mm` | VRML + STEP、無地1種と刻印入り3種 | パッドは標準。本体は525 milの一般的な寸法 |
| 3Dモデルが付属しない標準フットプリント用の本体：JST PHD B28B-PHDSS（縦型）とS26B-PHDSS（横差し）、`RJ12_Amphenol_54601-x06_Horizontal`用のシールド付き6極モジュラージャック | | 標準フットプリント。モデルを設定（`JST_PHD_...`、`RJ11_6P_Shielded_17.6x17.0x15mm`） | VRML + STEP | JST PHDカタログ（正確）。ジャックは基板写真に合わせたもの（推定） |
| 標準フットプリント用の刻印入り本体：H8/3003（FP-112。ロット6A3はGU-2902-2から、`_4J1`はGU-2824-3から）、MB89363BH（`PQFP-80_14x20mm_P0.8mm`）、CAT28C64BP（`DIP-28_W15.24mm`）、DIP-32ソケットに載った窓付きTMS27C010A | | （標準またはライブラリのフットプリント。モデルを設定） | VRML + STEP | Hitachi、Fujitsu FPT-80P-M06（候補）、Catalyst、TIの図面。刻印は基板写真から |
| Super Prologue 21の各基板に載っているROMの、ラベル・刻印入り本体（全19種）。ハーモニー基板、音源基板、I/O基板、ROMカード、モデム、BIOS | | （標準またはライブラリのフットプリント。モデルを設定。一覧は`docs/components.md`） | VRML + STEP | ラベルは基板写真をもとに通常の書体で描き直したもの。メーカーのエンブレムは省略 |

---

### Sega Super Prologue 21：メイン基板（837-11814）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| CN1、未実装のカートリッジスロット：1.0 mmピッチの2 x 67を千鳥4列、8 mmのキー隙間、取付穴とスロット | （コネクタのシンボル） | `Sega_Cartridge_Slot_2x67_P1.00mm_Staggered_SP21_CN1` | | 基板写真上で実測（穴グリッドのrms 0.02 / 0.06 mm）。パッドは推定 |
| CN11、未実装の100穴フットプリント：1.0 mmピッチの2 x 50を1.5 mm間隔の4列、鍵穴形の切り欠き2つ | （コネクタのシンボル） | `Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11` | | 基板写真上で実測。パッドは推定 |
| Sega 315-5746（SaturnのクロックPLL）、28リードと6タブ、約7 x 7 mm | （部品のシンボル） | `QFP-28-6T_7x7mm_P0.65mm_Sega_315-5746` | VRML + STEP、刻印入り | 基板写真からの「推定」。図面は存在しない |
| Hitachi TTP-50D、400 mil TSOP-II-50（HM5241605TT17S、IC3 / IC4 / IC11） | （部品のシンボル） | `TSOP-II-50_10.16x20.95mm_P0.8mm_Hitachi_TTP-50D` | VRML + STEP、無地と刻印入り | Hitachi HM5241605データシート（正確）。パッドはKiCadのTSOP-II |
| Hitachi CP-40DA、400 mil SOJ-40（IC19のHM514270CJ7、IC31 / IC32 / IC38のHyundai HY514260B JC-70） | （部品のシンボル） | `SOJ-40_10.16x25.8mm_P1.27mm_Hitachi_CP-40DA` | VRML + STEP、無地1種と刻印入り2種 | Hitachi HM514270Cのシート（正確）、Hyundai JCもその範囲に収まる。パッドはKiCadのSOJ |
| Epson SG-615P、SMD発振器（X201 19.6608 MHz、X202 8.0000 MHz） | 標準の`Oscillator:SG-615` | `Oscillator_SeikoEpson_SG-615P` | VRML + STEP、無地1種と刻印入り2種 | Epsonカタログ（正確、ランドもEpson推奨） |
| Hitachi FP-64 / FP-64B、QFP-64 14 x 20（HD404920FS = Sega SMPC 315-5744、IC9、実測ではFP-64） | （部品のシンボル） | `QFP-64_14x20mm_P1.0mm_Hitachi_FP-64`、`..._FP-64B` | VRML + STEP、無地。315-5744はFP-64に刻印入り | Hitachiデータブック#U76（正確）。基板写真上のリードスパンからFP-64を選択 |
| 3M MDR 102シリーズ、50極L字シールド付きレセプタクル（ハーフピッチ。CN501 / CN502の候補） | 標準の`Connector_Generic:Conn_02x25_Odd_Even` | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal` | VRML + STEP（簡略） | 3M TS-0531-B（正確）。この基板側の足は未確認 |
| オレンジの3端子SMD EMIフィルタ（EM2-EM35） | 標準の`Device:Filter_EMI_C` | `Filter_EMI_3Pin_SMD_P2.50mm_SP21` | VRML + STEP | 写真からの「推定」。部品は特定できていない |
| 標準フットプリント用の刻印入り本体：Sega 315-5688 / 315-5883 / 315-5890-02 / 315-5687（YMF292-F）/ 315-5778、マスクROM MPR-17450A（DIP-42）とMPR-17149/50/51（SOP-44）、Hitachi SH-2 HD6417095（FP-144J）、SH-1 HD6437097F（FP-112）、YGR019B（FP-168）、LSI L64111QC-30、WD33C93BJM（PLCC-44）、Sony CXD1175AM / CXA1645M（SOP-24P-L01） | | （標準またはライブラリのフットプリント。モデルを設定） | VRML + STEP | 図面があるものはHitachi、Renesas、Sonyの図面、Segaのカスタム品はEIAJ / JEDECの一般的な寸法。刻印は基板写真から |
| この環境のKiCadにモデルがない標準フットプリント用の3D本体：JST PHD B18B（縦型）、S16B / S18B（横差し）。JST VH B2P-VH（ナチュラルとオレンジ）。無地のDIP-18。`IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical`用の2 x 25ラッチ付きIDCボックスヘッダ。`PLCC-68_24.2x24.2mm_P1.27mm`用の刻印入りMC68EC000FN12と、`TO-220-4_Horizontal_TabDown`用のSharp PQ30RV21 | | 標準フットプリント。モデルを設定（標準モデルと同名、または`PLCC-68_24.2x24.2mm_MC68EC000FN12`、`TO-220-4_Horizontal_TabDown_PQ30RV21`） | VRML + STEP | JST PHDカタログ（正確）。PLCCとTO-220はJEDECの一般的な寸法。ラッチ付きヘッダは汎用形状。刻印は基板写真から |

---

### Sega Super Prologue 21：TDKモデム（EAAB0711-3 / P150 B）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Rockwell C39R/Uモデムコントローラ（C4000-13、U14）、PLCC-84 | （部品のシンボル） | `PLCC-84_29.3x29.3mm_P1.27mm_LongPads` | VRML + STEP、実機どおりの刻印入り（メーカーのエンブレムは省略） | 本体はJEDEC MO-047。パッドは基板写真上で実測したはんだフィレットに合わせて延長 |
| Rockwell RC144DPiモデムデータポンプ（R6645-20、U15）、PLCC-68 | （部品のシンボル） | `PLCC-68_24.2x24.2mm_P1.27mm_LongPads` | VRML + STEP、実機どおりの刻印入り | 同上 |
| TDK A10-01ライントランス、SMD、ガルウィング足10本（T1） | （部品のシンボル） | `Transformer_TDK_A10-01_SMD-10_P2.54mm` | VRML + STEP、刻印入り | 基板写真からの「推定」（足は実測、高さは推定） |
| モデムのSOP用刻印入り本体：`SOP-14_5.3x10.3mm_P1.27mm`上のHitachi HD74HC08FP（5J1T。U3ほか2個）とHD74HC00FP（5G1T）、標準の`SOP-28_8.4x18.16mm_P1.27mm`上のSamsung KM62256CLG-7L（U10）、`SOP-8_4.4x5.0mm_P1.27mm`上のAtmel AT24C02N（U8） | | （ライブラリまたは標準のフットプリント。モデルを設定） | VRML + STEP | EIAJ / JEDECの一般的な本体寸法。刻印は基板写真から |
| 代用フットプリント用の3D本体：KDK 35.251 MHz水晶（Y1、`Oscillator_SMD_Fordahl_DFAS11-4Pin_7.0x5.0mm`上）、KDS 9.830 MHz水晶（Y2、`..._SeikoEpson_SG8002JC-4Pin_10.5x5.0mm`上）、ダークグレーのシールドなし6P4Cジャック（J3 / J4、`RJ25_Wayconn_MJEA-660X1_Horizontal`上）、青い密閉ボックス（Z1、`Relay_SPDT_Omron_G6E`上） | | 標準フットプリント。モデルを設定（`Crystal_SMD_KDK_35.251_OnDFAS11`、`Crystal_SMD_KDS_9.830_OnSG8002JC`、`ModularJack_6P4C_Unshielded_DarkGrey_OnMJEA-660X1`、`Relay_Box_Blue_7.4x14.2x10mm_OnG6E`） | VRML + STEP | 基板写真からの「推定」 |

---

### Sega Super Prologue 21：メイン基板A（837-11135 'SATURN FOR KARAOKE'）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| CN1、黒のカードエッジソケット：1.27 mmピッチで片側70接点（計140）、72ポジションの中央にキー、足は千鳥4列 | （コネクタのシンボル） | `CardEdge_Socket_2x70_P1.27mm_Vertical_THT_CentreKey` | VRML + STEP | ポジション、キー、手前側の足の列は基板写真上で実測。見えない足の列は仮定、パッドは推定 |
| この基板のロットを837-11814と同じパッケージに載せた刻印入り本体：Sega 315-5690（VDP2、PQFP-160）、315-5688 9502、315-5687 9501（YMF292-F）、315-5778 9503、315-5744 5A3（FP-64）、MC68EC000FN12 0F90A（PLCC-68）、Panasonic MN414270SJ-08（SOJ-40）、NEC uPD4502161G5-A12（TSOP-II-50）、ロット行未判読のHM5241605TT17S、標準の`SOP-28_8.4x18.16mm_P1.27mm`上のEpson SRM20257LLM | | （標準またはライブラリのフットプリント。モデルを設定） | VRML + STEP | パッケージは837-11814と同じ。刻印は5.4 px/mmの基板写真から、読めなかった文字は省略 |
| 無地の本体：エジェクタ用のくぼみが2つある長さ54.8 mmのプラスチックDIP-42（IC7）、PQFP-168とFP-144J（IC10、IC1 / IC2）、315-5746 PLL（IC20） | | （標準またはライブラリのフットプリント。モデルを設定） | VRML + STEP | 刻印入り本体と同じ。DIP-42の長さは写真から |

---

### Sega Super Prologue 21：GU-2825-1 SCSI / MPEGオーディオカード（Denon、A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| B401、基板端をまたぐ黒のカードエッジプラグ：837-11135のCN1の相手側、1.27 mmピッチで片面70接点、72ポジションの中央にキー、両面にSMDパッド（番号はソケットと同じ） | （コネクタのシンボル） | `CardEdge_Plug_2x70_P1.27mm_Straddle_CentreKey` | VRML + STEP | ポジションとキーは基板写真上で実測。パッドはハウジングの下にあるため推定 |
| CN702A、黒の縦型2 x 35基板対基板コネクタ、1.27 mmピッチ（GU-2825-2のCN702Bの相手側） | （コネクタのシンボル） | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered`（下記）。モデルを`BtoB_2x35_P1.27mm_Vertical_Housing_Black`に設定 | VRML + STEP | 足の列とハウジングは写真から、CN702Bと一致。上面は未確認 |
| CN12A、茶色の上挿し2 x 19ソケット、2.0 mmピッチ（GU-2825-3のCN12Bと同じ部品）と、その手前にある1.778 mmピッチ22穴の空き列 | （コネクタのシンボル） | `PinSocket_2x19_P2.00mm_Vertical_AB`と`SIP-22_P1.778mm`（下記） | VRML + STEP（`PinSocket_2x19_P2.00mm_Vertical_Brown`） | 開口部（2.0 mmピッチで1列19個）は写真から。22穴は別の実装箇所で、1穴が開いているのを確認 |
| CN17A、オレンジのJST ZH B15B-ZR（15極、1.5 mm、上挿し。KiCad標準はB12Bまで） | （コネクタのシンボル） | `JST_ZH_B15B-ZR_1x15_P1.50mm_Vertical` | VRML + STEP | KiCadのZHのパッドと外形を15極に拡張。実装高さはJSTの5.6 mm |
| CN705、茶色のシュラウド付き2 x 19ヘッダ、2.0 mmピッチ、パッドA1-A19 / B1-B19、シルクどおりA1が右 | （コネクタのシンボル） | `BoxHeader_2x19_P2.00mm_Vertical_AB` | VRML + STEP | ピン列とシュラウドは写真から、高さは推定 |
| CN9A、黒の2 x 25エジェクタラッチ付きヘッダ、2.54 mmピッチ（SCSIバス）、高さ14 mm | （コネクタのシンボル） | 標準の`IDC-Header_2x25_P2.54mm_Latch9.5mm_Vertical`。モデルを`IDC-Header_2x25_P2.54mm_Latch_Vertical_H14_Black`に設定 | VRML + STEP | ピッチ、列、高さ、幅、側壁のスロット3つは写真の視差から。ラッチは閉じた状態で描画 |
| このカードのロットを837-11814と同じパッケージに載せた刻印入り本体：WD33C93BJM 9432 E（PLCC-44）、L64111QC MAD-UD2（QFP-100、'-30'なし）、MB89371AH 9421 Z44（QFP-48）、MB89363BH 9442 K19（QFP-80、0.8 mm）、SG-615P 19.6608 / 8.0000 MHz（ロット4440A）、ロット行未判読のSony CXD1175AM、無地のSony SOP-24。tbdの`SOP-20_5.3x12.6mm_P1.27mm`上のToshiba TC74ACT541F 9443H、標準の`SOIC-24W_7.5x15.4mm_P1.27mm`上のNational 74ACTQ543 P47AB、標準の`SOIC-16W_5.3x10.2mm`とtbdの`SOP-14_5.3x10.3mm`上のHitachi HD74AC138FP / AC04FP / AC08FP（ロット4G1T） | | （標準またはライブラリのフットプリント。モデルを設定） | VRML + STEP | パッケージは837-11814と同じか各メーカーの一般的な寸法。刻印は16 px/mmの基板写真から、読めなかった文字は省略 |

---

### Sega Super Prologue 21：GU-2825-2 ROMカード（Denon、A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| CN702B、黒の縦型2 x 35基板対基板ソケット、1.27 mmピッチ（GU-2825-1のCN702Aと嵌合）、足は2.54 mmピッチで千鳥4列 | （コネクタのシンボル） | `BtoB_2x35_P1.27mm_Vertical_THT_Staggered` | VRML + STEP（`BtoB_2x35_P1.27mm_Vertical_Socket_Black`） | 接点ピッチと列、見えている足の列、ハウジングは両カードの写真から。見えない3列の足は仮定 |
| RAX1 / RAX2、青のSIP-9抵抗ネットワーク、1.778 mm（0.07 in）ピッチ、寝かせ実装 | （抵抗ネットワークのシンボル） | `R_Array_SIP9_P1.778mm_Flat` | VRML + STEP | ピッチ、ピン列、本体は写真から。コンデンサの下に隠れたピンは本体の長さから数えた |
| CN911、赤の3極2.5 mm横差しヘッダ。この基板の番号はJSTのS3B-XH-Aと逆順 | （コネクタのシンボル） | `JST_XH_S3B-XH-A_1x03_P2.50mm_Horizontal_ReverseNumbered` | 標準のS3B-XH-Aモデル | KiCadのS3B-XH-Aのランドで、パッド番号を3-2-1に変更 |
| このカードの本体：Hitachi HD74HC541FP 4F2T（SOP-20）、無地のToshiba SOP-20、ロット一部判読のTC74ACT541Fとロット未判読のHD74AC138FP（tbd / 標準のランド上）。代用本体として、2端子の黒い部品（X703、`Crystal_SMD_HC49-SD`上）、黒いモールドコンデンサ（`CP_EIA-7343-31_Kemet-D`上）、モールドインダクタ（`L_2010_5025Metric` / `L_1812_4532Metric`上）、茶色の筒形フィルタ（tbdの`Filter_EMI_3Pin_SMD_P2.50mm_SP21`上） | | （ライブラリまたは標準のフットプリント。モデルを設定） | VRML + STEP | 刻印とサイズは約17 px/mmの基板写真から。読めなかった文字は省略 |

---

### Sega Super Prologue 21：GU-2825-3リアカード（Denon、A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| CN12B、茶色の上挿し2 x 19ソケット、2.0 mmピッチ、パッドA1-A19 / B1-B19はシルクどおり | （コネクタのシンボル） | `PinSocket_2x19_P2.00mm_Vertical_AB` | VRML + STEP（`PinSocket_2x19_P2.00mm_Vertical_Brown`） | 1列19個の開口部とハウジングは写真から、高さは推定 |
| IC67、1.778 mm（0.07 in）ピッチのスルーホール22個が1列に並んだ空き箇所 | （部品のシンボル） | `SIP-22_P1.778mm` | なし（空き箇所） | 穴、ピッチ、外形は写真から |
| CN18（DB-25ソケット）とCN19（DE-9プラグ）、L字、ボードロックは後列ピンと一直線、前列は基板端から6.5 mm | （コネクタのシンボル） | `DSUB-25_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm`、`DSUB-9_Pins_..._EdgePinOffset6.50mm_Housed_MountingHolesOffset9.34mm` | VRML + STEP | ロック、基板端、端のピン番号は写真から。ピングリッド、フランジ、シェルは規格寸法 |
| CN707 / CN708、ハーフピッチ50極L字レセプタクル、リベット留めの足板と上面の開いたインシュレータ付き | （コネクタのシンボル） | `Connector_3M_MDR_102-50_2x25_P1.27mm_Horizontal`（上記）。モデルを`Connector_HalfPitch50_RA_OpenTop_OnMDR102-50`に設定 | VRML + STEP | 写真から取ったリベット間隔（46.4 / 46.8）と後ろ2列の足が3Mのランドと一致。フランジは基板端で、リベットより6.8 mm前 |
| このカードの本体：日付コード未判読のMaxim MAX202CSE（標準の`SOIC-16_3.9x9.9mm_P1.27mm`上）、'B72'と刻印された黒いSMAダイオード（`D_SMA`上）、白い6.3 x 2.5 mm SMDヒューズ（モデルが付属しない`Fuse_2920_7451Metric`上）、黒い縦置きSIP-11ネットワーク（`R_Array_SIP11`上） | | 標準フットプリント。モデルを設定（`SOIC-16_3.9x9.9mm_MAX202CSE_DateUnread`、`D_SMA_B72`、`Fuse_SMD_White_6.3x2.5mm_OnFuse_2920`、`R_Array_SIP11_Standing_Black`） | VRML + STEP | サイズ、色、刻印は写真から |

---

### Sega Super Prologue 21：GU-2826-1ビデオカード（Denon、A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| CN921A / BとCN923A-D、単体のL字RCAジャック（黒）、中心接点は後方、側面にグランドラグ1つ | （コネクタのシンボル） | `RCA_Jack_Single_Horizontal_SideLug` | VRML + STEP（`RCA_Jack_Single_Horizontal_SideLug_Black`） | 中心接点の穴、ラグのブレード、ハウジングは写真から視差を補正して取得。高さは推定 |
| CN922、後方のタブでシールドを接地するmini-DIN 4。タブはL字の銅箔にはんだ付け | （コネクタのシンボル） | `MiniDIN-4_Horizontal_RearTab` | VRML + STEP（`MiniDIN-4_Horizontal_RearTab_Black`） | L字は写真から。ピンとシールドの脚は隠れているためMD-40SMから流用 |
| CN920、DE-9ソケット、L字、ボードロックは基板端から7.96 mm | （コネクタのシンボル） | `DSUB-9_Socket_Horizontal_P2.77x2.84mm_EdgePinOffset5.12mm_Housed_MountingHolesOffset7.96mm` | VRML + STEP | ロックと基板端は写真から。ピン列はGU-2825-3と同じくロックと一直線と仮定 |
| LF901 / LF902、茶色の4端子ブロックフィルタ | （部品のシンボル） | `Filter_4Pin_Block_P5.00x3.50mm` | VRML + STEP（`Filter_4Pin_Block_Brown_7.0x5.2mm`） | 本体と片側のリード列は写真から、もう片側の列は推定。部品は特定できていない |
| IC901、ランドのないシルク外形のみ（未実装） | | `Outline_Silk_3.3x8.0mm_NoPads` | なし | 外形は写真から |
| このカードの本体：平たく折り曲げた赤茶色のディップ形フィルムコンデンサ（標準の`C_Rect_L7.0mm_W3.5mm_P5.00mm`上）、`C_Disc_D5.0mm_W2.5mm_P2.50mm`のランドから傾いた丸いディップ形コンデンサ、裸のジャンパ線（標準の`R_Axial_DIN..._P5.08`から`P20.32mm`までのランド上） | | 標準フットプリント。モデルを設定（`C_Film_Dipped_RedBrown_BentFlat_OnC_Rect_P5.00mm`、`..._BentFlat_Lean_OnC_Rect_P5.00mm`、`C_Dipped_RedBrown_BentFlat_OnC_Disc_P2.50mm`、`Jumper_Wire_Bare_OnR_Axial_P5.08mm` ... `P20.32mm`） | VRML + STEP | 位置とサイズは写真から視差を補正して取得 |

---

### Sega Super Prologue 21：GU-2831-1ミキシング基板（Denon、A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| JK001 / JK004 / JK005 / JKX1 / JKX2、2段重ねRCAペア（黒、18.0 x 13.5 x 27.5 mm） | （コネクタのシンボル） | `RCA_Jack_2x1_Stacked_Horizontal_Black_18.0x13.5mm` | VRML + STEP | ハウジング、高さ、後方のラグは写真から。ピンは隠れているためRCJ-22のものを流用 |
| この基板の本体：Toshiba TC9273F-004（標準の`SOP-28_8.4x18.16mm_P1.27mm`上。450 milのSOP28-P-450-1.27に適合）、緑のキーコントロール用ジャック（tbdの`Jack_3.5mm_Kycon_STX-3120-3B_Horizontal`上）、すり割り付きシャフトの青灰色レベル調整用ボリューム（標準の`Potentiometer_Alps_RK09K_Single_Horizontal`上）、青いピアノ型DIPスイッチ（標準の`SW_DIP_SPSTx08_Piano_10.8x21.88mm_W7.62mm_P2.54mm`上） | | 標準またはライブラリのフットプリント。モデルを設定（`SOP-28_8.4x18.16mm_TC9273F-004_LotUnread`、`Jack_3.5mm_Green_OnSTX-3120-3B`、`Potentiometer_BlueGrey_SlottedShaft_OnRK09K`、`SW_DIP_SPSTx08_Piano_Blue`） | VRML + STEP | TC9273FはToshibaのデータシートから、刻印は写真から。そのほかはサイズと色を写真から取り、ピンはランドに合わせた |
| GU-2825-3のIC64用本体：Hitachi HD74HC14FP（ロット4F2T、tbdの`SOP-14_5.3x10.3mm_P1.27mm`上） | | モデルを`SOP-14_5.3x10.3mm_HD74HC14FP_4F2T`に設定 | VRML + STEP | 刻印はGU-2831-1を実装状態で撮った写真で判読（カードがその上に重なっている） |

---

### Sega Super Prologue 21：GU-2821-2フロントプレート基板（Denon、A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| RL301、NEC EA2-12 DPDT信号リレー（オレンジ） | （リレーのシンボル） | `Relay_DPDT_NEC_EA2` | VRML + STEP（`Relay_DPDT_NEC_EA2-12_Orange`） | NEC TOKIN EA2データシート（2002年8月）。色と刻印は写真から |
| LF011ともう1個の同型品、すり割り付きダークグレーの調整部を持つ緑の3連ブロック（可変LCフィルタと「推測」） | （部品のシンボル） | `Filter_Adjustable_3x_Block_8.4x26.2mm_P8.40mm` | VRML + STEP（`Filter_Adjustable_3x_Block_Green_8.4x26.2x12mm`） | 本体、高さ、調整部は写真から。ピンは隠れているため仮定。部品は特定できていない |

---

### Sega Super Prologue 21：GU-2831-3フロントボリューム基板（Denon、A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| この基板の本体：金属Dシャフト付きティール色の'103B'フロントボリュームと、板金フレームに入ったローレットシャフト付きの青い'103B'半固定抵抗（どちらも標準の`Potentiometer_Alps_RK09K_Single_Horizontal`上）、バネ付きのクリーム / 青のオルタネート式プッシュスイッチ（標準の`SW_Push_2P1T_Toggle_CK_PVA1xxH1xxxxxxV2`上）、ケースに穴が2つある金属スライドスイッチ（標準の`SW_E-Switch_EG1224_SPDT_Angled`上）、オレンジ茶色のディップ形ビーズ（標準の`R_Axial_DIN0207_L6.3mm_D2.5mm_P7.62mm_Horizontal`上） | | 標準フットプリント。モデルを設定（`Potentiometer_Teal_103B_DShaft_OnRK09K`、`Potentiometer_Blue_103B_KnurledShaft_Framed_OnRK09K`、`SW_Push_Latching_CreamBlue_Spring_OnPVA1`、`SW_Slide_Metal_TwoHoles_OnEG1224`、`Bead_Dipped_OrangeBrown_L7.0mm_OnR_Axial_P7.62mm`） | VRML + STEP | サイズ、色、刻印は写真から。ピンはランドに合わせた |

---

### Sega Super Prologue 21：Yamaha XR650 DC-DCモジュール（A版）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| このモジュールの本体：ラベル付きのYamaha PCD-2012 'DC-DC CONVERTER'ブリック（標準の`Converter_DCDC_TRACO_THN30-xxxx_THT`上、ピンは見えない）、黒い'151'ドラム型インダクタ（モデルが付属しない標準の`L_Bourns_SDR0604`上）、写真どおりの色のMiniMELF部品（`D_MiniMELF`上の黒とガラスのダイオード、`R_MiniMELF_MMA-0204`上の黄褐色の抵抗） | | 標準フットプリント。モデルを設定（`Converter_DCDC_Yamaha_PCD-2012_OnTHN30`、`L_Drum_Black_D5.6mm_151_OnSDR0604`、`D_MiniMELF_Black`、`D_MiniMELF_Glass`、`R_MiniMELF_Tan`） | VRML + STEP | サイズ、色、刻印は写真から。ブリックの高さとピンは仮定 |
| 後付け部品の本体：被覆付きの黒いワイヤーループ（GU-2831-1のJWX1、標準の`R_Axial_DIN0204_L3.6mm_D1.6mm_P5.08mm_Horizontal`上）、平たく折り曲げた青いD5 x 11の電解コンデンサ（GU-2825-1のC1X8、標準の`CP_Radial_D5.0mm_P2.50mm`上） | | 標準フットプリント。モデルを設定（`Jumper_Wire_Insulated_Loop_Black_OnR_Axial_P5.08mm`、`CP_Blue_D5.0x11mm_LyingFlat_OnCP_Radial_D5.0mm_P2.50mm`） | VRML + STEP | 各基板の写真から |

---

### Sega Super Prologue 21：A版の838-10834 CDドーターボード、電源ユニット、'Saturn PSU'のパーツ

ピントの甘い800 pxの写真から起こした簡易形状のモデルです。

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| 838-10834：ブラケット付きの2 x 50 1.0 mmドライブスロット（tbdの`Sega_Slot_2x50_P1.00mm_Staggered_Keyhole_SP21_CN11`上）、無地の2 x 50 0.8 mm基板対基板コネクタの本体（標準の`Samtec_ERF8-050-XX.X-DV_2x50_P0.8mm_Socket`上）、丸いメーカーロゴ以外は無地のFP-112（tbdのHitachi FP-112ランド上） | | ライブラリまたは標準のフットプリント。モデルを設定（`Sega_Slot_2x50_P1.00mm_Black_Bracket`、`Samtec_ERF8-050_Plug_Plain_Black`、`QFP-112_20x20mm_Hitachi_FP-112_RoundLogo`） | VRML + STEP | サイズは写真から |
| 電源ユニット：黒い10.6 x 25 x 14.7リレー（標準の`Relay_SPDT_Omron_G2RL-1`上）、基板端に折れたオリーブ色のバリスタ（`RV_Disc_D15.5mm_W5.4mm_P7.5mm`上）、実装されたピンだけを持つ黒と白のVH本体（標準のVHランド上）、フランジ付きの黒い2ピンコネクタ（`JST_VH_B2P3-VH`上）、寝かせたり折り曲げたりしたオレンジのディップ形コンデンサ、緑のスリーブを付けて立てた黄褐色の抵抗 | | 標準フットプリント。モデルを設定（`Relay_Black_10.6x25x14.7mm_OnG2RL-1`、`Varistor_Olive_D18mm_Bent_OnRV_Disc_P7.5mm`、`JST_VH_B5P-VH_1x05_P3.96mm_Vertical_Black_Pins135`、`JST_VH_B2P3-VH_1x02_P7.92mm_Vertical_Black` / `_White`、`JST_VH_B4P-VH_1x04_P3.96mm_Vertical_White_Pins14`、`Connector_2Pin_Flanged_Black_OnB2P3-VH`、`C_Dipped_Orange_Flat_OnC_Disc_P5.00mm`、`C_Disc_Orange_BentOver_OnC_Disc_P5.00mm`、`R_Axial_Upright_Tan_GreenSleeve_OnP2.54mm`） | VRML + STEP | サイズと色は写真から |
| Saturn PSU：縦型の分割ボビンラインチョーク（標準のBourns 8100上）、黄色いテープ巻きのトランス（標準のWuerth 750343373上）、小さなL字に曲げたヒートシンクとZ字に曲げた板（配置どおり標準のAAVID TO-263 / Stonecold HS-132ランド上）、寝かせた青いYコンデンサ | | 標準フットプリント。モデルを設定（`Choke_SplitBobbin_Yellow_OnBourns_8100`、`Transformer_YellowTape_22.5x17.5mm_OnWuerth_750343373`、`Heatsink_Bent_L_Small_OnAAVID_573300D00010G`、`Heatsink_Bent_Z_Plate_OnStonecold_HS-132`、`C_Disc_Blue_Flat_OnC_Disc_P5.00mm`） | VRML + STEP | サイズは写真から。ヒートシンクは調査データの配置に合わせて作成 |

---

### Sega Super Prologue 21：B版のDenon GU-2902-1表示ユニットのパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| `Denon_GU-2902-1_Meter_LED_Holder_3x11`：黒い3 x 11メーター用LEDホルダ、67.4 x 40.8 x 9.7 mm。パッドのない本体のみのパーツで、3D本体の窓にLEDのドームが入っている | | `Denon_GU-2902-1_Meter_LED_Holder_3x11` | VRML + STEP | 外形と窓は動画のフレームから取り、基板面の寸法に換算 |
| 長方形LEDライトバー、21.3 x 6.2 x 5 mm、緑・赤・薄緑（標準の`LED_Rectangular_W7.62mm_H4.55mm_P5.08mm_R3`上）、3桁0.56インチ赤色7セグメントモジュール、37.8 x 19 x 8 mm（標準の`CA56-12EWA`上、90°回転） | | 標準フットプリント。モデルを設定（`LED_LightBar_21.3x6.2x5mm_Green_OnRect7.62x4.55` / `_Red_` / `_PaleGreen_`、`Display_7Seg_3Digit_0.56in_37.8x19x8mm_Red_OnCA56-12`） | VRML + STEP | サイズと色は写真から |

---

### Sega Saturnのコントローラ用ソケット（Sega Super Prologue 21のSKC-1000パッドポート基板に実装されているもの）

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Saturnのコントローラ用ソケット、2.0 mmピッチ9接点、L字、シールドタブ`SH`2つ。モデルはソケット1個分で、`Sega_Saturn_Controller_Socket_Pair_P45.2mm`はペアの1つ目のソケットに2連一体成形の本体を描画 | | `Sega_Saturn_Controller_Socket_1x09_P2.00mm_Horizontal` | VRML + STEP | ピッチ、タブ、差し込み口、基板端は写真上で実測。穴径とパッドは独自に決定 |

---

### Sega Super Prologue 21：CDドライブ基板（Hitachi JA00292 'MECHA PWB'）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| ROHM BA6798S、4チャンネルBTL CDドライバ、放熱フィン付きSDIP-M24（1.778 mm、列間15.24、4.2 mmのフィン穴2つ） | | `SDIP-24_W15.24mm_P1.778mm_ROHM_SDIP-M24` | VRML + STEP、刻印入り | データシート。フィン穴と刻印は基板写真から |
| QFP-56、10 x 10 mm、0.65 mm（無地、1番ピンのくぼみ付き） | | `QFP-56_10x10mm_P0.65mm` | VRML + STEP | リード数とスパンは接写写真から。ランドはKiCadのMO-112 PQFP-52に準拠 |
| SSOP-16、4.4 x 6.6 mm、0.8 mm（ROHM SSOP-A16相当） | | `SSOP-16_4.4x6.6mm_P0.8mm` | VRML + STEP | ROHMパッケージカタログと基板写真 |
| フラットケーブル用ソケット、1.0 mmピッチ20接点をTHT千鳥2列、薄いグレー | | `FFC_1x20_P1.00mm_THT_Staggered_Horizontal` | VRML + STEP | 写真上で実測。高さは仮定 |
| 7 mmシールド付き可変コイル、ピン3 + 2とケースのラグ`SH`2つ | | `L_Shielded_Adjustable_7.4x7.4mm_P2.20x4.65mm` | VRML + STEP | はんだ付け部を1枚の写真上で実測。高さは仮定 |
| 23L / 24Tと刻印された白い縦型横調整半固定抵抗（標準の`Potentiometer_Runtron_RM-063_Horizontal`上）、丸いエンブレム入りのHitachi FP-64A QFP-64（標準の`PQFP-64_14x14mm_P0.8mm`上）、寝かせた茶色のディップ形部品（標準の`C_Disc_D7.5mm_W2.5mm_P5.00mm`上）、ベージュの16極1.0 mm FFCコネクタ（標準の`TE_1-84952-6_1x16-1MP_P1.0mm_Horizontal`上） | | 標準フットプリント。モデルを設定（`Trimmer_6mm_Upright_White_23L_OnRM-063` / `_24T_`、`QFP-64_14x14mm_Hitachi_FP-64A_RoundLogo`、`CP_Dipped_Brown_8.5x3.2mm_Flat_OnC_Disc_P5.00mm`、`FFC_1x16_P1.00mm_Beige_OnTE_1-84952-6`） | VRML + STEP | サイズと色は写真から |

---

### Sega Super Prologue 21：Phylonモデム基板（SKC-1000）のパーツ

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| ロングパッドのPLCC-44（外端±9.45 mm）。本体は印字入りのSignetics P80C32IBAA | | `PLCC-44_16.6x16.6mm_P1.27mm_LongPads` | VRML + STEP、刻印入り | パッド端と刻印は基板写真上で実測 |
| PLCC-68のPhylon 0202とPHY115P-2（`PLCC-68_24.2x24.2mm_P1.27mm_LongPads`上） | | モデルを設定（`PLCC-68_24.2x24.2mm_Phylon_0202`、`PLCC-68_24.2x24.2mm_Phylon_PHY115P-2`） | VRML + STEP、刻印入り | 刻印は基板写真上で実測 |
| 3極ガス入り放電管（アレスタ）、Ø8 x 13 mm、寝かせ実装、5.0 mm間隔のリード3本 | | `GDT_3Electrode_D8.0mm_L13.0mm_P5.00mm_Horizontal` | VRML + STEP | 本体は写真上で実測。リードは推測 |
| 6極横差しモジュラージャック、基板ピンは1.27 mmピッチで2.54間隔の2列、グレー、高さ13 mm | | `ModularJack_6P6C_Horizontal_P1.27mm_Staggered` | VRML + STEP | ピッチは基板のピン表記から。本体は写真上で実測 |
| 3.9 mmと5.3 mmの本体に兼用できるSOランド：8、14、16ピン、パッド長3.6 mm、外側から外側まで12.0 mm | | `SO-8_3.9-5.3mm_P1.27mm_LongPads`、`SO-14_...`、`SO-16_...` | 標準のSOIC | 基板写真上で実測 |
| 上面に窓のある2.0 mm横差しヘッダ（ベージュ13極と白6極、標準のJST PH Sタイプ上）、銅バンド付きで寝かせたEI-30ライントランス（標準の`Transformer_CHK_EI30-2VA_1xSec`上）、赤いディップ形フィルムコンデンサ（標準の`C_Rect_L18.0mm_W5.0mm_P15.00mm_FKS3_FKP3`上）、濃緑のディスクバリスタ（標準の`RV_Disc_D12mm_W5mm_P7.5mm`上）、黄色いディップ形ビーズ（標準の`R_0805_2012Metric`上） | | 標準フットプリント。モデルを設定（`Header_1x13_P2.00mm_SideEntry_Windowed_Beige_OnJST_PH_S13B`、`Header_1x06_..._White_OnJST_PH_S6B`、`Transformer_EI30_LyingFlat_CopperBand_OnCHK_EI30-2VA`、`C_Film_Dipped_Red_18x4.5x12.5mm_OnC_Rect_P15.00mm`、`Varistor_Disc_DarkGreen_D10mm_W3mm_OnRV_Disc_P7.5mm`、`Bead_Dipped_Yellow_D3.6mm_Leaded_OnR_0805`） | VRML + STEP | サイズと色は写真から |

---

### ベーグル関連

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| Pericom PT8A2514A、トースターコントローラ（タイマー、解凍、温め直し、ベーグル）、DIP-8 | `PT8A2514A` | 標準の`Package_DIP:DIP-8_W7.62mm` | 標準 | Pericomデータシート（正確） |
| HS-11036圧入式ヒートシンク：プレーンベーグル、110 x 36 mm | `HS-11036`、SPICE用に`HS-11036_Thermal` | `Heatsink_Bagel_HS-11036_D110mm_H36mm` | 着色VRML + STEP | 自作データシートを`docs/datasheets/`に収録（公称外形） |

---

### KiCad標準ライブラリで足りるもの

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| APMemory APS6404L / ESP-PSRAM64H、8 MB QSPI PSRAM（Teensy 4.1の増設用） | 標準の`Memory_RAM:APS6404L-SQRx-SN` | 標準の`Package_SO:SOIC-8_3.9x4.9mm_P1.27mm` | 標準 | データシート（SOP-8 150 mil） |
| TI SN74AHCT125N、4回路バスバッファ | 標準の`74xx:74AHCT125` | 標準の`Package_DIP:DIP-14_W7.62mm` | 標準 | データシート |
| onsemi H11L1M、シュミットトリガ出力フォトカプラ | 標準の`Isolator:H11L1` | 標準の`Package_DIP:DIP-6_W7.62mm` | 標準 | データシート |
| Recom R-78E5.0-0.5、スイッチングレギュレータ、SIP-3 | 標準の`Regulator_Switching:R-78E5.0-0.5` | 標準の`Converter_DCDC:Converter_DCDC_RECOM_R-78E-0.5_THT` | 標準 | データシート |
| Same Sky SJ1-3523N、3.5 mmステレオジャック | 標準の`Connector_Audio:AudioJack3` | 標準の`Connector_Audio:Jack_3.5mm_CUI_SJ1-3523N_Horizontal` | 標準 | データシート |
| TE 2485264-2（14ピン）と1-2199298-1（6ピン）、DIPソケット | （ICのシンボルを使用） | 標準の`Package_DIP:DIP-14_W7.62mm_Socket`、`DIP-6_W7.62mm_Socket` | 標準 | TE図面 |
| Lite-On LTL-4221N / LTL-4231N、3 mm LED | 標準の`Device:LED` | 標準の`LED_THT:LED_D3.0mm` | 標準 | データシート（T-1） |
| Yageo MFR-25、1/4 W金属皮膜抵抗 | 標準の`Device:R` | 標準の`Resistor_THT:R_Axial_DIN0207_L6.3mm_D2.5mm_P10.16mm_Horizontal` | 標準 | |
| Vishay K104K15X7RF5TL2、0.1 µF 2.5 mm MLCC | 標準の`Device:C` | 標準の`Capacitor_THT:C_Disc_D5.0mm_W2.5mm_P2.50mm` | 標準 | Kシリーズのデータシート |
| Würth 61304011121 / 61302011821ヘッダ、Samtec SSW-122-01-T-Sソケット | 標準の`Connector_Generic:Conn_01xNN` | 標準の`PinHeader_1x40`、`PinSocket_1x20`、`PinSocket_1x22` | 標準 | データシート |
| 3M N2516-6002RB、2x8ボックスヘッダ | 標準の`Connector_Generic:Conn_02x08_Odd_Even` | 標準の`Connector_IDC:IDC-Header_2x08_P2.54mm_Vertical` | 標準 | |
| Panasonic EEU-FC1J470（47 µF 63 V、8 x 11.5、3.5 mm）とEEU-FC1H220（22 µF 50 V、5 x 11、2 mm） | 標準の`Device:C_Polarized` | 標準の`Capacitor_THT:CP_Radial_D8.0mm_P3.50mm`、`CP_Radial_D5.0mm_P2.00mm` | 標準 | 商社のデータ |
| Rohm DTA114E / DTC114Eデジタルトランジスタ、Toshiba 2SA1162 / 2SC2712（ハーモニー基板のQ2-Q9、刻印は読んだが未検証） | 標準の`Transistor_BJT:DTA114E`、`DTC114E`、`Device:Q_PNP_BEC` / `Q_NPN_BEC` | 標準の`Package_TO_SOT_SMD:SOT-23`、`SC-59` | 標準 | 捺印コード |
| シュラウド付き電線対基板ヘッダ（ハーモニー基板のCN7-CN17、PH4P）：ピッチは約2.5 mmと2.0 mm、未実測 | 標準の`Connector_Generic:Conn_01xNN` | 候補として標準の`Connector_JST:JST_XH_BnB-XH-A_1xNN_P2.50mm_Vertical`、`JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical` | 標準 | ピッチは写真から推定 |

---

### ユニバーサル基板

| パーツ | シンボル | フットプリント | 3D | 形状の出典 |
|---|---|---|---|---|
| ElectroCookie、フルサイズのはんだ付け用ブレッドボード基板 | （機構部品） | `ElectroCookie_Breadboard_Full` | | メーカー図面（正確）、電源レールは写真から |
| ProtoSupplies PSB-1、DC入力付きマイコン用ユニバーサル基板 | （機構部品） | `ProtoSupplies_PSB-1`、`ProtoSupplies_PSB-1_DCKit` | 基板STEP（素の状態 / キット実装状態）。DCKitのキャリアにはキット部品も表示 | メーカー図面、CADレンダリング、基板の実物 |
| PSB-1を描き直すのに使ったパーツ群 | | `ProtoSupplies_PSB-1_Grid`、`PSB-1_Header_2x20_Breakout`、`PSB-1_Header_2x10_Staggered_Breakout` | | 同上 |
| M3六角スペーサ、6 mm（機構部品、パーツプレビューで使用） | （機構部品） | `Standoff_M3_H6mm` | VRML + STEP | 公称値 |

ほかに、シルク用ロゴのフットプリントもそれぞれ2サイズずつ入っています（`Logo_TBD_*`、`Logo_Star_*`）。F.SilkS上の塗りつぶしポリゴンだけでできたパッドなしのフットプリントで、`tools/gen_logos.py`でPNGから生成しています。スクリプトに自分の画像を渡せば、ほかのロゴも作れます。

`docs/components.md`には各パーツの説明と全寸法の出典をまとめてあり、まだ推定どまりの箇所もはっきり書いてあります。

## 手動でインストール

[クイックスタート](#クイックスタート)のインストーラを使えば、ここに書いた作業はすべて自動で済みます。

KiCad 9.0が必要です（ファイルが9.0の形式のため）。

1. このリポジトリをクローンかダウンロードして、今後動かさない場所に置きます（例：`~/kicad/tbd-kicad`）。
2. KiCadで*設定 > パスを設定*を開き、変数`TBD_KICAD_DIR`を追加して、値にそのディレクトリを指定します。フットプリントは3Dモデルを`${TBD_KICAD_DIR}/lib/3d/...`で参照しているので、これを設定しないとモデルが表示されません。`docs/datasheets/`にあるベストエフォートのデータシートも、同じ変数を通して各シンボルからリンクしています。同じ場所に日本語（`_ja`）、フランス語（`_fr`）、スペイン語（`_es`）の機械翻訳版も置いてありますが、内容が食い違う場合は英語版が優先です。
3. *設定 > シンボル ライブラリーを管理*の「グローバル ライブラリー」タブで、`${TBD_KICAD_DIR}/lib/tbd.kicad_sym`をニックネーム`tbd`で追加します。
4. *設定 > フットプリント ライブラリーを管理*の「グローバル ライブラリー」タブで、`${TBD_KICAD_DIR}/lib/tbd.pretty`をニックネーム`tbd`で追加します。

ニックネームは`tbd`のままにしておいてください。各シンボルの「フットプリント」フィールドには最初から`tbd:<footprint>`が入っているので、シンボルを置くだけでフットプリントと3Dモデルまで付いてきて、割り当ての手間はありません。グローバルではなく特定のプロジェクトだけで使いたいときは、`projects/teensy-panel/sym-lib-table`と`fp-lib-table`をプロジェクトファイルの横にコピーし、パスを書き換えてください。

パス変数を使わない場合は、ライブラリを絶対パスで追加し、`lib/tbd.pretty/*.kicad_mod`の中の`${TBD_KICAD_DIR}`を一括置換してください。リポジトリのほかの部分はこの変数に依存していません。

## 決まりごと

- **ピン番号はモジュールのシルクかメーカー図面に従います**。基板を読むときと同じ順に数えています（TeensyとESP32のシンボルは上流の番号付けのまま）。ピン名はモジュールに印刷されている名前です。
- **L字ピンヘッダのモジュール**（KY-040、TK103）には*キャリア*フットプリントを用意しています。1xNの穴の列に、モジュールが-Y側で垂直に立つ形です。3Dモデルでもモジュールは立った状態で表示されます。
- **ストレートピンヘッダのモジュール**は、はんだ付けしたオスピンヘッダの上に載った状態でモデリングしていて、モジュールの基板はキャリアから2.54 mm上にあります。
- **ユニバーサル基板**のパッドには、属するネットの名前を付けています（ElectroCookieなら12行目のA-Eの穴は`L12`、PSB-1なら`G`、`V1`-`V7`、`VIN`、`a7`など）。そのため、同じストリップやレールの穴はすべて同じパッド番号になります。これらのフットプリントにある銅箔のラインは3D表示用の飾りです。KiCad 9は同じ番号のパッドを接続済みとは見なさないので、ストリップのつながりをラッツネストに反映させたいときは、ストリップに沿って基板側に配線を足してください（やり方は`projects/teensy-panel`を参照）。
- **取付穴**は、メーカーの基板がメッキしている場合を除いてメッキなしです（Adafruitのものはメッキあり）。
- **ロゴのフットプリント**は基板専用で、部品表と部品配置ファイルからは除外されます。裏面に置くときは反転してください。

## どのくらい正確か

「正確」とあるものは、メーカーのCAD、寸法入り図面、STEPファイルのいずれかから形状を取ったもので、そのまま穴あけに使って大丈夫です。写真から測ったもの（GC9A01の外形と穴、KY-040の基板サイズ、RP2040-Zeroの裏面パッド、ElectroCookieのレール長、PSB-1の入力部の部品位置）は近い値ですが、パネルを加工する前にノギスで確認してください。PSB-1のフットプリントでは、メーカーのレンダリングで7本のVバス列が別々の銅箔として描かれているので、別々のネットのままにしています。手元の基板を測ってつながっていたら、`tools/psb1_geometry.py`で`V_COMMON = True`にしてください。

間違いを見つけたら、実測値か図面を添えてissueを立ててください。ジェネレータ側で直します。

## サンプルプロジェクト

- **`projects/teensy-panel`**：ElectroCookie基板の上に組んだTeensy 4.1のフロントパネル（丸型ディスプレイ、エンコーダ、I2S DAC）です。この基板は製造用データではなく組み立てガイドで、ソケット、モジュール、すべてのジャンパ線を穴から穴へ配線してあり、3Dビューアーでは22 AWGの線として表示されます。配線表（`WIRING.md`）とカットリスト（`WIRES.md`）付き。
- **`projects/parts-preview`**：下の画像の基板です。ほかのパーツをすべて並べて、3Dビューアーで眺められるようにしてあります。PSB-1は6 mmスペーサに載せた別基板として置き、小さなブレイクアウト基板を挿しています。
- **`projects/midi-shield`**：K194725ASJH Arduino MIDIシールドを描き直したものです。回路図（6N138入力、TX出力、THRU、書き込み切替スイッチ、リセット、D2-D13とA0-A5をプロト列に引き出し）と、実物を真上から見た座標系で配線済みの2層レイアウトがあり、`MIDI_Shield_K194725ASJH`フットプリントと`lib/3d/MIDI_Shield_K194725ASJH.step`の元データにもなっています。シールドを構成するDIN-5ソケットとスライドスイッチのフットプリントもここで追加しています。
- **`projects/psb-1`**：ProtoSupplies PSB-1そのものをKiCadで描き直したものです。DC入力部とヘッダの回路図、全バス・ストリップ・ブレイクアウト配線を含むフルレイアウト、それに基板ファイルが2つ（部品キット実装済みの`psb-1.kicad_pcb`と、販売時の素の状態の`psb-1-bare.kicad_pcb`）あります。`lib/3d/ProtoSupplies_PSB-1*.step`はここからエクスポートしています。

![プレビュー用基板に全パーツを並べたところ](docs/images/parts-preview.png)

![3Dビューアーで見たteensy-panel](docs/images/teensy-panel.png)

![3Dビューアーで見たmidi-shield](docs/images/midi-shield.png)

## ディレクトリ構成と再生成

```
install.sh, .zsh, .ps1    インストーラ
lib/tbd.kicad_sym         全シンボル                    <- tools/gen_lib.py
lib/tbd.pretty/           全フットプリント              <- tools/gen_lib.py, tools/gen_logos.py
lib/3d/                   VRML + STEPの3Dモデル         <- tools/build_models.py（FreeCAD）。TeensyのSTEPはXenGiから
                                                           *_<Colour> <- tools/colour_stock_models.py（KiCadのモデルから）
lib/spice/                シミュレーションモデル
lib/vendor/               ジェネレータが読む上流のファイルとそのライセンス
artwork/                  ロゴの元データとlogos.json。rom-bodies/にはラベル付きROMの仕様ファイル
docs/components.md        パーツの解説と寸法の出典
projects/                 サンプルプロジェクト          <- tools/gen_teensy_panel.py, gen_parts_preview.py, gen_psb1.py
tools/                    ジェネレータ（Python 3。プロジェクトにはKiCadのpcbnewモジュール、モデルにはFreeCADを使用）
```

```
python3 tools/gen_lib.py                        # シンボルとフットプリント
freecad.cmd tools/build_models.py               # 3D本体（FreeCADが読めるパスから実行すること。snap版からは/tmpが見えない）
EPROM_LABEL=<spec.json> freecad.cmd tools/build_models.py    # 仕様ファイルからチップ本体を1つだけ生成（ラベル付きEPROMや、ROM個別のロット刻印など。artwork/rom-bodies/）
blender -b --factory-startup -P tools/build_bagel.py    # HS-11036ベーグル：VRML、.blend、画像（Blender 5）
python3 tools/colour_stock_models.py           # 標準のJST・IDC・ピンヘッダモデルのハウジング色違い版（バリエーションはスクリプト内に記載）
python3 tools/gen_logos.py artwork/logos.json   # ロゴのフットプリント（potraceが必要）
python3 tools/gen_teensy_panel.py               # projects/teensy-panel
python3 tools/gen_parts_preview.py              # projects/parts-preview
python3 tools/gen_psb1.py                       # projects/psb-1（形状はtools/psb1_geometry.pyでgen_lib.pyと共有）
python3 -I tools/eagle_dump.py <board.brd>      # EagleCAD基板のパッド・外形・ネットを書き出す（新規パーツ作成用）
```

パーツを追加するには、`gen_lib.py`にブロック（シンボルのピンリスト、パッド座標、外形）を足し、本体も欲しければ`build_models.py`にビルダーを書きます。コミット前には`kicad-cli sym export svg`、`kicad-cli fp export svg`、サンプル回路図に対する`kicad-cli sch erc`、サンプル基板に対する`kicad-cli pcb render`でチェックしています。

## 外部由来のファイル

`lib/vendor/`には再配布できる上流のソースを置いています。XenGiのTeensyライブラリ（MIT）、EspressifのKiCadライブラリ（CC-BY-SA 4.0、KiCad 10形式から変換）、AdafruitのEagleCAD基板（CC-BY-SA 3.0）です。再配布条件がはっきりしないメーカーのファイルや資料はここには複製せず、入手元を`docs/components.md`に書いています。TK103のフットプリントに3Dモデルがないのはそのためです。

## ライセンス

ライブラリ本体はKiCad library exception付きのCC-BY-SA 4.0、ツールはMIT、同梱している外部のファイルはそれぞれのライセンスに従います。詳しくは`LICENSE.md`を参照してください。