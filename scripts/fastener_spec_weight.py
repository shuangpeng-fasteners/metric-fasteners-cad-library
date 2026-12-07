#!/usr/bin/env python3
"""
Metric Fastener Catalog & Weight / Export Carton CLI Tool
Zero-dependency Python 3 utility for engineers and B2B fastener buyers.

Maintained by Wenzhou Shuangpeng Standard Parts Co., Ltd. (Shuangpeng Fasteners)
Online interactive calculator: https://shuangpengfasteners.com/fastener-weight-calculator
"""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

MATERIAL_DENSITY_FACTOR = {
    "carbon-steel": 1.000,   # 7.85 g/cm^3 baseline
    "ss304": 1.010,          # 7.93 g/cm^3
    "ss316": 1.017,          # 7.98 g/cm^3
    "brass": 1.083,          # 8.50 g/cm^3
}

# Nominal hex bolt / socket screw dimensions (mm): (pitch, across_flats_din, across_flats_iso, hex_head_k, shcs_head_dk, shcs_head_k)
METRIC_SPECS = {
    "M6":  (1.00, 10.0, 10.0, 4.0, 10.0, 6.0),
    "M8":  (1.25, 13.0, 13.0, 5.3, 13.0, 8.0),
    "M10": (1.50, 17.0, 16.0, 6.4, 16.0, 10.0),
    "M12": (1.75, 19.0, 18.0, 7.5, 18.0, 12.0),
    "M14": (2.00, 22.0, 21.0, 8.8, 21.0, 14.0),
    "M16": (2.00, 24.0, 24.0, 10.0, 24.0, 16.0),
    "M20": (2.50, 30.0, 30.0, 12.5, 30.0, 20.0),
    "M22": (2.50, 32.0, 34.0, 14.0, 33.0, 22.0),
    "M24": (3.00, 36.0, 36.0, 15.0, 36.0, 24.0),
}

BASE_STEEL_DENSITY_G_MM3 = 0.00785


def estimate_bolt_weight_g(
    standard: str,
    size: str,
    length_mm: float,
    material: str = "carbon-steel",
) -> float:
    """Estimate single fastener mass in grams based on nominal DIN/ISO geometry."""
    size_key = size.upper()
    if size_key not in METRIC_SPECS:
        raise ValueError(f"Unsupported size '{size}'. Supported: {', '.join(METRIC_SPECS)}")
    if material not in MATERIAL_DENSITY_FACTOR:
        raise ValueError(f"Unsupported material '{material}'. Supported: {', '.join(MATERIAL_DENSITY_FACTOR)}")
    if length_mm <= 0:
        raise ValueError("length_mm must be positive")

    d = float(size_key[1:])
    pitch, s_din, s_iso, k_hex, dk_shcs, k_shcs = METRIC_SPECS[size_key]
    std = standard.upper().replace(" ", "")

    # Effective pitch diameter approximation for threaded shank (~0.88x nominal area)
    d_eff = d - 0.6495 * pitch
    full_thread_shank_vol = math.pi * (d_eff / 2.0) ** 2 * length_mm

    if std in ("DIN933", "ISO4017"):
        s = s_din if std == "DIN933" else s_iso
        hex_area = (math.sqrt(3.0) / 2.0) * (s ** 2)
        head_vol = hex_area * k_hex * 0.96  # slight chamfer factor
        vol_mm3 = head_vol + full_thread_shank_vol
    elif std in ("DIN931", "ISO4014"):
        s = s_din if std == "DIN931" else s_iso
        hex_area = (math.sqrt(3.0) / 2.0) * (s ** 2)
        head_vol = hex_area * k_hex * 0.96
        thread_len = min(length_mm, 2 * d + (6 if length_mm <= 125 else 12))
        unthreaded_len = max(0.0, length_mm - thread_len)
        shank_vol = (
            math.pi * (d / 2.0) ** 2 * unthreaded_len
            + math.pi * (d_eff / 2.0) ** 2 * thread_len
        )
        vol_mm3 = head_vol + shank_vol
    elif std in ("DIN912", "ISO4762"):
        # Cylindrical head minus approximate internal hex socket volume
        head_vol = math.pi * (dk_shcs / 2.0) ** 2 * k_shcs * 0.84
        vol_mm3 = head_vol + full_thread_shank_vol
    else:
        raise ValueError("Supported standards for CLI estimate: DIN933, ISO4017, DIN931, ISO4014, DIN912, ISO4762")

    density = BASE_STEEL_DENSITY_G_MM3 * MATERIAL_DENSITY_FACTOR[material]
    return round(vol_mm3 * density, 2)


