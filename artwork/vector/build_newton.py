#!/usr/bin/env python3
"""
VidyaSpark 2.5D Interactive Character — Sir Isaac Newton (Full Production Rig, Phases 5–11)
Modular orchestrator combining:
  - artwork/vector/newton_core.py      (coordinate transform, palette, IR, Baroque wig builders)
  - artwork/vector/newton_visemes.py   (12 lip-sync viseme shapes in MouthVisemeSolo)
  - artwork/vector/newton_hands.py     (LeftHandSolo, RightHandSolo, OptionalEffects)
  - artwork/vector/newton_geometry.py  (Approved Round 3 locked geometry + non-colliding pivots)
  - artwork/vector/newton_rig_anim.py  (19-prop CharacterViewModel, 2 Joysticks, 12-layer StateMachine)

Outputs:
  1. artwork/vector/newton_neutral.svg — Clean editable neutral SVG (1000x1000)
  2. rive-project/scene.rml            — Complete verified Rive 1.16.0 interactive 2.5D rig
"""

from __future__ import annotations
import math
import os
import sys
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from newton_core import (
    GroupNode, PathItem, FillPaint, LinearGrad, RadialGrad, tp, ts
)
from newton_geometry import build_character
from newton_rig_anim import RigBuilder

# ---------------------------------------------------------------------------
# SVG Emitter (Neutral Reference Export)
# ---------------------------------------------------------------------------
def path_to_svg_d(item: PathItem) -> str:
    x0, y0 = tp(*item.start)
    parts = [f"M {x0:.2f} {y0:.2f}"]
    for c1x, c1y, c2x, c2y, x, y in item.curves:
        a1x, a1y = tp(c1x, c1y); a2x, a2y = tp(c2x, c2y); ax, ay = tp(x, y)
        parts.append(f"C {a1x:.2f} {a1y:.2f} {a2x:.2f} {a2y:.2f} {ax:.2f} {ay:.2f}")
    if item.closed:
        parts.append("Z")
    return " ".join(parts)

def emit_svg(root: GroupNode, out_path: str) -> None:
    defs: List[str] = []
    grad_idx = 0
    clip_idx = 0

    def reg_paint(p: FillPaint) -> str:
        nonlocal grad_idx
        if p is None: return "none"
        if isinstance(p, str): return p
        grad_idx += 1
        gid = f"grad_{grad_idx}"
        if isinstance(p, LinearGrad):
            x1, y1 = tp(p.x1, p.y1); x2, y2 = tp(p.x2, p.y2)
            stops_xml = "".join(f'<stop offset="{s.pos:.3f}" stop-color="{s.color}" stop-opacity="{s.opacity:.3f}"/>' for s in p.stops)
            defs.append(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}">{stops_xml}</linearGradient>')
        elif isinstance(p, RadialGrad):
            cx, cy = tp(p.cx, p.cy); r = ts(p.r)
            stops_xml = "".join(f'<stop offset="{s.pos:.3f}" stop-color="{s.color}" stop-opacity="{s.opacity:.3f}"/>' for s in p.stops)
            defs.append(f'<radialGradient id="{gid}" gradientUnits="userSpaceOnUse" cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}">{stops_xml}</radialGradient>')
        return f"url(#{gid})"

    def render_path(item: PathItem, indent: str) -> str:
        d = path_to_svg_d(item)
        fill = reg_paint(item.fill)
        attrs = [f'id="{item.name}"', f'd="{d}"', f'fill="{fill}"']
        if item.fill is not None and item.fill_opacity < 0.999:
            attrs.append(f'fill-opacity="{item.fill_opacity:.3f}"')
        if item.stroke is not None:
            attrs.extend([f'stroke="{item.stroke}"', f'stroke-width="{ts(item.stroke_width):.2f}"',
                          f'stroke-linecap="{item.cap}"', f'stroke-linejoin="{item.join}"'])
            if item.stroke_opacity < 0.999:
                attrs.append(f'stroke-opacity="{item.stroke_opacity:.3f}"')
        else:
            attrs.append('stroke="none"')
        return f'{indent}<path {" ".join(attrs)}/>'

    def render_node(node: GroupNode, indent: str = "  ") -> List[str]:
        nonlocal clip_idx
        if node.opacity <= 0.001:
            return []
        lines: List[str] = []
        clip_attr = ""
        if node.clip_shape is not None:
            clip_idx += 1
            cid = f"clip_{clip_idx}"
            defs.append(f'<clipPath id="{cid}"><path d="{path_to_svg_d(node.clip_shape)}"/></clipPath>')
            clip_attr = f' clip-path="url(#{cid})"'
        lines.append(f'{indent}<g id="{node.name}"{clip_attr}>')
        children = node.children
        if node.is_solo and node.active_child:
            children = [c for c in node.children if c.name == node.active_child]
        for ch in children:
            lines.extend(render_node(ch, indent + "  ")) if isinstance(ch, GroupNode) else lines.append(render_path(ch, indent + "  "))
        lines.append(f'{indent}</g>')
        return lines

    def find_group(node: GroupNode, target: str) -> Optional[GroupNode]:
        if node.name == target: return node
        for c in node.children:
            if isinstance(c, GroupNode):
                res = find_group(c, target)
                if res is not None: return res
        return None

    body_lines: List[str] = []
    for grp in [
        "GroundShadow", "BackWigMass", "LeftLowerRinglets", "LegsAndShoes", "TorsoCoat",
        "NeckAndCravat", "WigInnerShadow", "FaceBase", "LeftEye", "RightEye",
        "ForeheadWrinkle", "LeftEyebrow", "RightEyebrow", "Mouth", "Nose",
        "CrownCurls", "LeftUpperRolls", "RightUpperRolls", "RightLowerRinglets",
        "LeftUpperArm", "LeftForearm", "LeftCuff", "RightUpperArm", "RightForearm", "RightCuff",
        "AppleProp", "LeftHand", "RightHand"
    ]:
        found = find_group(root, grp)
        if found is None:
            raise KeyError(f"Group {grp} not found")
        body_lines.extend(render_node(found, "  "))

    svg = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000">',
        '  <defs>', *[f'    {d}' for d in defs], '  </defs>',
        '  <rect id="Background" x="0" y="0" width="1000" height="1000" fill="#FFFFFF"/>',
        *body_lines,
        '</svg>',
    ]
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg) + "\n")

