#!/usr/bin/env python3
"""
All 12 Lip-Sync Viseme Shapes for Sir Isaac Newton (`MouthVisemeSolo`),
faithful to `references/character-sheets/ChatGPT Image Dec 21, 2026 at 12_28_25 AM.png`
and locked to Approved Round 3 Neutral mouth coordinates (cx ≈ 238, cy ≈ 616).

Viseme enum order (matches CharacterViewModel MouthShape):
  0: neutral       (exact Round 3 locked neutral pout!)
  1: mbp           (closed pressed lips — M/B/P)
  2: aa            (tall wide open mouth w/ teeth & tongue — A)
  3: ee            (wide grin w/ upper teeth & cavity — E/EE)
  4: oo            (tall rounded oval O w/ tongue — O)
  5: uu            (compact puckered small O — U/OO)
  6: fv            (upper teeth over lower lip — F/V)
  7: l             (medium open w/ raised tongue tip — L)
  8: th            (tongue peeking gently between teeth & lip — TH)
  9: sz            (compact clenched dental smile — S/Z)
 10: smile         (warm curved closed smile — Smile)
 11: speak_slight  (conversational slightly open speaking mouth)
"""

from __future__ import annotations
from typing import List
from newton_core import (
    PAL, GroupNode, PathItem, LinearGrad, RadialGrad, Stop,
    smooth_closed, smooth_open, ellipse_curves
)

VISEME_NAMES = [
    "neutral", "mbp", "aa", "ee", "oo", "uu",
    "fv", "l", "th", "sz", "smile", "speak_slight",
]

def _philtrum(prefix: str) -> List[PathItem]:
    """Subtle curved philtrum shadow tucked directly beneath the nose."""
    phil_st, phil_crv = smooth_closed([(214, 591), (223, 592), (217, 603), (209, 611)], 0.28)
    return [
        PathItem(f"{prefix}_PhiltrumSh", phil_st, phil_crv, True, fill=PAL["skin_deep"], fill_opacity=0.45),
        PathItem(f"{prefix}_PhiltrumLine", *smooth_open([(214, 592), (211, 602), (209, 611)], 0.28),
                 False, stroke=PAL["ink"], stroke_width=1.6),
    ]

def _chin_ticks(prefix: str, dy: float = 0.0) -> List[PathItem]:
    return [
        PathItem(f"{prefix}_ChinTick1", *smooth_open([(244, 628 + dy), (254, 632.5 + dy), (258, 637 + dy)], 0.34),
                 False, stroke=PAL["ink"], stroke_width=1.65),
        PathItem(f"{prefix}_ChinTick2", *smooth_open([(249, 641 + dy), (258, 643 + dy)], 0.28),
                 False, stroke=PAL["ink"], stroke_width=1.45),
    ]

