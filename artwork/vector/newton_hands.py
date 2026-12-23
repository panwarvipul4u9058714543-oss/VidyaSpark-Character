#!/usr/bin/env python3
"""
Reusable 4-Fingered Hand Sets (Locked Round 3 Apple-Hold Hands + Bold 1.38x Gesture Hand Solos)
and Restrained Optional Educational FX (Realization & Celebration) for Sir Isaac Newton.

- LeftHoldAppleHand / RightHoldAppleHand: 100% LOCKED to Approved Checkpoint 1 Round 3!
- LeftHandSolo  (pivot (10.0, 728.0) on LeftGestWrist):  7 expressive 4-fingered gesture hands
- RightHandSolo (pivot (508.0, 736.0) on RightGestWrist): 7 expressive 4-fingered gesture hands
"""

from __future__ import annotations
import math
from typing import List, Tuple
from newton_core import (
    PAL, GroupNode, PathItem, LinearGrad, RadialGrad, Stop, FeatherSpec,
    smooth_closed, smooth_open, ellipse_curves
)

LEFT_HAND_POSES = [
    "LH_Relaxed", "LH_OpenPalm", "LH_Point",
    "LH_Wave", "LH_ThumbsUp", "LH_Fist", "LH_ChinRest",
]

RIGHT_HAND_POSES = [
    "RH_Relaxed", "RH_OpenPalm", "RH_Point",
    "RH_Wave", "RH_ThumbsUp", "RH_Fist", "RH_ChinRest",
]

def _skin_grad(x1: float, y1: float, x2: float, y2: float) -> LinearGrad:
    return LinearGrad(x1, y1, x2, y2, [
        Stop(0.0, PAL["skin_light"]),
        Stop(0.62, PAL["skin_base"]),
        Stop(1.0, PAL["skin_mid"]),
    ])

def _shift_pts(
    pts: List[Tuple[float, float]], cx: float, cy: float, sx: float = 1.0, sy: float = 1.0
) -> List[Tuple[float, float]]:
    return [(cx + dx * sx, cy + dy * sy) for dx, dy in pts]

