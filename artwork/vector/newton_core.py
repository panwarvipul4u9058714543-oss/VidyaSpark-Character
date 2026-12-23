#!/usr/bin/env python3
"""
Shared core primitives, coordinate transforms, authoritative #1 Original palette,
Vector IR (including Pivot Nodes, Solos, ClippingShapes, DrawRules), and Baroque wig helpers
for the VidyaSpark 2.5D Sir Isaac Newton Rive character.
"""

from __future__ import annotations
import math
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union

# ---------------------------------------------------------------------------
# Coordinate Transform (#1 Original 700x1000 -> Rive 1000x1000 Artboard)
# ---------------------------------------------------------------------------
SCALE = 0.82
OFF_X = 215.0
OFF_Y = 115.0

def tp(rx: float, ry: float) -> Tuple[float, float]:
    """Convert #1 Original (700x1000) reference coords to Rive 1000x1000 artboard coords."""
    return (OFF_X + SCALE * rx, OFF_Y + SCALE * ry)

def ts(v: float) -> float:
    """Scale a scalar distance/stroke width from reference space to artboard space."""
    return v * SCALE

# ---------------------------------------------------------------------------
# Authoritative #1 Original Color Palette (Sampled Hex — Locked)
# ---------------------------------------------------------------------------
PAL = {
    "ink":          "#110801",
    # Skin
    "skin_hi":      "#FFD4B2",
    "skin_light":   "#FCC396",
    "skin_base":    "#F9B785",
    "skin_mid":     "#EAA56E",
    "skin_deep":    "#D08C59",
    "skin_crease":  "#BC7845",
    "eyelid":       "#F7BA8D",
    "eyelid_sh":    "#E39F70",
    # Nose & Mouth (incl. viseme interior palette from character_specification.md)
    "nose_spec":    "#FFD4CF",
    "nose_hi":      "#F9ACA4",
    "nose_light":   "#F48E82",
    "nose_base":    "#F07F71",
    "nose_sh":      "#CD5D50",
    "lip_hi":       "#F7ABA2",
    "lip_base":     "#E77D72",
    "lip_sh":       "#C45B51",
    "mouth_cavity": "#3B0B10",
    "tongue_base":  "#F78A84",
    "tongue_hi":    "#FFAFA9",
    "teeth":        "#FFFFFF",
    "teeth_sh":     "#E5E0E2",
    # Eyes & Brows
    "mauve_hi":     "#9F90A6",
    "mauve_base":   "#8C7D92",
    "mauve_sh":     "#74667B",
    "sclera":       "#FFFFFF",
    "sclera_sh":    "#E6E8EF",
    "pupil":        "#060606",
    "brow_hi":      "#544145",
    "brow":         "#3B2D30",
    # Powdered Wig (Cool Silver-Taupe — locked to #1 Original!)
    "wig_hi":       "#EBE3E0",
    "wig_light":    "#DDD2CE",
    "wig_base":     "#D3C4BE",
    "wig_mid":      "#B5A59E",
    "wig_core":     "#96847C",
    "wig_deep":     "#7D6C64",
    # Coat & Breeches (Rich Crimson)
    "coat_hi":      "#CA2216",
    "coat_base":    "#AB1308",
    "coat_sh":      "#881109",
    "coat_deep":    "#660A04",
    # Gold Buttons & FX
    "gold_hi":      "#FFE382",
    "gold_base":    "#F1AE38",
    "gold_sh":      "#C97D0C",
    "fx_glow":      "#FFF3B0",
    "fx_spark":     "#FFD046",
    # Cravat, Cuffs, Stockings
    "white_hi":     "#FFFFFF",
    "white_base":   "#F8EFF0",
    "white_sh":     "#DAC6C8",
    "white_deep":   "#C0ACAE",
    # Shoes
    "shoe_hi":      "#754D22",
    "shoe_base":    "#4D300F",
    "shoe_deep":    "#341E08",
    "sole_base":    "#8A634E",
    "sole_sh":      "#654534",
    # Apple (Crisp Granny Smith Lime)
    "apple_spec":   "#FEFCD8",
    "apple_hi":     "#D6F588",
    "apple_base":   "#ADD750",
    "apple_sh":     "#89B232",
    "apple_deep":   "#6B8F20",
    "bite_base":    "#FBFBDD",
    "bite_sh":      "#E5E0B5",
    "stem_hi":      "#715630",
    "stem_base":    "#43321A",
    # Ground Shadow
    "shadow":       "#C1B8B9",
}