def build_viseme_solo() -> GroupNode:
    """Build MouthVisemeSolo containing all 12 viseme Groups (default active: V_neutral)."""

    # 0. NEUTRAL — Wraps `EmotionMouthSolo` (owned by EmotionLayer!) so:
    #    - `emotion=neutral` displays `EM_neutral` (100% LOCKED Approved Round 3 pout!)
    #    - Other emotions (`happy`, `excited`, `proud`, `surprised`, `realization`, etc.)
    #      display genuinely expressive mouths when `speaking=false` & `mouthShape=neutral`,
    #      and seamlessly yield to lip-sync visemes whenever `speaking=true` or `mouthShape!=neutral`!
    phil_st, phil_crv = smooth_closed([(214, 591), (223, 592), (217, 603), (209, 611)], 0.28)
    llip_st, llip_crv = smooth_closed([
        (223, 612), (242, 612), (255, 614), (252, 622), (243, 627), (231, 627), (224, 620)
    ], 0.34)
    llip_hi_st, llip_hi_crv = ellipse_curves(238, 618.5, 7.2, 3.2, -5)
    em_neutral = GroupNode("EM_neutral", [
        GroupNode("MouthBase", [
            PathItem("PhiltrumShadow", phil_st, phil_crv, True, fill=PAL["skin_deep"], fill_opacity=0.50),
            PathItem("PhiltrumCurve", *smooth_open([(214, 592), (211, 602), (209, 611), (217, 605), (222, 593)], 0.28),
                     False, stroke=PAL["ink"], stroke_width=1.7),
        ]),
        GroupNode("LowerLip", [
            PathItem("LowerLipFill", llip_st, llip_crv, True,
                     fill=LinearGrad(238, 612, 238, 628, [Stop(0.0, PAL["lip_hi"]), Stop(0.55, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                     stroke=PAL["ink"], stroke_width=1.95),
            PathItem("LowerLipHighlight", llip_hi_st, llip_hi_crv, True, fill=PAL["lip_hi"], fill_opacity=0.82),
        ]),
        GroupNode("MouthLine", [
            PathItem("UpperMouthCrease", *smooth_open([(209, 611), (233, 611.5), (257, 613.5), (265, 618)], 0.26),
                     False, stroke=PAL["ink"], stroke_width=2.15),
            PathItem("ChinPoutTick1", *smooth_open([(244, 628), (254, 632.5), (258, 637)], 0.34),
                     False, stroke=PAL["ink"], stroke_width=1.75),
            PathItem("ChinPoutTick2", *smooth_open([(249, 641), (258, 643)], 0.28),
                     False, stroke=PAL["ink"], stroke_width=1.55),
        ]),
    ])

    # EM_smile_warm (happy, encouraging, gentle_correction) — Warm clearly upturned Newton smile!
    emsw_lip_st, emsw_lip_crv = smooth_closed([
        (214, 620), (242, 627), (268, 618), (259, 634), (242, 639), (224, 634)
    ], 0.36)
    emsw_hi_st, emsw_hi_crv = ellipse_curves(242, 631, 9.5, 3.2, -3)
    em_smile_warm = GroupNode("EM_smile_warm", [
        PathItem("EMSW_LowerLip", emsw_lip_st, emsw_lip_crv, True,
                 fill=LinearGrad(242, 620, 242, 639, [Stop(0.0, PAL["lip_hi"]), Stop(0.55, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=1.85),
        PathItem("EMSW_LipHi", emsw_hi_st, emsw_hi_crv, True, fill=PAL["lip_hi"], fill_opacity=0.84),
        PathItem("EMSW_Curve", *smooth_open([(198, 606), (218, 622), (242, 627), (266, 619), (284, 603)], 0.38),
                 False, stroke=PAL["ink"], stroke_width=2.5),
        PathItem("EMSW_DimpleL", *smooth_open([(194, 610), (201, 602)], 0.25), False, stroke=PAL["ink"], stroke_width=1.7),
        PathItem("EMSW_DimpleR", *smooth_open([(280, 600), (288, 608)], 0.25), False, stroke=PAL["ink"], stroke_width=1.7),
    ])

    # EM_smile_grin (excited, proud) — Joyful wide beaming open smile with bright upper teeth!
    emsg_cav_st, emsg_cav_crv = smooth_closed([
        (198, 606), (242, 614), (284, 604), (275, 632), (242, 644), (209, 632)
    ], 0.35)
    emsg_teeth_st, emsg_teeth_crv = smooth_closed([
        (202, 608), (242, 614), (280, 606), (273, 622), (242, 626), (210, 622)
    ], 0.28)
    emsg_tng_st, emsg_tng_crv = smooth_closed([
        (224, 634), (242, 628), (260, 634), (252, 642), (242, 644), (232, 642)
    ], 0.34)
    emsg_lip_st, emsg_lip_crv = smooth_closed([
        (220, 640), (242, 644), (264, 640), (254, 650), (242, 652), (230, 650)
    ], 0.34)
    em_smile_grin = GroupNode("EM_smile_grin", [
        PathItem("EMSG_Cavity", emsg_cav_st, emsg_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.2),
        PathItem("EMSG_Teeth", emsg_teeth_st, emsg_teeth_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=1.6),
        PathItem("EMSG_Tongue", emsg_tng_st, emsg_tng_crv, True, fill=PAL["tongue_base"], stroke=PAL["ink"], stroke_width=1.5),
        PathItem("EMSG_LowerLip", emsg_lip_st, emsg_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.75),
        PathItem("EMSG_Rim", emsg_cav_st, emsg_cav_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.3),
        PathItem("EMSG_DimpleL", *smooth_open([(193, 609), (200, 602)], 0.25), False, stroke=PAL["ink"], stroke_width=1.7),
        PathItem("EMSG_DimpleR", *smooth_open([(281, 600), (289, 607)], 0.25), False, stroke=PAL["ink"], stroke_width=1.7),
    ])

    # EM_open_aha (realization) — Delighted bright open "Aha!" smiling O-mouth!
    ema_cav_st, ema_cav_crv = smooth_closed([
        (214, 608), (241, 605), (268, 608), (268, 630), (254, 644), (241, 647), (228, 644), (214, 630)
    ], 0.36)
    ema_teeth_st, ema_teeth_crv = smooth_closed([
        (218, 608), (241, 606), (264, 608), (261, 617), (241, 619), (221, 617)
    ], 0.25)
    ema_tng_st, ema_tng_crv = smooth_closed([
        (226, 635), (241, 629), (256, 635), (251, 645), (241, 647), (231, 645)
    ], 0.34)
    ema_lip_st, ema_lip_crv = smooth_closed([
        (225, 644), (241, 647), (257, 644), (250, 654), (232, 654)
    ], 0.34)
    em_open_aha = GroupNode("EM_open_aha", [
        PathItem("EMA_Cavity", ema_cav_st, ema_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.2),
        PathItem("EMA_Teeth", ema_teeth_st, ema_teeth_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=1.6),
        PathItem("EMA_Tongue", ema_tng_st, ema_tng_crv, True, fill=PAL["tongue_base"], stroke=PAL["ink"], stroke_width=1.5),
        PathItem("EMA_LowerLip", ema_lip_st, ema_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.75),
        PathItem("EMA_Rim", ema_cav_st, ema_cav_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.25),
    ])

    # EM_surprised_o (surprised) — Crisp amazed rounded O mouth!
    ems_out_st, ems_out_crv = ellipse_curves(240, 626, 20, 24, -3)
    ems_cav_st, ems_cav_crv = ellipse_curves(240, 625, 14.5, 18.5, -3)
    ems_tng_st, ems_tng_crv = smooth_closed([
        (230, 636), (240, 632), (250, 636), (246, 642), (234, 642)
    ], 0.34)
    em_surprised_o = GroupNode("EM_surprised_o", [
        PathItem("EMSO_Lip", ems_out_st, ems_out_crv, True,
                 fill=LinearGrad(240, 602, 240, 650, [Stop(0.0, PAL["lip_hi"]), Stop(0.6, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=2.0),
        PathItem("EMSO_Cav", ems_cav_st, ems_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.0),
        PathItem("EMSO_Tng", ems_tng_st, ems_tng_crv, True, fill=PAL["tongue_base"], stroke=PAL["ink"], stroke_width=1.4),
        PathItem("EMSO_Rim", ems_cav_st, ems_cav_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.0),
    ])

    # EM_curious_smirk (curious, listening) — Friendly inquisitive slight asymmetric upward smirk!
    emc_lip_st, emc_lip_crv = smooth_closed([
        (222, 616), (242, 618), (260, 613), (254, 625), (241, 629), (228, 625)
    ], 0.34)
    em_curious_smirk = GroupNode("EM_curious_smirk", [
        *_philtrum("EMCS"),
        PathItem("EMCS_LowerLip", emc_lip_st, emc_lip_crv, True,
                 fill=LinearGrad(240, 614, 240, 629, [Stop(0.0, PAL["lip_hi"]), Stop(0.6, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=1.85),
        PathItem("EMCS_Line", *smooth_open([(210, 615), (234, 618), (258, 613), (272, 606)], 0.35),
                 False, stroke=PAL["ink"], stroke_width=2.25),
        PathItem("EMCS_DimpleR", *smooth_open([(270, 604), (275, 609)], 0.2), False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # EM_concerned (concerned, confused) — Empathetic soft downturned wavy frown
    emco_lip_st, emco_lip_crv = smooth_closed([
        (220, 619), (240, 614), (260, 620), (254, 628), (240, 626), (226, 628)
    ], 0.34)
    em_concerned = GroupNode("EM_concerned", [
        *_philtrum("EMCO"),
        PathItem("EMCO_LowerLip", emco_lip_st, emco_lip_crv, True,
                 fill=LinearGrad(240, 614, 240, 629, [Stop(0.0, PAL["lip_hi"]), Stop(1.0, PAL["lip_base"])]),
                 stroke=PAL["ink"], stroke_width=1.85),
        PathItem("EMCO_Line", *smooth_open([(206, 624), (224, 615), (242, 613), (259, 616), (272, 625)], 0.36),
                 False, stroke=PAL["ink"], stroke_width=2.25),
        *_chin_ticks("EMCO", dy=2.0),
    ])

    # EM_pensive (thinking, focused, skeptical) — Classic concentrated pursed lip
    emp_lip_st, emp_lip_crv = smooth_closed([
        (225, 613), (242, 612), (257, 614), (253, 622), (241, 625), (229, 621)
    ], 0.34)
    em_pensive = GroupNode("EM_pensive", [
        *_philtrum("EMP"),
        PathItem("EMP_LowerLip", emp_lip_st, emp_lip_crv, True,
                 fill=LinearGrad(240, 612, 240, 625, [Stop(0.0, PAL["lip_hi"]), Stop(0.6, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=1.9),
        PathItem("EMP_Line", *smooth_open([(213, 615), (236, 611.5), (258, 614), (266, 616)], 0.30),
                 False, stroke=PAL["ink"], stroke_width=2.2),
        *_chin_ticks("EMP", dy=0.5),
    ])

    v_neutral = GroupNode("V_neutral", [
        GroupNode(
            name="EmotionMouthSolo",
            is_solo=True,
            active_child="EM_neutral",
            children=[
                em_neutral, em_smile_warm, em_smile_grin, em_open_aha,
                em_surprised_o, em_curious_smirk, em_concerned, em_pensive,
            ],
        )
    ])

    # 1. M B P — Closed pressed horizontal lips
    mbp_lip_st, mbp_lip_crv = smooth_closed([
        (221, 614), (242, 614), (258, 615), (253, 623), (239, 626), (226, 623)
    ], 0.32)
    v_mbp = GroupNode("V_mbp", [
        PathItem("MBP_LowerLip", mbp_lip_st, mbp_lip_crv, True,
                 fill=LinearGrad(239, 614, 239, 626, [Stop(0.0, PAL["lip_hi"]), Stop(0.6, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=1.9),
        PathItem("MBP_Line", *smooth_open([(210, 615), (236, 613), (266, 616)], 0.25),
                 False, stroke=PAL["ink"], stroke_width=2.25),
        *_chin_ticks("MBP", dy=1.0),
    ])

    # 2. AA ("A") — Wide tall open mouth with upper teeth & rounded pink tongue
    aa_cav_st, aa_cav_crv = smooth_closed([
        (222, 606), (240, 603), (258, 607), (264, 626), (258, 648), (240, 656), (222, 648), (216, 626)
    ], 0.35)
    aa_teeth_st, aa_teeth_crv = smooth_closed([
        (223, 607), (240, 604), (257, 607), (255, 616), (240, 618), (225, 615)
    ], 0.25)
    aa_tng_st, aa_tng_crv = smooth_closed([
        (224, 642), (240, 633), (256, 642), (251, 652), (240, 655), (229, 652)
    ], 0.34)
    aa_lip_st, aa_lip_crv = smooth_closed([
        (226, 652), (240, 655), (254, 652), (248, 661), (232, 661)
    ], 0.32)
    v_aa = GroupNode("V_aa", [
        PathItem("AA_Cavity", aa_cav_st, aa_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.2),
        PathItem("AA_Teeth", aa_teeth_st, aa_teeth_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=1.6),
        PathItem("AA_Tongue", aa_tng_st, aa_tng_crv, True,
                 fill=LinearGrad(240, 633, 240, 655, [Stop(0.0, PAL["tongue_hi"]), Stop(1.0, PAL["tongue_base"])]),
                 stroke=PAL["ink"], stroke_width=1.6),
        PathItem("AA_LowerLip", aa_lip_st, aa_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.7),
        PathItem("AA_Rim", aa_cav_st, aa_cav_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.2),
    ])

    # 3. EE ("E EE") — Wide happy crescent opening with bright upper teeth
    ee_cav_st, ee_cav_crv = smooth_closed([
        (206, 612), (240, 615), (274, 611), (266, 632), (242, 642), (216, 632)
    ], 0.32)
    ee_teeth_st, ee_teeth_crv = smooth_closed([
        (209, 613), (240, 615), (271, 612), (265, 623), (240, 626), (215, 623)
    ], 0.25)
    ee_lip_st, ee_lip_crv = smooth_closed([
        (222, 637), (242, 642), (260, 637), (252, 647), (241, 649), (230, 646)
    ], 0.32)
    v_ee = GroupNode("V_ee", [
        PathItem("EE_Cavity", ee_cav_st, ee_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.1),
        PathItem("EE_Teeth", ee_teeth_st, ee_teeth_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=1.6),
        PathItem("EE_LowerLip", ee_lip_st, ee_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.7),
        PathItem("EE_Rim", ee_cav_st, ee_cav_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.15),
        PathItem("EE_CornerL", *smooth_open([(202, 611), (208, 613)], 0.2), False, stroke=PAL["ink"], stroke_width=1.7),
        PathItem("EE_CornerR", *smooth_open([(272, 612), (278, 609)], 0.2), False, stroke=PAL["ink"], stroke_width=1.7),
    ])

    # 4. OO ("O") — Rounded tall O-shape cavity with full lip rim & lower tongue
    oo_outer_st, oo_outer_crv = ellipse_curves(239, 628, 22, 26, -3)
    oo_cav_st, oo_cav_crv = ellipse_curves(239, 627, 16.5, 20.5, -3)
    oo_tng_st, oo_tng_crv = smooth_closed([
        (227, 638), (239, 633), (251, 638), (247, 646), (239, 648), (231, 646)
    ], 0.34)
    v_oo = GroupNode("V_oo", [
        PathItem("OO_LipOuter", oo_outer_st, oo_outer_crv, True,
                 fill=LinearGrad(239, 604, 239, 654, [Stop(0.0, PAL["lip_hi"]), Stop(0.6, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=2.0),
        PathItem("OO_Cavity", oo_cav_st, oo_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.0),
        PathItem("OO_Tongue", oo_tng_st, oo_tng_crv, True, fill=PAL["tongue_base"], stroke=PAL["ink"], stroke_width=1.5),
        PathItem("OO_Rim", oo_cav_st, oo_cav_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.0),
    ])

    # 5. UU ("U OO") — Compact puckered small O-ring lips
    uu_out_st, uu_out_crv = ellipse_curves(238, 622, 14.5, 16.5, -4)
    uu_cav_st, uu_cav_crv = ellipse_curves(238, 621.5, 7.5, 8.5, -4)
    uu_hi_st, uu_hi_crv = ellipse_curves(235, 631, 6.0, 2.8, -6)
    v_uu = GroupNode("V_uu", [
        *_philtrum("UU"),
        PathItem("UU_LipRing", uu_out_st, uu_out_crv, True,
                 fill=RadialGrad(236, 618, 17, [Stop(0.0, PAL["lip_hi"]), Stop(0.65, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=2.0),
        PathItem("UU_Cavity", uu_cav_st, uu_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=1.9),
        PathItem("UU_Hi", uu_hi_st, uu_hi_crv, True, fill=PAL["lip_hi"], fill_opacity=0.8),
    ])

    # 6. FV ("F V") — Upper teeth resting over lower lip
    fv_teeth_st, fv_teeth_crv = smooth_closed([
        (215, 612), (240, 611), (264, 613), (262, 621), (240, 622), (217, 620)
    ], 0.25)
    fv_lip_st, fv_lip_crv = smooth_closed([
        (220, 621), (240, 622), (259, 621), (252, 631), (239, 633), (226, 630)
    ], 0.32)
    v_fv = GroupNode("V_fv", [
        PathItem("FV_LowerLip", fv_lip_st, fv_lip_crv, True,
                 fill=LinearGrad(239, 621, 239, 633, [Stop(0.0, PAL["lip_hi"]), Stop(1.0, PAL["lip_base"])]),
                 stroke=PAL["ink"], stroke_width=1.9),
        PathItem("FV_Teeth", fv_teeth_st, fv_teeth_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=1.9),
        PathItem("FV_UpperArc", *smooth_open([(210, 617), (216, 612), (240, 611), (264, 613), (269, 618)], 0.28),
                 False, stroke=PAL["ink"], stroke_width=2.1),
    ])

    # 7. L — Medium open mouth with curved raised tongue behind upper teeth
    l_cav_st, l_cav_crv = smooth_closed([
        (214, 612), (240, 608), (266, 613), (268, 630), (255, 642), (240, 644), (224, 642), (212, 629)
    ], 0.34)
    l_teeth_st, l_teeth_crv = smooth_closed([
        (217, 611), (240, 608), (262, 611), (260, 618), (240, 619), (219, 618)
    ], 0.24)
    l_tng_st, l_tng_crv = smooth_closed([
        (222, 639), (228, 622), (240, 617), (252, 622), (258, 639), (240, 643)
    ], 0.34)
    l_lip_st, l_lip_crv = smooth_closed([
        (225, 642), (240, 644), (255, 642), (248, 651), (232, 651)
    ], 0.32)
    v_l = GroupNode("V_l", [
        PathItem("L_Cavity", l_cav_st, l_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.1),
        PathItem("L_Teeth", l_teeth_st, l_teeth_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=1.6),
        PathItem("L_Tongue", l_tng_st, l_tng_crv, True,
                 fill=LinearGrad(240, 617, 240, 643, [Stop(0.0, PAL["tongue_hi"]), Stop(1.0, PAL["tongue_base"])]),
                 stroke=PAL["ink"], stroke_width=1.7),
        PathItem("L_LowerLip", l_lip_st, l_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.7),
        PathItem("L_Rim", l_cav_st, l_cav_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.1),
    ])

    # 8. TH — Tongue tip gently peeking out between upper teeth and lower lip
    th_cav_st, th_cav_crv = smooth_closed([
        (213, 612), (240, 610), (267, 612), (265, 628), (240, 634), (215, 628)
    ], 0.32)
    th_teeth_st, th_teeth_crv = smooth_closed([
        (216, 612), (240, 610), (264, 612), (261, 620), (240, 621), (219, 620)
    ], 0.25)
    th_tng_st, th_tng_crv = smooth_closed([
        (225, 620), (255, 620), (252, 634), (240, 639), (228, 634)
    ], 0.32)
    th_lip_st, th_lip_crv = smooth_closed([
        (227, 636), (240, 639), (253, 636), (247, 645), (233, 645)
    ], 0.32)
    v_th = GroupNode("V_th", [
        PathItem("TH_Cavity", th_cav_st, th_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.0),
        PathItem("TH_LowerLip", th_lip_st, th_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.7),
        PathItem("TH_Teeth", th_teeth_st, th_teeth_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=1.6),
        PathItem("TH_Tongue", th_tng_st, th_tng_crv, True,
                 fill=LinearGrad(240, 620, 240, 639, [Stop(0.0, PAL["tongue_hi"]), Stop(1.0, PAL["tongue_base"])]),
                 stroke=PAL["ink"], stroke_width=1.8),
        PathItem("TH_TongueCrease", *smooth_open([(240, 622), (240, 632)], 0.2), False, stroke=PAL["ink"], stroke_width=1.3),
    ])

    # 9. SZ ("S Z") — Compact clenched teeth oval bar
    sz_bar_st, sz_bar_crv = smooth_closed([
        (212, 615), (240, 611), (268, 615), (267, 626), (240, 630), (213, 626)
    ], 0.30)
    sz_lip_st, sz_lip_crv = smooth_closed([
        (223, 628), (240, 630), (257, 628), (249, 637), (231, 637)
    ], 0.32)
    v_sz = GroupNode("V_sz", [
        PathItem("SZ_LowerLip", sz_lip_st, sz_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.8),
        PathItem("SZ_Teeth", sz_bar_st, sz_bar_crv, True, fill=PAL["teeth"], stroke=PAL["ink"], stroke_width=2.1),
        PathItem("SZ_MidLine", *smooth_open([(214, 621), (240, 621.5), (266, 621)], 0.25), False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    # 10. SMILE — Warm, clearly curved upward Newton smile (distinct and joyful even at 256px!)
    sm_lip_st, sm_lip_crv = smooth_closed([
        (214, 620), (242, 627), (268, 618), (259, 635), (242, 640), (224, 635)
    ], 0.36)
    sm_hi_st, sm_hi_crv = ellipse_curves(242, 631, 9.5, 3.2, -3)
    v_smile = GroupNode("V_smile", [
        PathItem("Smile_LowerLip", sm_lip_st, sm_lip_crv, True,
                 fill=LinearGrad(242, 620, 242, 640, [Stop(0.0, PAL["lip_hi"]), Stop(0.55, PAL["lip_base"]), Stop(1.0, PAL["lip_sh"])]),
                 stroke=PAL["ink"], stroke_width=1.85),
        PathItem("Smile_LipHi", sm_hi_st, sm_hi_crv, True, fill=PAL["lip_hi"], fill_opacity=0.84),
        PathItem("Smile_Curve", *smooth_open([(196, 605), (218, 622), (242, 627), (266, 619), (286, 602)], 0.38),
                 False, stroke=PAL["ink"], stroke_width=2.5),
        PathItem("Smile_DimpleL", *smooth_open([(192, 609), (199, 601)], 0.25), False, stroke=PAL["ink"], stroke_width=1.7),
        PathItem("Smile_DimpleR", *smooth_open([(282, 599), (290, 607)], 0.25), False, stroke=PAL["ink"], stroke_width=1.7),
    ])

    # 11. SPEAK_SLIGHT ("Speaking") — Compact conversational open mouth with tongue peek
    sp_cav_st, sp_cav_crv = smooth_closed([
        (220, 613), (240, 611), (260, 613), (255, 627), (240, 632), (225, 627)
    ], 0.32)
    sp_tng_st, sp_tng_crv = smooth_closed([
        (227, 623), (240, 619), (253, 623), (248, 630), (240, 632), (232, 630)
    ], 0.32)
    sp_lip_st, sp_lip_crv = smooth_closed([
        (227, 630), (240, 632), (253, 630), (247, 638), (233, 638)
    ], 0.32)
    v_speak = GroupNode("V_speak_slight", [
        PathItem("Speak_Cavity", sp_cav_st, sp_cav_crv, True, fill=PAL["mouth_cavity"], stroke=PAL["ink"], stroke_width=2.0),
        PathItem("Speak_Tongue", sp_tng_st, sp_tng_crv, True, fill=PAL["tongue_base"], stroke=PAL["ink"], stroke_width=1.5),
        PathItem("Speak_LowerLip", sp_lip_st, sp_lip_crv, True, fill=PAL["lip_base"], stroke=PAL["ink"], stroke_width=1.7),
        PathItem("Speak_UpperLine", *smooth_open([(215, 614), (240, 611), (265, 614)], 0.28),
                 False, stroke=PAL["ink"], stroke_width=2.15),
    ])

    return GroupNode(
        name="MouthVisemeSolo",
        is_solo=True,
        active_child="V_neutral",
        pivot_ref=(238.0, 616.0),
        children=[
            v_neutral, v_mbp, v_aa, v_ee, v_oo, v_uu,
            v_fv, v_l, v_th, v_sz, v_smile, v_speak,
        ],
    )