# ---------------------------------------------------------------------------
# Rive 1.16.0 Full Production Rig RML Emitter
# ---------------------------------------------------------------------------
def hex_to_argb(hex_color: str, opacity: float = 1.0) -> str:
    h = hex_color.lstrip("#").upper()
    a = max(0, min(255, int(round(opacity * 255))))
    return f"{a:02X}{h}"

def cubic_signed_area(start: Tuple[float, float], curves: List[Tuple[float, float, float, float, float, float]]) -> float:
    pts: List[Tuple[float, float]] = [start]
    x0, y0 = start
    for c1x, c1y, c2x, c2y, x3, y3 in curves:
        for t in (0.25, 0.5, 0.75, 1.0):
            mt = 1.0 - t
            px = mt**3 * x0 + 3*mt**2*t * c1x + 3*mt*t**2 * c2x + t**3 * x3
            py = mt**3 * y0 + 3*mt**2*t * c1y + 3*mt*t**2 * c2y + t**3 * y3
            pts.append((px, py))
        x0, y0 = x3, y3
    area = 0.0
    n = len(pts)
    for i in range(n):
        ax, ay = pts[i]; bx, by = pts[(i + 1) % n]
        area += (ax * by - bx * ay)
    return 0.5 * area

def reverse_cubic(start: Tuple[float, float], curves: List[Tuple[float, float, float, float, float, float]]):
    segs = []
    cur = start
    for c1x, c1y, c2x, c2y, x, y in curves:
        segs.append((cur, (c1x, c1y), (c2x, c2y), (x, y)))
        cur = (x, y)
    new_start = segs[-1][3]
    new_curves = [(c2[0], c2[1], c1[0], c1[1], p0[0], p0[1]) for p0, c1, c2, p1 in reversed(segs)]
    return new_start, new_curves