# ---------------------------------------------------------------------------
# Vector IR (Supports Nested World-Pivot Nodes, Solos, ClippingShapes, Feathers)
# ---------------------------------------------------------------------------
@dataclass
class Stop:
    pos: float
    color: str
    opacity: float = 1.0

@dataclass
class LinearGrad:
    x1: float; y1: float; x2: float; y2: float
    stops: List[Stop]

@dataclass
class RadialGrad:
    cx: float; cy: float; r: float
    stops: List[Stop]

FillPaint = Union[str, LinearGrad, RadialGrad, None]

@dataclass
class FeatherSpec:
    strength: float
    offset_x: float = 0.0
    offset_y: float = 0.0
    inner: bool = False

@dataclass
class ExtraFill:
    paint: FillPaint
    opacity: float = 1.0
    feather: Optional[FeatherSpec] = None

@dataclass
class PathItem:
    name: str
    start: Tuple[float, float]
    curves: List[Tuple[float, float, float, float, float, float]]
    closed: bool = True
    fill: FillPaint = None
    fill_opacity: float = 1.0
    feather: Optional[FeatherSpec] = None
    extra_fills: List[ExtraFill] = field(default_factory=list)
    stroke: Optional[str] = None
    stroke_width: float = 2.4
    stroke_opacity: float = 1.0
    cap: str = "round"
    join: str = "round"
    is_clipper: bool = False

@dataclass
class GroupNode:
    name: str
    children: List[Union["GroupNode", PathItem]] = field(default_factory=list)
    clip_shape: Optional[PathItem] = None
    # Optional world pivot in #1 Original (700x1000) reference coords!
    # When set, the emitted Rive <Node> is positioned at that pivot relative to its parent,
    # and all descendant geometry is automatically expressed in local coordinates so neutral
    # rendering is bit-for-bit identical while rotation/scale pivot cleanly around this point!
    pivot_ref: Optional[Tuple[float, float]] = None
    opacity: float = 1.0
    is_solo: bool = False
    active_child: Optional[str] = None  # Name of default active child when is_solo=True

# ---------------------------------------------------------------------------
# Geometry Helpers (in #1 Original 700x1000 space)
# ---------------------------------------------------------------------------
def smooth_closed(pts: List[Tuple[float, float]], tension: float = 0.36):
    n = len(pts)
    curves = []
    for i in range(n):
        p0 = pts[(i - 1) % n]; p1 = pts[i]; p2 = pts[(i + 1) % n]; p3 = pts[(i + 2) % n]
        c1x = p1[0] + (p2[0] - p0[0]) * tension / 2.0
        c1y = p1[1] + (p2[1] - p0[1]) * tension / 2.0
        c2x = p2[0] - (p3[0] - p1[0]) * tension / 2.0
        c2y = p2[1] - (p3[1] - p1[1]) * tension / 2.0
        curves.append((c1x, c1y, c2x, c2y, p2[0], p2[1]))
    return pts[0], curves

def smooth_open(pts: List[Tuple[float, float]], tension: float = 0.36):
    n = len(pts)
    curves = []
    for i in range(n - 1):
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(n - 1, i + 2)]
        c1x = p1[0] + (p2[0] - p0[0]) * tension / 2.0
        c1y = p1[1] + (p2[1] - p0[1]) * tension / 2.0
        c2x = p2[0] - (p3[0] - p1[0]) * tension / 2.0
        c2y = p2[1] - (p3[1] - p1[1]) * tension / 2.0
        curves.append((c1x, c1y, c2x, c2y, p2[0], p2[1]))
    return pts[0], curves