# ---------------------------------------------------------------------------
# 100% LOCKED Approved Round 3 Apple-Holding Hands (Used in LA_HoldApple / RA_HoldApple)
# ---------------------------------------------------------------------------
def build_left_hold_apple_hand() -> GroupNode:
    lhand_st, lhand_crv = smooth_closed([
        (114, 750),
        (119, 730), (130, 712), (138, 714), (132, 732),
        (142, 719), (150, 722), (138, 740),
        (152, 730), (159, 735), (146, 748),
        (160, 743), (166, 750), (151, 764),
        (134, 770), (118, 764)
    ], 0.25)
    return GroupNode("LH_HoldApple", [
        PathItem("LeftHandBase", lhand_st, lhand_crv, True,
                 fill=_skin_grad(128, 720, 142, 768), stroke=PAL["ink"], stroke_width=2.1),
        PathItem("LeftPalmCrease1", *smooth_open([(125, 748), (134, 753), (140, 752)], 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.4),
        PathItem("LeftPalmCrease2", *smooth_open([(122, 755), (130, 759)], 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.3),
    ])

def build_right_hold_apple_hand() -> GroupNode:
    rhand_st, rhand_crv = smooth_closed([
        (262, 725), (254, 712),
        (237, 704), (225, 706), (228, 714), (243, 719),
        (220, 718), (215, 725), (222, 730), (240, 731),
        (218, 735), (217, 742), (224, 744), (241, 744),
        (225, 748), (226, 755), (236, 757),
        (253, 760), (267, 751), (269, 736)
    ], 0.26)
    return GroupNode("RH_HoldApple", [
        PathItem("RightHandBase", rhand_st, rhand_crv, True,
                 fill=_skin_grad(238, 710, 260, 756), stroke=PAL["ink"], stroke_width=2.1),
        PathItem("RightPalmCrease1", *smooth_open([(252, 728), (248, 738), (252, 746)], 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.4),
        PathItem("RightPalmCrease2", *smooth_open([(242, 748), (250, 751)], 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.3),
    ])

# ---------------------------------------------------------------------------
# Left Gesture Hand Solo (Viewer's Left, LeftGestWrist Pivot = (10.0, 728.0))
# Arm extends LEFT; wrist attaches on the +X (right) side of each hand!
# ---------------------------------------------------------------------------
def build_left_hand_solo(cx: float = 10.0, cy: float = 728.0, s: float = 1.38) -> GroupNode:
    # 1. LH_Relaxed — Soft curved resting hand aligned with left-extending wrist
    rel_pts = _shift_pts([
        (8, -11), (-4, -14), (-22, -11), (-24, -4), (-10, -3),
        (-28, 0), (-28, 7), (-10, 5),
        (-24, 11), (-21, 17), (-6, 11),
        (-12, 19), (-5, 22), (6, 13), (10, 4)
    ], cx, cy, s, s)
    lh_relaxed = GroupNode("LH_Relaxed", [
        PathItem("LH_Rel_Body", *smooth_closed(rel_pts, 0.25), True,
                 fill=_skin_grad(cx - 24*s, cy - 14*s, cx + 10*s, cy + 18*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("LH_Rel_Crease", *smooth_open(_shift_pts([(-4, -3), (-1, 5)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.4),
    ])

    # 2. LH_OpenPalm — Expressive presenting open palm splayed outward-left
    palm_pts = _shift_pts([
        (10, 10), (-2, 16), (-14, 15),
        (-32, 12), (-34, 5), (-16, 3),
        (-39, -3), (-38, -11), (-17, -6),
        (-32, -20), (-26, -26), (-10, -13),
        (-10, -27), (-2, -28), (3, -12),
        (12, -8)
    ], cx, cy, s, s)
    lh_open = GroupNode("LH_OpenPalm", [
        PathItem("LH_Palm_Body", *smooth_closed(palm_pts, 0.24), True,
                 fill=_skin_grad(cx - 32*s, cy - 20*s, cx + 12*s, cy + 16*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("LH_Palm_Crease", *smooth_open(_shift_pts([(-10, -4), (-3, 4), (4, 2)], cx, cy, s, s), 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 3. LH_Point — Crisp bold extended index finger pointing straight LEFT (rotates with wrist for L/Up/Down!)
    pt_pts = _shift_pts([
        (11, 10), (-2, 16), (-15, 14), (-20, 6), (-18, -1),
        (-46, -5), (-48, -13), (-18, -14),
        (-11, -24), (-3, -24), (3, -13), (12, -8)
    ], cx, cy, s, s)
    lh_point = GroupNode("LH_Point", [
        PathItem("LH_Pt_Body", *smooth_closed(pt_pts, 0.22), True,
                 fill=_skin_grad(cx - 42*s, cy - 18*s, cx + 12*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("LH_Pt_Curl1", *smooth_open(_shift_pts([(-16, 2), (-5, 4), (-3, 12)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("LH_Pt_Curl2", *smooth_open(_shift_pts([(-14, 9), (-5, 11)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 4. LH_Wave — Cheerful open waving hand splayed outward-left (tilts upright when arm lifts!)
    wav_pts = _shift_pts([
        (10, 12), (-4, 16), (-18, 13),
        (-33, 17), (-35, 10), (-19, 5),
        (-39, 1), (-39, -7), (-19, -4),
        (-36, -16), (-31, -23), (-14, -12),
        (-22, -26), (-14, -30), (-3, -14),
        (11, -9)
    ], cx, cy, s, s)
    lh_wave = GroupNode("LH_Wave", [
        PathItem("LH_Wav_Body", *smooth_closed(wav_pts, 0.24), True,
                 fill=_skin_grad(cx - 34*s, cy - 22*s, cx + 10*s, cy + 16*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("LH_Wav_Crease", *smooth_open(_shift_pts([(-10, -5), (-5, 3), (-8, 9)], cx, cy, s, s), 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 5. LH_ThumbsUp — Bold approving thumbs-up! (Thumb points straight UP relative to horizontal wrist!)
    th_pts = _shift_pts([
        (10, 12), (-14, 14), (-22, 5), (-21, -7),
        (-10, -12), (-12, -34), (-2, -36), (3, -14),
        (11, -10), (12, 2)
    ], cx, cy, s, s)
    lh_thumb = GroupNode("LH_ThumbsUp", [
        PathItem("LH_Th_Body", *smooth_closed(th_pts, 0.24), True,
                 fill=_skin_grad(cx - 18*s, cy - 32*s, cx + 12*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("LH_Th_F1", *smooth_open(_shift_pts([(-19, -4), (-2, -4)], cx, cy, s, s), 0.25),
                 False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("LH_Th_F2", *smooth_open(_shift_pts([(-19, 2), (-2, 2)], cx, cy, s, s), 0.25),
                 False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("LH_Th_F3", *smooth_open(_shift_pts([(-16, 8), (-3, 8)], cx, cy, s, s), 0.25),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 6. LH_Fist — Enthusiastic compact fist pump
    fist_pts = _shift_pts([
        (10, 11), (-8, 16), (-22, 10), (-24, -5), (-14, -16), (4, -15), (12, -6)
    ], cx, cy, s, s)
    lh_fist = GroupNode("LH_Fist", [
        PathItem("LH_Fist_Body", *smooth_closed(fist_pts, 0.32), True,
                 fill=_skin_grad(cx - 20*s, cy - 14*s, cx + 12*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("LH_Fist_Thumb", *smooth_open(_shift_pts([(-20, 2), (-4, -3), (1, 6)], cx, cy, s, s), 0.32),
                 False, stroke=PAL["ink"], stroke_width=1.8),
        PathItem("LH_Fist_K1", *smooth_open(_shift_pts([(-13, -13), (-13, -4)], cx, cy, s, s), 0.2),
                 False, stroke=PAL["ink"], stroke_width=1.5),
        PathItem("LH_Fist_K2", *smooth_open(_shift_pts([(-4, -13), (-4, -4)], cx, cy, s, s), 0.2),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 7. LH_ChinRest — Curved chin-resting hand
    chin_pts = _shift_pts([
        (10, 12), (-4, 16), (-18, 10), (-24, -4),
        (-36, -12), (-32, -20), (-14, -12),
        (-10, -28), (-2, -28), (2, -12), (11, -6)
    ], cx, cy, s, s)
    lh_chin = GroupNode("LH_ChinRest", [
        PathItem("LH_Chin_Body", *smooth_closed(chin_pts, 0.24), True,
                 fill=_skin_grad(cx - 28*s, cy - 24*s, cx + 10*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("LH_Chin_Fold", *smooth_open(_shift_pts([(-10, 2), (-2, 5)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    return GroupNode(
        name="LeftHandSolo",
        is_solo=True,
        active_child="LH_Relaxed",
        children=[lh_relaxed, lh_open, lh_point, lh_wave, lh_thumb, lh_fist, lh_chin],
    )

# ---------------------------------------------------------------------------
# Right Gesture Hand Solo (Viewer's Right, RightGestWrist Pivot = (508.0, 736.0))
# Arm extends RIGHT; wrist attaches on the -X (left) side of each hand!
# ---------------------------------------------------------------------------
def build_right_hand_solo(cx: float = 508.0, cy: float = 736.0, s: float = 1.38) -> GroupNode:
    # 1. RH_Relaxed — Soft resting right hand aligned with right-extending wrist
    rel_pts = _shift_pts([
        (-8, -11), (4, -14), (22, -11), (24, -4), (10, -3),
        (28, 0), (28, 7), (10, 5),
        (24, 11), (21, 17), (6, 11),
        (12, 19), (5, 22), (-6, 13), (-10, 4)
    ], cx, cy, s, s)
    rh_relaxed = GroupNode("RH_Relaxed", [
        PathItem("RH_Rel_Body", *smooth_closed(rel_pts, 0.25), True,
                 fill=_skin_grad(cx - 10*s, cy - 14*s, cx + 24*s, cy + 18*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("RH_Rel_Crease", *smooth_open(_shift_pts([(4, -3), (1, 5)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.4),
    ])

    # 2. RH_OpenPalm — Expressive open palm splayed outward-right
    palm_pts = _shift_pts([
        (-10, 10), (2, 16), (14, 15),
        (32, 12), (34, 5), (16, 3),
        (39, -3), (38, -11), (17, -6),
        (32, -20), (26, -26), (10, -13),
        (10, -27), (2, -28), (-3, -12),
        (-12, -8)
    ], cx, cy, s, s)
    rh_open = GroupNode("RH_OpenPalm", [
        PathItem("RH_Palm_Body", *smooth_closed(palm_pts, 0.24), True,
                 fill=_skin_grad(cx - 12*s, cy - 20*s, cx + 32*s, cy + 16*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("RH_Palm_Crease", *smooth_open(_shift_pts([(-4, 2), (3, 4), (10, -4)], cx, cy, s, s), 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 3. RH_Point — Crisp bold extended index finger pointing straight RIGHT!
    pt_pts = _shift_pts([
        (-11, 10), (2, 16), (15, 14), (20, 6), (18, -1),
        (46, -5), (48, -13), (18, -14),
        (11, -24), (3, -24), (-3, -13), (-12, -8)
    ], cx, cy, s, s)
    rh_point = GroupNode("RH_Point", [
        PathItem("RH_Pt_Body", *smooth_closed(pt_pts, 0.22), True,
                 fill=_skin_grad(cx - 12*s, cy - 18*s, cx + 42*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("RH_Pt_Curl1", *smooth_open(_shift_pts([(16, 2), (5, 4), (3, 12)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("RH_Pt_Curl2", *smooth_open(_shift_pts([(14, 9), (5, 11)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 4. RH_Wave — Cheerful open waving hand splayed outward-right
    wav_pts = _shift_pts([
        (-10, 12), (4, 16), (18, 13),
        (33, 17), (35, 10), (19, 5),
        (39, 1), (39, -7), (19, -4),
        (36, -16), (31, -23), (14, -12),
        (22, -26), (14, -30), (3, -14),
        (-11, -9)
    ], cx, cy, s, s)
    rh_wave = GroupNode("RH_Wave", [
        PathItem("RH_Wav_Body", *smooth_closed(wav_pts, 0.24), True,
                 fill=_skin_grad(cx - 10*s, cy - 22*s, cx + 34*s, cy + 16*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("RH_Wav_Crease", *smooth_open(_shift_pts([(10, -5), (5, 3), (8, 9)], cx, cy, s, s), 0.35),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 5. RH_ThumbsUp — Bold approving thumbs-up!
    th_pts = _shift_pts([
        (-10, 12), (14, 14), (22, 5), (21, -7),
        (10, -12), (12, -34), (2, -36), (-3, -14),
        (-11, -10), (-12, 2)
    ], cx, cy, s, s)
    rh_thumb = GroupNode("RH_ThumbsUp", [
        PathItem("RH_Th_Body", *smooth_closed(th_pts, 0.24), True,
                 fill=_skin_grad(cx - 12*s, cy - 32*s, cx + 18*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("RH_Th_F1", *smooth_open(_shift_pts([(2, -4), (19, -4)], cx, cy, s, s), 0.25),
                 False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("RH_Th_F2", *smooth_open(_shift_pts([(2, 2), (19, 2)], cx, cy, s, s), 0.25),
                 False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("RH_Th_F3", *smooth_open(_shift_pts([(3, 8), (16, 8)], cx, cy, s, s), 0.25),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 6. RH_Fist — Enthusiastic compact fist pump
    fist_pts = _shift_pts([
        (-10, 11), (8, 16), (22, 10), (24, -5), (14, -16), (-4, -15), (-12, -6)
    ], cx, cy, s, s)
    rh_fist = GroupNode("RH_Fist", [
        PathItem("RH_Fist_Body", *smooth_closed(fist_pts, 0.32), True,
                 fill=_skin_grad(cx - 12*s, cy - 14*s, cx + 20*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("RH_Fist_Thumb", *smooth_open(_shift_pts([(20, 2), (4, -3), (-1, 6)], cx, cy, s, s), 0.32),
                 False, stroke=PAL["ink"], stroke_width=1.8),
        PathItem("RH_Fist_K1", *smooth_open(_shift_pts([(4, -13), (4, -4)], cx, cy, s, s), 0.2),
                 False, stroke=PAL["ink"], stroke_width=1.5),
        PathItem("RH_Fist_K2", *smooth_open(_shift_pts([(13, -13), (13, -4)], cx, cy, s, s), 0.2),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 7. RH_ChinRest — Thoughtful chin-cupping hand (NO V-notch! Curved index resting along jaw + tucked curled fingers!)
    # Oriented along +X so when forearm rises vertically (-90°), curved index + thumb cradle Newton's plump chin pouch!
    chin_pts = _shift_pts([
        (-10, 12), (6, 15), (20, 12), (27, 4), (25, -4), (17, -6),
        (36, -9), (38, -17), (16, -18),
        (2, -16), (-11, -9)
    ], cx, cy, s, s)
    rh_chin = GroupNode("RH_ChinRest", [
        PathItem("RH_Chin_Body", *smooth_closed(chin_pts, 0.26), True,
                 fill=_skin_grad(cx - 10*s, cy - 16*s, cx + 32*s, cy + 14*s), stroke=PAL["ink"], stroke_width=2.2),
        PathItem("RH_Chin_Curl1", *smooth_open(_shift_pts([(22, 1), (10, 2), (8, 9)], cx, cy, s, s), 0.32),
                 False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("RH_Chin_Curl2", *smooth_open(_shift_pts([(20, 7), (10, 8)], cx, cy, s, s), 0.3),
                 False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    return GroupNode(
        name="RightHandSolo",
        is_solo=True,
        active_child="RH_Relaxed",
        children=[rh_relaxed, rh_open, rh_point, rh_wave, rh_thumb, rh_fist, rh_chin],
    )

# ---------------------------------------------------------------------------
# Restrained Optional Educational FX (Opacity = 0 at Neutral & ReducedMotion!)
# ---------------------------------------------------------------------------
def _star_pts(cx: float, cy: float, r_out: float, r_in: float) -> List[Tuple[float, float]]:
    pts = []
    for i in range(8):
        ang = math.radians(i * 45.0 - 90.0)
        r = r_out if i % 2 == 0 else r_in
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts

def build_optional_effects() -> GroupNode:
    """Subtle golden Realization lightbulb + Celebration sparkles (opacity=0 by default)."""
    bx, by = 92.0, 26.0
    bulb_st, bulb_crv = smooth_closed([
        (bx, by - 26), (bx + 20, by - 16), (bx + 22, by + 2), (bx + 12, by + 16),
        (bx + 9, by + 26), (bx - 9, by + 26), (bx - 12, by + 16),
        (bx - 22, by + 2), (bx - 20, by - 16)
    ], 0.34)
    base_st, base_crv = smooth_closed([
        (bx - 9, by + 26), (bx + 9, by + 26), (bx + 8, by + 36), (bx - 8, by + 36)
    ], 0.2)
    glow_st, glow_crv = ellipse_curves(bx, by - 2, 34, 34, 0)
    realization_fx = GroupNode("RealizationFX", pivot_ref=(bx, by), opacity=0.0, children=[
        PathItem("RealizationGlow", glow_st, glow_crv, True,
                 fill=RadialGrad(bx, by - 2, 34, [Stop(0.0, PAL["fx_glow"], 0.85), Stop(1.0, PAL["fx_spark"], 0.0)]),
                 feather=FeatherSpec(8.0, inner=False)),
        PathItem("RealizationBulb", bulb_st, bulb_crv, True,
                 fill=RadialGrad(bx - 5, by - 8, 26, [Stop(0.0, "#FFFFFF"), Stop(0.45, PAL["fx_glow"]), Stop(1.0, PAL["gold_base"])]),
                 stroke=PAL["ink"], stroke_width=2.0),
        PathItem("RealizationFilament", *smooth_open([(bx - 5, by + 18), (bx - 4, by + 2), (bx, by - 4), (bx + 4, by + 2), (bx + 5, by + 18)], 0.3),
                 False, stroke=PAL["gold_sh"], stroke_width=1.8),
        PathItem("RealizationBase", base_st, base_crv, True, fill=PAL["wig_mid"], stroke=PAL["ink"], stroke_width=1.9),
        PathItem("RealizationRay1", *smooth_open([(bx, by - 36), (bx, by - 48)], 0.2), False, stroke=PAL["gold_base"], stroke_width=2.8),
        PathItem("RealizationRay2", *smooth_open([(bx - 28, by - 24), (bx - 38, by - 32)], 0.2), False, stroke=PAL["gold_base"], stroke_width=2.6),
        PathItem("RealizationRay3", *smooth_open([(bx + 28, by - 24), (bx + 38, by - 32)], 0.2), False, stroke=PAL["gold_base"], stroke_width=2.6),
        PathItem("RealizationRay4", *smooth_open([(bx - 32, by), (bx - 44, by)], 0.2), False, stroke=PAL["gold_base"], stroke_width=2.4),
        PathItem("RealizationRay5", *smooth_open([(bx + 32, by), (bx + 44, by)], 0.2), False, stroke=PAL["gold_base"], stroke_width=2.4),
    ])

    s1 = _star_pts(112, 48, 18, 5.5)
    s2 = _star_pts(546, 36, 16, 5.0)
    s3 = _star_pts(64, 152, 12, 3.8)
    s4 = _star_pts(616, 124, 13, 4.0)
    celebration_fx = GroupNode("CelebrationFX", pivot_ref=(330.0, 90.0), opacity=0.0, children=[
        PathItem("CelebStar1", *smooth_closed(s1, 0.14), True, fill=PAL["gold_hi"], stroke=PAL["gold_sh"], stroke_width=1.5),
        PathItem("CelebStar2", *smooth_closed(s2, 0.14), True, fill=PAL["fx_spark"], stroke=PAL["gold_sh"], stroke_width=1.5),
        PathItem("CelebStar3", *smooth_closed(s3, 0.14), True, fill=PAL["apple_hi"], stroke=PAL["apple_sh"], stroke_width=1.4),
        PathItem("CelebStar4", *smooth_closed(s4, 0.14), True, fill=PAL["gold_hi"], stroke=PAL["gold_sh"], stroke_width=1.4),
    ])

    # Dedicated one-shot sparkle burst owned exclusively by CelebrateTriggerLayer (zero layer collision!)
    sb1 = _star_pts(104, 52, 20, 6.0)
    sb2 = _star_pts(552, 40, 18, 5.5)
    sb3 = _star_pts(60, 158, 14, 4.2)
    sb4 = _star_pts(620, 128, 15, 4.5)
    celebrate_burst_fx = GroupNode("CelebrateBurstFX", pivot_ref=(330.0, 90.0), opacity=0.0, children=[
        PathItem("BurstStar1", *smooth_closed(sb1, 0.14), True, fill=PAL["gold_hi"], stroke=PAL["gold_sh"], stroke_width=1.5),
        PathItem("BurstStar2", *smooth_closed(sb2, 0.14), True, fill=PAL["fx_spark"], stroke=PAL["gold_sh"], stroke_width=1.5),
        PathItem("BurstStar3", *smooth_closed(sb3, 0.14), True, fill=PAL["apple_hi"], stroke=PAL["apple_sh"], stroke_width=1.4),
        PathItem("BurstStar4", *smooth_closed(sb4, 0.14), True, fill=PAL["gold_hi"], stroke=PAL["gold_sh"], stroke_width=1.4),
    ])

    return GroupNode("OptionalEffects", [realization_fx, celebration_fx, celebrate_burst_fx])
