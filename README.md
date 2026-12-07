# Metric Fasteners 3D CAD Library (STEP AP214)

Open-source collection of **17 lightweight ISO-10303-21 STEP (AP214) 3D CAD models** and Python engineering utilities for standard metric fasteners—covering **DIN 933, DIN 931, DIN 912, ISO 7380-1, DIN 934, ISO 4032, and ISO 7089**.

Maintained by [Wenzhou Shuangpeng Standard Parts Co., Ltd. (Shuangpeng Fasteners)](https://shuangpengfasteners.com/) for mechanical engineers, CAD designers, robotics builders, and OEM sourcing teams.

---

## Why Use This Library?

- **Lightweight Assembly-Ready B-Rep Solids**: Exported via FreeCAD / Open CASCADE STEP processor 7.8 (5–14 KB per part) without heavy helical thread mesh bloat, keeping large SolidWorks, Inventor, Fusion 360, Creo, NX, and Onshape assemblies responsive.
- **Standard-Verified Dimensions**: Geometry follows nominal DIN / ISO head height, wrench across-flats (`s`), and washer OD/ID specifications.
- **Machine-Readable Catalog & Scripts**: Includes `data/catalog.csv`, a zero-dependency Python CLI weight & 25 kg export carton estimator (`scripts/fastener_spec_weight.py`), and a parametric FreeCAD STEP generator (`scripts/generate_fasteners_freecad.py`).
- **Permissive MIT License**: Free for commercial, industrial, and educational CAD projects.

---

## Included STEP Models (17 Parts)

### 1. Hex Bolts — DIN 933 (Full Thread) & DIN 931 (Partial Thread)

| Part ID | Standard | Size & Length | Wrench `s` (mm) | Head `k` (mm) | Approx. Weight (Carbon Steel) | STEP Model |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `DIN933-M8x30` | DIN 933 / ISO 4017 | M8 × 30 | 13 | 5.3 | 15.2 g | [DIN933_M8x30.step](models/din-933-931-hex-bolts/DIN933_M8x30.step) |
| `DIN933-M10x40` | DIN 933 | M10 × 40 | **17** | 6.4 | 32.8 g | [DIN933_M10x40.step](models/din-933-931-hex-bolts/DIN933_M10x40.step) |
| `DIN933-M10x50` | DIN 933 | M10 × 50 | **17** | 6.4 | 38.9 g | [DIN933_M10x50.step](models/din-933-931-hex-bolts/DIN933_M10x50.step) |
| `DIN933-M12x60` | DIN 933 | M12 × 60 | **19** | 7.5 | 64.5 g | [DIN933_M12x60.step](models/din-933-931-hex-bolts/DIN933_M12x60.step) |
| `DIN931-M16x60` | DIN 931 / ISO 4014 | M16 × 60 | 24 | 10.0 | 121.0 g | [DIN931_M16x60.step](models/din-933-931-hex-bolts/DIN931_M16x60.step) |

> **Important Sourcing Note (DIN 933 vs. ISO 4017 Wrench Flats):**  
> Four metric sizes—**M10, M12, M14, and M22**—use different across-flats widths (`s`) between DIN 933 (17 / 19 / 22 / 32 mm) and ISO 4017 (16 / 18 / 21 / 34 mm). For full dimensional tables and socket clearance guidance, see our [DIN 933 vs ISO 4017 Comparison Guide](https://shuangpengfasteners.com/din-933-vs-iso-4017).

### 2. Socket Head Cap Screws — DIN 912 / ISO 4762

| Part ID | Standard | Size & Length | Hex Drive `s` (mm) | Head Dia `dk` (mm) | Head Height `k` (mm) | STEP Model |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `DIN912-M6x20` | DIN 912 / ISO 4762 | M6 × 20 | 5 | 10.0 | 6.0 | [DIN912_M6x20.step](models/din-912-socket-head-cap-screws/DIN912_M6x20.step) |
| `DIN912-M8x30` | DIN 912 / ISO 4762 | M8 × 30 | 6 | 13.0 | 8.0 | [DIN912_M8x30.step](models/din-912-socket-head-cap-screws/DIN912_M8x30.step) |
| `DIN912-M10x40` | DIN 912 / ISO 4762 | M10 × 40 | 8 | 16.0 | 10.0 | [DIN912_M10x40.step](models/din-912-socket-head-cap-screws/DIN912_M10x40.step) |

Need additional lengths (M3–M24, Grade 8.8 / 10.9 / 12.9) or dimension charts? Browse the [DIN 912 Socket Head Cap Screws Reference](https://shuangpengfasteners.com/socket-head-screws).

### 3. Button Head Socket Screws — ISO 7380-1

| Part ID | Standard | Size & Length | Hex Drive `s` (mm) | Head Dia `dk` (mm) | Head Height `k` (mm) | STEP Model |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `ISO7380-M6x20` | ISO 7380-1 | M6 × 20 | 4 | 10.5 | 3.3 | [ISO7380_M6x20.step](models/iso-7380-button-head-screws/ISO7380_M6x20.step) |
| `ISO7380-M8x30` | ISO 7380-1 | M8 × 30 | 5 | 14.0 | 4.4 | [ISO7380_M8x30.step](models/iso-7380-button-head-screws/ISO7380_M8x30.step) |
| `ISO7380-M10x40` | ISO 7380-1 | M10 × 40 | 6 | 17.5 | 5.5 | [ISO7380_M10x40.step](models/iso-7380-button-head-screws/ISO7380_M10x40.step) |

### 4. Metric Hex Nuts & Flat Washers — DIN 934, ISO 4032 & ISO 7089

| Part ID | Standard | Size | Wrench `s` / ID (mm) | Thickness / Height (mm) | OD (mm) | STEP Model |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `DIN934-M8` | DIN 934 | M8 | 13 | 6.5 | — | [DIN934_M8_nut.step](models/din-934-iso-7089-nuts-washers/DIN934_M8_nut.step) |
| `DIN934-M10` | DIN 934 | M10 | **17** | 8.0 | — | [DIN934_M10_nut.step](models/din-934-iso-7089-nuts-washers/DIN934_M10_nut.step) |
| `DIN934-M12` | DIN 934 | M12 | **19** | 10.0 | — | [DIN934_M12_nut.step](models/din-934-iso-7089-nuts-washers/DIN934_M12_nut.step) |
| `DIN934-M16` | DIN 934 | M16 | 24 | 13.0 | — | [DIN934_M16_nut.step](models/din-934-iso-7089-nuts-washers/DIN934_M16_nut.step) |
| `ISO4032-M10` | ISO 4032 | M10 | **16** | 8.4 | — | [ISO4032_M10_nut.step](models/din-934-iso-7089-nuts-washers/ISO4032_M10_nut.step) |
| `ISO7089-M10` | ISO 7089 / DIN 125-A | M10 | 10.5 ID | 2.0 | 20.0 | [ISO7089_M10_washer.step](models/din-934-iso-7089-nuts-washers/ISO7089_M10_washer.step) |

---

## Using the Included Python Scripts

### 1. Fastener Catalog & 25 kg Export Carton Weight CLI (Zero Dependencies)

Requires Python 3.9+ (standard library only):

```bash
# List all 17 STEP models and nominal dimensions
python scripts/fastener_spec_weight.py list

# Estimate weight per 1,000 pcs and 25 kg export carton count for 10,000 pcs DIN 933 M10x40
python scripts/fastener_spec_weight.py weight --standard DIN933 --size M10 --length 40 --qty 10000 --material carbon-steel

# Compare ISO 4017 M10x40 in SS304 stainless steel
python scripts/fastener_spec_weight.py weight --standard ISO4017 --size M10 --length 40 --qty 5000 --material ss304
```

For multi-line fastener BOMs, pallet weight planning, and interactive browser calculations without installing Python, use our free online [Metric Fastener Weight & 25 kg Export Carton Calculator](https://shuangpengfasteners.com/fastener-weight-calculator).

### 2. Parametric FreeCAD STEP Generator

If you need additional lengths or custom diameters, run the parametric script inside **FreeCAD** or headless **FreeCADCmd**:

```bash
FreeCADCmd scripts/generate_fasteners_freecad.py --out ./custom_steps
```

---

## CAD Software Compatibility

All `.step` files conform to **ISO-10303-21 AP214** and import cleanly into:
- **SolidWorks** (`File -> Open -> STEP AP203/214`)
- **Autodesk Fusion 360 / Inventor**
- **FreeCAD** (native Open CASCADE kernel)
- **PTC Creo / Siemens NX / CATIA / Onshape / Rhino**

Units are strictly in **millimeters (mm)** with the underside of the fastener head positioned at `Z = 0` for fast concentric + coincident assembly mating.

---

## Repository Structure

```text
metric-fasteners-cad-library/
├── models/
│   ├── din-933-931-hex-bolts/           # 5 STEP files (DIN 933 & DIN 931)
│   ├── din-912-socket-head-cap-screws/  # 3 STEP files (DIN 912 / ISO 4762)
│   ├── iso-7380-button-head-screws/     # 3 STEP files (ISO 7380-1)
│   └── din-934-iso-7089-nuts-washers/   # 6 STEP files (DIN 934, ISO 4032, ISO 7089)
├── data/
│   └── catalog.csv                      # Machine-readable specs & weights
├── scripts/
│   ├── fastener_spec_weight.py          # Standalone Python 3 weight & packing CLI
│   └── generate_fasteners_freecad.py    # Parametric FreeCAD STEP AP214 generator
├── index.html                           # Static documentation portal (GitHub Pages root)
├── LICENSE                              # MIT License
└── README.md
```

---

## About the Maintainer

This open-source library is published and maintained by **[Wenzhou Shuangpeng Standard Parts Co., Ltd.](https://shuangpengfasteners.com/)** (established 2011 in Wenzhou, Zhejiang, China)—a direct manufacturer of carbon steel & alloy steel DIN/ISO hex bolts, socket head cap screws, nuts, washers, anchors, and [custom fasteners per drawing](https://shuangpengfasteners.com/custom-fasteners) via multi-station cold heading, hot forging, and CNC turning.

- **Official Website**: https://shuangpengfasteners.com/
- **Online Fastener Weight Calculator**: https://shuangpengfasteners.com/fastener-weight-calculator
- **Engineering & OEM Inquiries**: sales@shuangpengfasteners.com