def packing_plan(unit_weight_g: float, qty_pcs: int, carton_max_kg: float = 25.0) -> dict:
    """Compute per-1,000-pcs weight, total net weight, and export carton count."""
    if qty_pcs <= 0:
        raise ValueError("qty_pcs must be positive")
    if carton_max_kg <= 0:
        raise ValueError("carton_max_kg must be positive")

    kg_per_1000 = round(unit_weight_g, 2)
    net_weight_kg = round((unit_weight_g * qty_pcs) / 1000.0, 2)
    pcs_per_carton = max(1, int((carton_max_kg * 1000.0) // unit_weight_g))
    cartons = math.ceil(qty_pcs / pcs_per_carton)
    gross_weight_kg = round(net_weight_kg + cartons * 0.6, 2)  # ~0.6 kg corrugated export carton tare

    return {
        "unit_weight_g": unit_weight_g,
        "kg_per_1000": kg_per_1000,
        "qty_pcs": qty_pcs,
        "net_weight_kg": net_weight_kg,
        "carton_max_kg": carton_max_kg,
        "pcs_per_carton": pcs_per_carton,
        "cartons": cartons,
        "estimated_gross_kg": gross_weight_kg,
    }


def cmd_list() -> None:
    catalog_path = Path(__file__).resolve().parent.parent / "data" / "catalog.csv"
    with catalog_path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    print(f"{'Part ID':<16} {'Standard':<11} {'Size':<6} {'Len':<5} {'Wrench':<8} {'Wt(g)':<7} {'STEP Path'}")
    print("-" * 104)
    for r in rows:
        print(
            f"{r['part_id']:<16} {r['standard']:<11} {r['thread_size']:<6} "
            f"{(r['length_mm'] or '-'):<5} {r['wrench_or_drive_mm']:<8} "
            f"{r['approx_weight_g_carbon_steel']:<7} {r['step_file_path']}"
        )
    print(f"\nTotal STEP models: {len(rows)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Metric Fastener STEP Catalog & 25kg Export Packing CLI (Shuangpeng Fasteners)"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="List all 17 metric STEP models in data/catalog.csv")

    est = sub.add_parser("weight", help="Estimate fastener weight and 25kg export carton packing")
    est.add_argument("--standard", default="DIN933", help="DIN933, ISO4017, DIN931, ISO4014, DIN912, ISO4762")
    est.add_argument("--size", required=True, help="Nominal thread size, e.g. M8, M10, M12, M16")
    est.add_argument("--length", type=float, required=True, help="Nominal length in mm, e.g. 40")
    est.add_argument("--qty", type=int, default=1000, help="Order quantity in pieces (default: 1000)")
    est.add_argument(
        "--material",
        default="carbon-steel",
        choices=list(MATERIAL_DENSITY_FACTOR.keys()),
        help="Fastener material (default: carbon-steel)",
    )
    est.add_argument("--carton-kg", type=float, default=25.0, help="Max net weight per export carton in kg")

    args = parser.parse_args()
    if args.command == "list":
        cmd_list()
    elif args.command == "weight":
        unit_g = estimate_bolt_weight_g(args.standard, args.size, args.length, args.material)
        plan = packing_plan(unit_g, args.qty, args.carton_kg)
        print(f"Specification      : {args.standard.upper()} {args.size.upper()}x{int(args.length) if args.length.is_integer() else args.length} ({args.material})")
        print(f"Unit Weight        : {plan['unit_weight_g']} g/pc ({plan['kg_per_1000']} kg / 1,000 pcs)")
        print(f"Order Quantity     : {plan['qty_pcs']:,} pcs")
        print(f"Total Net Weight   : {plan['net_weight_kg']} kg")
        print(f"Max Pcs / Carton   : {plan['pcs_per_carton']:,} pcs (<= {plan['carton_max_kg']} kg/carton)")
        print(f"Export Cartons     : {plan['cartons']} cartons (Est. Gross Weight: {plan['estimated_gross_kg']} kg)")
        print("Interactive Web UI : https://shuangpengfasteners.com/fastener-weight-calculator")


if __name__ == "__main__":
    main()