def ellipse_curves(cx: float, cy: float, rx: float, ry: float, angle_deg: float = 0.0):
    k = 0.5522847498
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    def rot(dx: float, dy: float) -> Tuple[float, float]:
        return (cx + dx * ca - dy * sa, cy + dx * sa + dy * ca)
    p0 = rot(0, -ry); p1 = rot(rx, 0); p2 = rot(0, ry); p3 = rot(-rx, 0)
    return p0, [
        (*rot(rx * k, -ry), *rot(rx, -ry * k), *p1),
        (*rot(rx, ry * k), *rot(rx * k, ry), *p2),
        (*rot(-rx * k, ry), *rot(-rx, ry * k), *p3),
        (*rot(-rx, -ry * k), *rot(-rx * k, -ry), *p0),
    ]

def make_spiral(cx: float, cy: float, r_start: float, r_end: float,
                turns: float = 1.9, angle0_deg: float = 0.0,
                clockwise: bool = True, aspect_y: float = 1.0,
                tilt_deg: float = 0.0, steps: int = 24):
    pts = []
    tilt = math.radians(tilt_deg)
    ct, st = math.cos(tilt), math.sin(tilt)
    direction = 1.0 if clockwise else -1.0
    a0 = math.radians(angle0_deg)
    for i in range(steps + 1):
        t = i / steps
        ang = a0 + direction * turns * 2.0 * math.pi * t
        r = r_start + (r_end - r_start) * t
        lx = r * math.cos(ang)
        ly = r * math.sin(ang) * aspect_y
        pts.append((cx + lx * ct - ly * st, cy + lx * st + ly * ct))
    return smooth_open(pts, tension=0.35)

