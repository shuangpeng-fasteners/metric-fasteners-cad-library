# Metric Fasteners 3D CAD Library v2.0 (147 STEP Models · 24 DIN/ISO Standards)

Open-source collection of **147 lightweight ISO-10303-21 STEP (AP214) 3D CAD models**, **147 annotated dimensional PNG drawings**, machine-readable CSV/JSON catalogs, and Python engineering utilities covering **24 standard metric fastener families**.

Maintained by [Wenzhou Shuangpeng Standard Parts Co., Ltd. (Shuangpeng Fasteners)](https://shuangpengfasteners.com/) (ISO 9001:2015 Certified, Cert No. `35826Q00963R001`) for mechanical engineers, CAD designers, robotics builders, and OEM sourcing teams.

- **Interactive Visual 147-Part Catalog (Netlify Mirror)**: https://shuangpeng-fasteners-cad.netlify.app/
- **GitHub Pages Portal**: https://shuangpeng-fasteners.github.io/metric-fasteners-cad-library/
- **Free Online Fastener Weight & 25kg Carton Calculator**: https://shuangpengfasteners.com/fastener-weight-calculator

![Overview of 24 DIN and ISO Metric Fasteners](renders/_overview_annotated.png)

---

## Included Standards Summary (24 Families · 147 STEP Models)

| Standard | ISO Equivalent | Fastener Family | STEP Count | Specification Guide |
| :--- | :--- | :--- | :---: | :--- |
| **DIN 933** | ISO 4017 | Hex Bolts (Full Thread) | 32 | [View Specs](https://shuangpengfasteners.com/hex-bolts) |
| **DIN 931** | ISO 4014 | Hex Bolts (Partial Thread) | 5 | [View Specs](https://shuangpengfasteners.com/hex-bolts) |
| **DIN 912** | ISO 4762 | Socket Head Cap Screws | 17 | [View Specs](https://shuangpengfasteners.com/socket-head-screws) |
| **ISO 7380** | ISO 7380-1 | Button Head Socket Screws | 6 | [View Specs](https://shuangpengfasteners.com/socket-head-screws) |
| **DIN 7991** | ISO 10642 | Countersunk Socket Head Screws | 4 | [View Specs](https://shuangpengfasteners.com/socket-head-screws) |
| **DIN 913** | ISO 4026 | Hex Socket Set Screws (Flat) | 3 | [View Specs](https://shuangpengfasteners.com/socket-head-screws) |
| **DIN 916** | ISO 4029 | Hex Socket Set Screws (Cup) | 2 | [View Specs](https://shuangpengfasteners.com/socket-head-screws) |
| **DIN 6921** | ISO 4162 | Hex Flange Bolts | 3 | [View Specs](https://shuangpengfasteners.com/hex-flange-bolts) |
| **DIN 603** | ISO 8677 | Carriage Bolts (Square Neck) | 9 | [View Specs](https://shuangpengfasteners.com/carriage-bolts) |
| **DIN 186** | DIN 186 | T-Head Bolts with Square Neck | 2 | [View Specs](https://shuangpengfasteners.com/custom-fasteners) |
| **DIN 938** | DIN 938 | Double-End Studs (1d) | 3 | [View Specs](https://shuangpengfasteners.com/threaded-rods-studs) |
| **U-Bolt** | DIN 3570 | Metric U-Bolts | 3 | [View Specs](https://shuangpengfasteners.com/custom-fasteners) |
| **DIN 7504** | ISO 15480 | Self-Drilling Screws | 10 | [View Specs](https://shuangpengfasteners.com/self-drilling-screws) |
| **DIN 7981** | ISO 7049 | Pan Head Self-Tapping Screws | 2 | [View Specs](https://shuangpengfasteners.com/self-tapping-screws) |
| **DIN 7982** | ISO 7050 | Countersunk Self-Tapping Screws | 3 | [View Specs](https://shuangpengfasteners.com/self-tapping-screws) |
| **DIN 7985** | ISO 7045 | Pan Head Machine Screws | 3 | [View Specs](https://shuangpengfasteners.com/custom-fasteners) |
| **DIN 963** | ISO 2009 | Slotted Countersunk Screws | 2 | [View Specs](https://shuangpengfasteners.com/custom-fasteners) |
| **DIN 934** | ISO 4032 | Hex Nuts | 9 | [View Specs](https://shuangpengfasteners.com/hex-bolts) |
| **ISO 4032** | DIN 934* | Hex Nuts (Style 1) | 7 | [View Specs](https://shuangpengfasteners.com/hex-bolts) |
| **DIN 439** | ISO 4035 | Hex Thin Jam Nuts | 3 | [View Specs](https://shuangpengfasteners.com/hex-bolts) |
| **DIN 985** | ISO 10511 | Nylon Insert Lock Nuts | 4 | [View Specs](https://shuangpengfasteners.com/hex-bolts) |
| **DIN 125** | ISO 7089 | Flat Washers (Form A) | 3 | [View Specs](https://shuangpengfasteners.com/resources) |
| **ISO 7089** | DIN 125-A | Flat Washers (Normal Series) | 8 | [View Specs](https://shuangpengfasteners.com/resources) |
| **DIN 127** | DIN 127-B | Split Spring Lock Washers | 4 | [View Specs](https://shuangpengfasteners.com/resources) |

> Full 147-row machine-readable index: [`data/catalog.csv`](data/catalog.csv) & [`data/catalog.json`](data/catalog.json).

---

## Why Use This Library?

- **Lightweight Assembly-Ready B-Rep Solids**: Exported via FreeCAD / Open CASCADE STEP processor 7.8 (5–13 KB per file) with zero heavy helical mesh bloat, keeping large SolidWorks, Fusion 360, Inventor, Creo, NX, and Onshape assemblies fast.
- **Annotated Dimensional Previews**: Every single STEP file is paired with an English-annotated reference drawing in `renders/` showing nominal standard, diameter, and length callouts.
- **Engineering Scripts Included**: Zero-dependency Python CLI (`scripts/fastener_spec_weight.py`) for listing all 147 models and computing per-1,000-pcs weight & 25 kg export cartons, plus a parametric FreeCAD generator (`scripts/generate_fasteners_freecad.py`).
- **Permissive MIT License**: Free for commercial, OEM, and educational engineering projects.

---

## Quick Start with Included Python Tools

```bash
# List all 147 STEP models in data/catalog.csv
python scripts/fastener_spec_weight.py list

# Estimate weight & 25 kg export carton packing for 10,000 pcs DIN 933 M10x40
python scripts/fastener_spec_weight.py weight --standard DIN933 --size M10 --length 40 --qty 10000 --material carbon-steel
```

For interactive multi-line BOM weight & pallet calculations in the browser, use our free [Metric Fastener Weight & 25kg Export Carton Calculator](https://shuangpengfasteners.com/fastener-weight-calculator).

---

## About the Maintainer

Published by **[Wenzhou Shuangpeng Standard Parts Co., Ltd.](https://shuangpengfasteners.com/)** (established 2011 in Wenzhou, Zhejiang, China; ISO 9001:2015)—a direct manufacturer of DIN/ISO/ANSI carbon steel and alloy steel fasteners and [custom drawing-based fasteners](https://shuangpengfasteners.com/custom-fasteners) via multi-station cold heading, hot forging, and CNC turning (MOQ 1,000 pcs per size).

- **Website**: https://shuangpengfasteners.com/
- **DIN 933 vs ISO 4017 Guide**: https://shuangpengfasteners.com/din-933-vs-iso-4017
- **OEM / Technical Inquiries**: sales@shuangpengfasteners.com