def emit_rml(root: GroupNode, out_path: str) -> dict:
    next_id = 20
    def alloc_id() -> str:
        nonlocal next_id
        next_id += 1
        return f"0:{next_id}"

    stats = {"nodes": 0, "solos": 0, "shapes": 0, "paths": 0, "feathers": 0, "clips": 0, "animations": 0}
    obj_ids: Dict[int, str] = {}
    named_ids: Dict[str, str] = {}
    node_local_xy: Dict[str, Tuple[float, float]] = {}

    def prealloc(node: GroupNode, parent_wx: float = 0.0, parent_wy: float = 0.0):
        nid = alloc_id()
        obj_ids[id(node)] = nid
        named_ids[node.name] = nid
        if node.pivot_ref is not None:
            wx, wy = tp(*node.pivot_ref)
        else:
            wx, wy = parent_wx, parent_wy
        node_local_xy[node.name] = (wx - parent_wx, wy - parent_wy)
        for ch in node.children:
            if isinstance(ch, GroupNode):
                prealloc(ch, wx, wy)
            else:
                sid = alloc_id()
                obj_ids[id(ch)] = sid
                named_ids[ch.name] = sid

    prealloc(root)

    # Exact DrawRules targeting <Shape> Drawable IDs to keep clean semantic hierarchy
    # AND guarantee exact #1 Original Z-interleaving during ALL gestures & turns!
    draw_rules_map = {
        "BackWigParallax":    ("LeftStocking",               "before"),
        "WigSwayLeftPivot":   ("BackWigRightSideWave3_Mass", "after"),
        "LeftShoulderPivot":  ("RightCascadeFront3_Spiral",  "after"),
        "RightShoulderPivot": ("RightCascadeFront3_Spiral",  "after"),
        "ApplePropPivot":     ("RightCuffFold3",             "after"),
        "LeftWristPivot":     ("AppleStem",                  "after"),
        "RightWristPivot":    ("AppleStem",                  "after"),
        "LeftGestShoulder":   ("AppleStem",                  "after"),
        "RightGestShoulder":  ("AppleStem",                  "after"),
    }

    def fmt_paint_children(p: FillPaint, opacity: float, ox: float, oy: float, indent: str) -> List[str]:
        if isinstance(p, str):
            return [f'{indent}<SolidColor colorValue="{hex_to_argb(p, opacity)}"/>']
        elif isinstance(p, LinearGrad):
            x1, y1 = tp(p.x1, p.y1); x2, y2 = tp(p.x2, p.y2)
            out = [f'{indent}<LinearGradient startX="{x1 - ox:.2f}" startY="{y1 - oy:.2f}" endX="{x2 - ox:.2f}" endY="{y2 - oy:.2f}" opacity="{opacity:.3f}">']
            for s in p.stops:
                out.append(f'{indent}    <GradientStop position="{s.pos:.3f}" colorValue="{hex_to_argb(s.color, s.opacity)}"/>')
            out.append(f'{indent}</LinearGradient>')
            return out
        elif isinstance(p, RadialGrad):
            cx, cy = tp(p.cx, p.cy); r = ts(p.r)
            out = [f'{indent}<RadialGradient startX="{cx - ox:.2f}" startY="{cy - oy:.2f}" endX="{cx - ox + r:.2f}" endY="{cy - oy:.2f}" opacity="{opacity:.3f}">']
            for s in p.stops:
                out.append(f'{indent}    <GradientStop position="{s.pos:.3f}" colorValue="{hex_to_argb(s.color, s.opacity)}"/>')
            out.append(f'{indent}</RadialGradient>')
            return out
        return []

    def emit_points_path(item: PathItem, ox: float, oy: float, indent: str) -> List[str]:
        stats["paths"] += 1
        start, curves = item.start, item.curves
        if item.closed and cubic_signed_area(start, curves) < 0:
            start, curves = reverse_cubic(start, curves)

        pts_in: List[Optional[Tuple[float, float]]] = []
        pts_pos: List[Tuple[float, float]] = []
        pts_out: List[Optional[Tuple[float, float]]] = []

        def loc(rx: float, ry: float) -> Tuple[float, float]:
            ax, ay = tp(rx, ry)
            return (ax - ox, ay - oy)

        if item.closed:
            n = len(curves)
            anchors = [start] + [(c[4], c[5]) for c in curves[:-1]]
            for i in range(n):
                p = anchors[i]; prev_seg = curves[(i - 1) % n]; next_seg = curves[i]
                pts_pos.append(loc(*p))
                pts_in.append(loc(prev_seg[2], prev_seg[3]))
                pts_out.append(loc(next_seg[0], next_seg[1]))
        else:
            n = len(curves)
            pts_pos.append(loc(*start)); pts_in.append(None); pts_out.append(loc(curves[0][0], curves[0][1]))
            for i in range(n):
                c = curves[i]
                pts_pos.append(loc(c[4], c[5])); pts_in.append(loc(c[2], c[3]))
                pts_out.append(loc(curves[i + 1][0], curves[i + 1][1]) if i + 1 < n else None)

        lines = [f'{indent}<PointsPath isClosed="{"true" if item.closed else "false"}" isClockwise="true" name="{item.name}_Path">']
        for pos, hin, hout in zip(pts_pos, pts_in, pts_out):
            x, y = pos
            in_dist = math.hypot(hin[0] - x, hin[1] - y) if hin is not None else 0.0
            in_rot = math.atan2(hin[1] - y, hin[0] - x) if (hin is not None and in_dist > 1e-4) else 0.0
            out_dist = math.hypot(hout[0] - x, hout[1] - y) if hout is not None else 0.0
            out_rot = math.atan2(hout[1] - y, hout[0] - x) if (hout is not None and out_dist > 1e-4) else 0.0
            if in_dist < 1e-4 and out_dist < 1e-4:
                lines.append(f'{indent}    <StraightVertex x="{x:.2f}" y="{y:.2f}"/>')
            else:
                lines.append(
                    f'{indent}    <CubicDetachedVertex x="{x:.2f}" y="{y:.2f}" '
                    f'inRotation="{in_rot:.5f}" inDistance="{in_dist:.2f}" '
                    f'outRotation="{out_rot:.5f}" outDistance="{out_dist:.2f}"/>'
                )
        lines.append(f'{indent}</PointsPath>')
        return lines

    def emit_shape(item: PathItem, ox: float, oy: float, indent: str, assign_id: Optional[str] = None) -> List[str]:
        stats["shapes"] += 1
        sid = assign_id or obj_ids.get(id(item)) or alloc_id()
        lines = [f'{indent}<Shape name="{item.name}" id="{sid}">']
        lines.extend(emit_points_path(item, ox, oy, indent + "    "))
        if not item.is_clipper:
            if item.fill is not None:
                if item.feather is not None:
                    stats["feathers"] += 1
                    lines.append(f'{indent}    <Fill fillRule="clockwise" name="Fill">')
                    lines.extend(fmt_paint_children(item.fill, item.fill_opacity, ox, oy, indent + "        "))
                    f = item.feather
                    lines.append(f'{indent}        <Feather strength="{ts(f.strength):.2f}" offsetX="{ts(f.offset_x):.2f}" offsetY="{ts(f.offset_y):.2f}" inner="{"true" if f.inner else "false"}"/>')
                    lines.append(f'{indent}    </Fill>')
                else:
                    lines.append(f'{indent}    <Fill name="Fill">')
                    lines.extend(fmt_paint_children(item.fill, item.fill_opacity, ox, oy, indent + "        "))
                    lines.append(f'{indent}    </Fill>')
            for idx, ef in enumerate(item.extra_fills):
                if ef.paint is None: continue
                if ef.feather is not None:
                    stats["feathers"] += 1
                    lines.append(f'{indent}    <Fill fillRule="clockwise" name="Shade25D_{idx+1}">')
                    lines.extend(fmt_paint_children(ef.paint, ef.opacity, ox, oy, indent + "        "))
                    f = ef.feather
                    lines.append(f'{indent}        <Feather strength="{ts(f.strength):.2f}" offsetX="{ts(f.offset_x):.2f}" offsetY="{ts(f.offset_y):.2f}" inner="{"true" if f.inner else "false"}"/>')
                    lines.append(f'{indent}    </Fill>')
                else:
                    lines.append(f'{indent}    <Fill name="ExtraFill_{idx+1}">')
                    lines.extend(fmt_paint_children(ef.paint, ef.opacity, ox, oy, indent + "        "))
                    lines.append(f'{indent}    </Fill>')
            if item.stroke is not None:
                lines.append(f'{indent}    <Stroke thickness="{ts(item.stroke_width):.2f}" cap="{item.cap}" join="{item.join}" transformAffectsStroke="false" name="Outline">')
                lines.append(f'{indent}        <SolidColor colorValue="{hex_to_argb(item.stroke, item.stroke_opacity)}"/>')
                lines.append(f'{indent}    </Stroke>')
        lines.append(f'{indent}</Shape>')
        return lines

    def emit_group(node: GroupNode, parent_wx: float, parent_wy: float, indent: str) -> List[str]:
        nid = obj_ids[id(node)]
        lx, ly = node_local_xy[node.name]
        wx, wy = parent_wx + lx, parent_wy + ly

        tag = "Solo" if node.is_solo else "Node"
        if node.is_solo:
            stats["solos"] += 1
        else:
            stats["nodes"] += 1

        attrs = []
        if abs(lx) > 1e-4 or abs(ly) > 1e-4 or node.pivot_ref is not None:
            attrs.append(f'x="{lx:.2f}"')
            attrs.append(f'y="{ly:.2f}"')
        if node.opacity < 0.999:
            attrs.append(f'opacity="{node.opacity:.3f}"')
        if node.is_solo and node.active_child:
            attrs.append(f'activeComponentId="{named_ids[node.active_child]}"')
        attrs.append(f'name="{node.name}"')
        attrs.append(f'id="{nid}"')

        lines = [f'{indent}<{tag} {" ".join(attrs)}>']
        if node.name in draw_rules_map:
            target_name, placement = draw_rules_map[node.name]
            target_id = named_ids[target_name]
            rule_id = alloc_id()
            lines.append(f'{indent}    <DrawRules drawTargetId="{rule_id}">')
            lines.append(f'{indent}        <DrawTarget drawableId="{target_id}" placementValue="{placement}" id="{rule_id}"/>')
            lines.append(f'{indent}    </DrawRules>')
        if node.clip_shape is not None:
            stats["clips"] += 1
            clip_id = alloc_id()
            lines.extend(emit_shape(node.clip_shape, wx, wy, indent + "    ", assign_id=clip_id))
            lines.append(f'{indent}    <ClippingShape sourceId="{clip_id}" fillRule="nonZero" isVisible="true"/>')
        # Sibling draw order in RML is FIRST-DECLARED-ON-TOP (reverse of back-to-front!)
        for ch in reversed(node.children):
            if isinstance(ch, GroupNode):
                lines.extend(emit_group(ch, wx, wy, indent + "    "))
            else:
                lines.extend(emit_shape(ch, wx, wy, indent + "    "))
        lines.append(f'{indent}</{tag}>')
        return lines

    tree_lines = emit_group(root, 0.0, 0.0, "        ")

    # Build Complete Interactive Rig (ViewModel, Joysticks, Multi-Layer StateMachine, Animations)
    rig = RigBuilder(named_ids, node_local_xy, alloc_id)
    rig.build_all_animations()
    stats["animations"] = len(rig.animations_xml)

    joysticks_xml = rig.emit_joysticks_xml()
    sm_xml = rig.emit_state_machine_xml()
    root_vm_xml = rig.emit_root_viewmodel_xml()

    # Assemble Rive 1.16.0 RML (Transparent Artboard, StateMachine BEFORE LinearAnimations!)
    rml = [
        '<Rive version="1" kind="fragment">',
        f'    <Artboard defaultStateMachineId="{rig.sm_id}" viewModelId="{rig.vm_id}" viewModelInstanceId="{rig.vmi_id}" styleId="0:5" width="1000" height="1000" name="Artboard" id="0:2">',
        '        <LayoutComponentStyle name="Artboard Style" id="0:5"/>',
        '',
        *tree_lines,
        '',
        joysticks_xml,
        '',
        sm_xml,
        '',
        *rig.animations_xml,
        '    </Artboard>',
        '',
        root_vm_xml,
        '</Rive>',
    ]
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(rml) + "\n")
    return stats

def main() -> None:
    base = "/Users/apple/Downloads/VidyaSpark-Character"
    root = build_character()
    svg_path = os.path.join(base, "artwork/vector/newton_neutral.svg")
    rml_path = os.path.join(base, "rive-project/scene.rml")
    emit_svg(root, svg_path)
    stats = emit_rml(root, rml_path)
    print(f"Wrote {svg_path}")
    print(f"Wrote {rml_path}")
    print(f"Full Rig RML Stats: {stats}")

if __name__ == "__main__":
    main()