# ---------------------------------------------------------------------------
# Baroque Powdered-Wig Sculptural Builders
# ---------------------------------------------------------------------------
def make_baroque_roll(
    name: str,
    spine: List[Tuple[float, float]],
    radii: List[float],
    cap_rx: float, cap_ry: float, cap_tilt: float,
    spiral_turns: float = 2.1, spiral_cw: bool = True, spiral_start_deg: float = -35.0,
    strand_specs: Optional[List[Tuple[float, float, float, float]]] = None,
    scallop_amp: float = 0.095,
    scallop_freq: float = 2.6,
    scallop_phase: float = 0.0,
    body_stroke: float = 2.15,
    end_scallop_lobe: bool = True,
) -> List[PathItem]:
    items: List[PathItem] = []

    def eval_polyline(pts, t):
        seg_f = t * (len(pts) - 1)
        i = min(len(pts) - 2, int(seg_f))
        lt = seg_f - i
        p0 = pts[max(0, i - 1)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(len(pts) - 1, i + 2)]
        t2, t3 = lt * lt, lt * lt * lt
        x = 0.5 * ((2*p1[0]) + (-p0[0]+p2[0])*lt + (2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2 + (-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3)
        y = 0.5 * ((2*p1[1]) + (-p0[1]+p2[1])*lt + (2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2 + (-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3)
        return (x, y)

    def eval_r(rs, t):
        seg_f = t * (len(rs) - 1)
        i = min(len(rs) - 2, int(seg_f))
        lt = seg_f - i
        return rs[i] * (1 - lt) + rs[i + 1] * lt

    N = 10
    centers = [eval_polyline(spine, k / N) for k in range(N + 1)]
    r_vals = [eval_r(radii, k / N) for k in range(N + 1)]

    normals = []
    tangents = []
    for k in range(N + 1):
        p_prev = centers[max(0, k - 1)]
        p_next = centers[min(N, k + 1)]
        tx_v, ty_v = p_next[0] - p_prev[0], p_next[1] - p_prev[1]
        L = max(1e-4, math.hypot(tx_v, ty_v))
        ux, uy = tx_v / L, ty_v / L
        tangents.append((ux, uy))
        nx, ny = -uy, ux
        if k == 0:
            if abs(uy) < 0.72:
                if ny > 0: nx, ny = -nx, -ny
            else:
                if nx < 0: nx, ny = -nx, -ny
        else:
            if nx * normals[-1][0] + ny * normals[-1][1] < 0:
                nx, ny = -nx, -ny
        normals.append((nx, ny))

    c0, u0, n0, r0 = centers[0], tangents[0], normals[0], r_vals[0]
    cN, uN, nN, rN = centers[-1], tangents[-1], normals[-1], r_vals[-1]

    start_arc = []
    for deg in (-90, -45, 0, 45, 90):
        a = math.radians(deg)
        px = c0[0] - u0[0] * r0 * 0.94 * math.cos(a) + n0[0] * r0 * 1.02 * math.sin(a)
        py = c0[1] - u0[1] * r0 * 0.94 * math.cos(a) + n0[1] * r0 * 1.02 * math.sin(a)
        start_arc.append((px, py))

    end_arc = []
    if end_scallop_lobe:
        for deg, mult in [(90, 1.02), (55, 1.12), (20, 0.96), (-15, 1.08), (-55, 1.00), (-90, 0.95)]:
            a = math.radians(deg)
            px = cN[0] + uN[0] * rN * 0.95 * mult * math.cos(a) + nN[0] * rN * mult * math.sin(a)
            py = cN[1] + uN[1] * rN * 0.95 * mult * math.cos(a) + nN[1] * rN * mult * math.sin(a)
            end_arc.append((px, py))
    else:
        for deg in (90, 45, 0, -45, -90):
            a = math.radians(deg)
            px = cN[0] + uN[0] * rN * 0.88 * math.cos(a) + nN[0] * rN * math.sin(a)
            py = cN[1] + uN[1] * rN * 0.88 * math.cos(a) + nN[1] * rN * math.sin(a)
            end_arc.append((px, py))

    top_mid, bot_mid = [], []
    for k in range(1, N):
        cx, cy = centers[k]; nx, ny = normals[k]; rr = r_vals[k]
        w_top = 1.0 + scallop_amp * math.sin(k * scallop_freq + scallop_phase)
        w_bot = 1.0 + (scallop_amp * 0.78) * math.cos(k * scallop_freq * 0.85 + scallop_phase)
        top_mid.append((cx + nx * rr * w_top, cy + ny * rr * w_top))
        bot_mid.append((cx - nx * rr * w_bot, cy - ny * rr * w_bot))

    body_pts = start_arc + top_mid + end_arc + list(reversed(bot_mid))
    bst, bcrv = smooth_closed(body_pts, tension=0.35)

    mid_c = centers[N // 2]; mid_n = normals[N // 2]; mid_r = r_vals[N // 2]
    grad = LinearGrad(
        mid_c[0] + mid_n[0] * mid_r * 1.08, mid_c[1] + mid_n[1] * mid_r * 1.08,
        mid_c[0] - mid_n[0] * mid_r * 1.08, mid_c[1] - mid_n[1] * mid_r * 1.08,
        [Stop(0.0, PAL["wig_hi"]), Stop(0.32, PAL["wig_light"]), Stop(0.66, PAL["wig_base"]), Stop(1.0, PAL["wig_mid"])]
    )
    items.append(PathItem(
        name=f"{name}_Body", start=bst, curves=bcrv, closed=True, fill=grad,
        extra_fills=[ExtraFill(PAL["wig_deep"], 0.22, FeatherSpec(6.5, mid_n[0]*3.0, mid_n[1]*3.5, inner=True))],
        stroke=PAL["ink"], stroke_width=body_stroke
    ))

    sh_pts = []
    for k in range(1, N):
        cx, cy = centers[k]; nx, ny = normals[k]; rr = r_vals[k]
        sh_pts.append((cx - nx * rr * 0.42, cy - ny * rr * 0.42))
    for k in range(N - 1, 0, -1):
        cx, cy = centers[k]; nx, ny = normals[k]; rr = r_vals[k]
        sh_pts.append((cx - nx * rr * 0.90, cy - ny * rr * 0.90))
    sh_st, sh_crv = smooth_closed(sh_pts, tension=0.35)
    items.append(PathItem(name=f"{name}_UnderShadow", start=sh_st, curves=sh_crv, closed=True, fill=PAL["wig_mid"], fill_opacity=0.58))

    hi_top, hi_bot = [], []
    for k in range(1, N):
        cx, cy = centers[k]; nx, ny = normals[k]; rr = r_vals[k]
        w = 1.0 + scallop_amp * 0.6 * math.sin(k * scallop_freq + scallop_phase)
        hi_top.append((cx + nx * rr * 0.80 * w, cy + ny * rr * 0.80 * w))
        hi_bot.append((cx + nx * rr * 0.24 * w, cy + ny * rr * 0.24 * w))
    hi_st, hi_crv = smooth_closed(hi_top + list(reversed(hi_bot)), tension=0.35)
    items.append(PathItem(name=f"{name}_Highlight", start=hi_st, curves=hi_crv, closed=True, fill=PAL["wig_hi"], fill_opacity=0.72))

    if strand_specs is None:
        strand_specs = [
            (0.20, 0.86, -0.52, 0.34), (0.29, 0.78, -0.18, 0.30), (0.40, 0.84, -0.68, 0.38),
            (0.51, 0.76, -0.25, 0.32), (0.63, 0.86, -0.64, 0.38), (0.75, 0.80, -0.34, 0.36),
            (0.86, 0.78, -0.56, 0.34),
        ]
    for idx, (f, top_h, bot_h, bow_m) in enumerate(strand_specs):
        cc = eval_polyline(spine, f); rr = eval_r(radii, f)
        k_near = min(N, max(0, int(round(f * N))))
        ux, uy = tangents[k_near]; nx, ny = normals[k_near]
        bow = bow_m * rr
        arc_pts = []
        for s_i in range(6):
            st_t = s_i / 5.0
            h_v = top_h + (bot_h - top_h) * st_t
            arch = math.sin(st_t * math.pi)
            arc_pts.append((cc[0] + nx * rr * h_v + ux * (bow * arch - rr * 0.14),
                            cc[1] + ny * rr * h_v + uy * (bow * arch - rr * 0.14)))
        hst, hcrv = smooth_open(arc_pts, tension=0.36)
        items.append(PathItem(name=f"{name}_Strand{idx+1}", start=hst, curves=hcrv, closed=False, stroke=PAL["ink"], stroke_width=1.42))

    cap_cx, cap_cy = centers[0]
    o_st, o_crv = ellipse_curves(cap_cx, cap_cy, cap_rx * 0.90, cap_ry * 0.90, cap_tilt)
    items.append(PathItem(
        name=f"{name}_CapCore", start=o_st, curves=o_crv, closed=True,
        fill=RadialGrad(cap_cx - cap_rx*0.06, cap_cy - cap_ry*0.08, max(cap_rx, cap_ry) * 0.98, [
            Stop(0.0, PAL["wig_deep"]), Stop(0.52, PAL["wig_core"]), Stop(0.82, PAL["wig_mid"], 0.85), Stop(1.0, PAL["wig_base"], 0.10),
        ])
    ))
    sp_st, sp_crv = make_spiral(
        cap_cx, cap_cy, r_start=min(cap_rx, cap_ry) * 0.95, r_end=min(cap_rx, cap_ry) * 0.10,
        turns=spiral_turns, angle0_deg=spiral_start_deg, clockwise=spiral_cw,
        aspect_y=(cap_ry / max(1.0, cap_rx)), tilt_deg=cap_tilt, steps=26
    )
    items.append(PathItem(name=f"{name}_Spiral", start=sp_st, curves=sp_crv, closed=False, stroke=PAL["ink"], stroke_width=1.95))
    return items

def make_organic_curl_lobe(
    name: str,
    outline_pts: List[Tuple[float, float]],
    hi_pts: Optional[List[Tuple[float, float]]],
    spiral_cfg: Optional[Tuple[float, float, float, float, float, bool, float]] = None,
    core_cfg: Optional[Tuple[float, float, float, float]] = None,
    accent_arcs: Optional[List[List[Tuple[float, float]]]] = None,
    grad_dir: Optional[Tuple[float, float, float, float]] = None,
    stroke_w: float = 2.1,
    has_stroke: bool = True,
) -> List[PathItem]:
    items: List[PathItem] = []
    st, crv = smooth_closed(outline_pts, tension=0.35)
    xs = [p[0] for p in outline_pts]; ys = [p[1] for p in outline_pts]
    cx = 0.5 * (min(xs) + max(xs))
    gx1, gy1, gx2, gy2 = grad_dir if grad_dir else (cx - 18, min(ys), cx + 18, max(ys))
    grad = LinearGrad(gx1, gy1, gx2, gy2, [
        Stop(0.0, PAL["wig_hi"]), Stop(0.34, PAL["wig_light"]), Stop(0.72, PAL["wig_base"]), Stop(1.0, PAL["wig_mid"]),
    ])
    items.append(PathItem(
        name=f"{name}_Mass", start=st, curves=crv, closed=True, fill=grad,
        extra_fills=[ExtraFill(PAL["wig_deep"], 0.18, FeatherSpec(6.5, -2.5, -3.5, inner=True))],
        stroke=PAL["ink"] if has_stroke else None, stroke_width=stroke_w
    ))
    if hi_pts:
        hst, hcrv = smooth_closed(hi_pts, tension=0.36)
        items.append(PathItem(name=f"{name}_Hi", start=hst, curves=hcrv, closed=True, fill=PAL["wig_hi"], fill_opacity=0.68))
    if core_cfg:
        ccx, ccy, crx, cry = core_cfg
        cst, ccrv = ellipse_curves(ccx, ccy, crx, cry, 0)
        items.append(PathItem(
            name=f"{name}_Core", start=cst, curves=ccrv, closed=True,
            fill=RadialGrad(ccx, ccy, max(crx, cry), [
                Stop(0.0, PAL["wig_deep"]), Stop(0.62, PAL["wig_core"]), Stop(1.0, PAL["wig_mid"], 0.15),
            ])
        ))
    if spiral_cfg:
        scx, scy, rs, re, turns, cw, deg = spiral_cfg
        sp_st, sp_crv = make_spiral(scx, scy, rs, re, turns, deg, cw, 0.94, 0, 22)
        items.append(PathItem(name=f"{name}_Spiral", start=sp_st, curves=sp_crv, closed=False, stroke=PAL["ink"], stroke_width=1.80))
    if accent_arcs:
        for k, arc in enumerate(accent_arcs):
            ast, acrv = smooth_open(arc, tension=0.38)
            items.append(PathItem(name=f"{name}_Arc{k+1}", start=ast, curves=acrv, closed=False, stroke=PAL["ink"], stroke_width=1.42))
    return items

def make_button(name: str, cx: float, cy: float, rx: float, ry: float, tilt: float = 0.0) -> List[PathItem]:
    st, crv = ellipse_curves(cx, cy, rx, ry, tilt)
    grad = RadialGrad(cx - rx * 0.3, cy - ry * 0.3, max(rx, ry) * 1.25, [
        Stop(0.0, PAL["gold_hi"]), Stop(0.52, PAL["gold_base"]), Stop(1.0, PAL["gold_sh"]),
    ])
    hst, hcrv = ellipse_curves(cx - rx * 0.24, cy - ry * 0.26, rx * 0.32, ry * 0.26, tilt - 15)
    return [
        PathItem(name=name, start=st, curves=crv, closed=True, fill=grad, stroke=PAL["ink"], stroke_width=2.0),
        PathItem(name=f"{name}_Spec", start=hst, curves=hcrv, closed=True, fill="#FFF6C8", fill_opacity=0.88),
    ]
