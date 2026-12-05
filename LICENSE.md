# Licences

**Library content** (`lib/tbd.kicad_sym`, `lib/tbd.pretty/`, `lib/3d/`, `docs/`, `projects/`) is licensed under the
[Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/) licence
(CC-BY-SA 4.0), the same terms as the official KiCad libraries, with the same exception: using these symbols,
footprints and models in a circuit design does not make the design a derivative work, and no attribution is required
in manufactured boards or their files.

Vendored items keep their own terms, which are compatible with the above:

- `lib/vendor/teensy/` and `lib/3d/Teensy_4.1_Assembly.*` from [XenGi/teensy_library](https://github.com/XenGi/teensy_library)
  and [XenGi/teensy.pretty](https://github.com/XenGi/teensy.pretty): MIT, Copyright (c) 2015 Ricardo Band.
- `lib/vendor/espressif/` and the `ESP32-S3-DevKitC-1` symbol/footprint from
  [espressif/kicad-libraries](https://github.com/espressif/kicad-libraries): CC-BY-SA 4.0.
- `lib/vendor/adafruit/` (EagleCAD board files for the PCM510x I2S DAC, TXB0104 and BSS138 level shifter breakouts,
  with Adafruit's READMEs and licence texts alongside) from Adafruit's GitHub repositories: CC-BY-SA 3.0, designed by
  Limor Fried/Ladyada for Adafruit Industries. The `Adafruit_*` footprints and 3D models were measured from them.
- `lib/3d/JST_XH_*_<Colour>.*`, `lib/3d/JST_PH_*_<Colour>.*`, `lib/3d/IDC-Header_*_<Colour>.*` and `lib/3d/PinHeader_*_<Colour>.*`: the [KiCad library](https://gitlab.com/kicad/libraries/kicad-packages3D)'s
  JST, IDC and pin-header models (CC-BY-SA 4.0 with the same exception, KiCad Library Team) with only the housing colour changed, by
  `tools/colour_stock_models.py`.

**Tools** (`tools/`) are licensed under the MIT licence:

```
MIT License

Copyright (c) 2026 Matt (tbdtechpro)

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```

Part names and vendor references are used for identification only. Dimensions were taken from the vendors' public
drawings and photos; see `docs/components.md` for the source of each and for what is still unverified.
