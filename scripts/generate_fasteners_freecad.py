#!/usr/bin/env python3
"""
Parametric Metric Fastener STEP AP214 Generator for FreeCAD
Generates clean, lightweight B-Rep STEP models for CAD assemblies (no heavy helical mesh bloat).

Usage inside FreeCAD Python console or headless FreeCADCmd:
    FreeCADCmd scripts/generate_fasteners_freecad.py --out ./exported_steps

Reference standards & OEM manufacturing:
    https://shuangpengfasteners.com/
    https://shuangpengfasteners.com/din-933-vs-iso-4017
"""

from __future__ import annotations

import math
import os
import sys

try:
    import FreeCAD  # type: ignore
    import Part     # type: ignore
except ImportError:
    print(
        "This parametric generator runs inside FreeCAD or FreeCADCmd.\n"
        "Example: FreeCADCmd scripts/generate_fasteners_freecad.py\n"
        "For standalone spec & weight lookup without FreeCAD, run:\n"
        "  python scripts/fastener_spec_weight.py list"
    )
    sys.exit(0)


def make_hex_prism(across_flats: float, height: float) -> "Part.Shape":
    """Build an extruded regular hexagon centered at the XY origin."""
    radius = across_flats / math.sqrt(3.0)
    pts = [
        FreeCAD.Vector(radius * math.cos(math.radians(60 * i)), radius * math.sin(math.radians(60 * i)), 0.0)
        for i in range(6)
    ]
    pts.append(pts[0])
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)
    return face.extrude(FreeCAD.Vector(0.0, 0.0, height))


def build_hex_bolt(diameter: float, length: float, across_flats: float, head_height: float) -> "Part.Shape":
    """Generate a lightweight DIN 933 / DIN 931 / ISO 4017 hex bolt solid."""
    head = make_hex_prism(across_flats, head_height)
    head.translate(FreeCAD.Vector(0.0, 0.0, 0.0))
    shank = Part.makeCylinder(diameter / 2.0, length, FreeCAD.Vector(0.0, 0.0, -length))
    return head.fuse(shank)


def build_socket_head_cap_screw(
    diameter: float,
    length: float,
    head_diameter: float,
    head_height: float,
    hex_socket: float,
) -> "Part.Shape":
    """Generate a DIN 912 / ISO 4762 socket head cap screw solid."""
    head = Part.makeCylinder(head_diameter / 2.0, head_height)
    socket_depth = head_height * 0.55
    socket = make_hex_prism(hex_socket, socket_depth + 0.5)
    socket.translate(FreeCAD.Vector(0.0, 0.0, head_height - socket_depth))
    head_with_socket = head.cut(socket)
    shank = Part.makeCylinder(diameter / 2.0, length, FreeCAD.Vector(0.0, 0.0, -length))
    return head_with_socket.fuse(shank)


def build_hex_nut(diameter: float, across_flats: float, height: float) -> "Part.Shape":
    """Generate a DIN 934 / ISO 4032 hex nut solid."""
    outer = make_hex_prism(across_flats, height)
    bore = Part.makeCylinder(diameter / 2.0, height + 1.0, FreeCAD.Vector(0.0, 0.0, -0.5))
    return outer.cut(bore)


def build_flat_washer(inner_dia: float, outer_dia: float, thickness: float) -> "Part.Shape":
    """Generate an ISO 7089 / DIN 125-A flat washer solid."""
    outer = Part.makeCylinder(outer_dia / 2.0, thickness)
    hole = Part.makeCylinder(inner_dia / 2.0, thickness + 1.0, FreeCAD.Vector(0.0, 0.0, -0.5))
    return outer.cut(hole)


DEFAULT_CATALOG = [
    ("DIN933_M8x30.step", lambda: build_hex_bolt(8.0, 30.0, 13.0, 5.3)),
    ("DIN933_M10x40.step", lambda: build_hex_bolt(10.0, 40.0, 17.0, 6.4)),
    ("DIN933_M10x50.step", lambda: build_hex_bolt(10.0, 50.0, 17.0, 6.4)),
    ("DIN933_M12x60.step", lambda: build_hex_bolt(12.0, 60.0, 19.0, 7.5)),
    ("DIN931_M16x60.step", lambda: build_hex_bolt(16.0, 60.0, 24.0, 10.0)),
    ("DIN912_M6x20.step", lambda: build_socket_head_cap_screw(6.0, 20.0, 10.0, 6.0, 5.0)),
    ("DIN912_M8x30.step", lambda: build_socket_head_cap_screw(8.0, 30.0, 13.0, 8.0, 6.0)),
    ("DIN912_M10x40.step", lambda: build_socket_head_cap_screw(10.0, 40.0, 16.0, 10.0, 8.0)),
    ("DIN934_M8_nut.step", lambda: build_hex_nut(8.0, 13.0, 6.5)),
    ("DIN934_M10_nut.step", lambda: build_hex_nut(10.0, 17.0, 8.0)),
    ("DIN934_M12_nut.step", lambda: build_hex_nut(12.0, 19.0, 10.0)),
    ("DIN934_M16_nut.step", lambda: build_hex_nut(16.0, 24.0, 13.0)),
    ("ISO4032_M10_nut.step", lambda: build_hex_nut(10.0, 16.0, 8.4)),
    ("ISO7089_M10_washer.step", lambda: build_flat_washer(10.5, 20.0, 2.0)),
]


def export_all(output_dir: str = "./exported_steps") -> None:
    os.makedirs(output_dir, exist_ok=True)
    for filename, builder in DEFAULT_CATALOG:
        shape = builder()
        out_path = os.path.join(output_dir, filename)
        shape.exportStep(out_path)
        print(f"Exported: {out_path}")


if __name__ == "__main__":
    out_dir = "./exported_steps"
    if "--out" in sys.argv:
        idx = sys.argv.index("--out")
        if idx + 1 < len(sys.argv):
            out_dir = sys.argv[idx + 1]
    export_all(out_dir)
