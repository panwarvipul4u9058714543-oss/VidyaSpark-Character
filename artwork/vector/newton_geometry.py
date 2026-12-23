#!/usr/bin/env python3
"""
Complete Modular Geometry & Non-Colliding Nested Pivot Hierarchy for Sir Isaac Newton.
100% locked to Approved Checkpoint 1 Round 3 visual identity at neutral defaults!
"""

from __future__ import annotations
from newton_core import (
    PAL, GroupNode, PathItem, LinearGrad, RadialGrad, Stop, FeatherSpec, ExtraFill,
    smooth_closed, smooth_open, ellipse_curves, make_baroque_roll, make_organic_curl_lobe, make_button
)
from newton_visemes import build_viseme_solo
from newton_hands import (
    build_left_hold_apple_hand, build_right_hold_apple_hand,
    build_left_hand_solo, build_right_hand_solo, build_optional_effects
)

def build_character() -> GroupNode:
    # =======================================================================
    # 1. GROUND SHADOW (stays anchored on ground plane during jump/celebrate)
    # =======================================================================
    gs_st, gs_crv = ellipse_curves(295, 972, 128, 26, 0)
    ground_shadow = GroupNode("GroundShadow", pivot_ref=(295.0, 972.0), children=[
        PathItem(
            name="GroundShadowEllipse",
            start=gs_st, curves=gs_crv, closed=True,
            fill=RadialGrad(295, 972, 128, [
                Stop(0.0, "#B8AFAF", 0.92), Stop(0.78, PAL["shadow"], 0.88), Stop(1.0, PAL["shadow"], 0.35),
            ]),
            feather=FeatherSpec(strength=5.5, inner=False),
        )
    ])

    # =======================================================================
    # 2. BODY ROOT (Legs, TorsoCoat, NeckAndCravat, Arms w/ Pivots & Solos, AppleProp)
    # =======================================================================
    # --- 2a. LegsAndShoes (with LeftHipPivot & RightHipPivot for walk/jump) ---
    lb_st, lb_crv = smooth_closed([(214, 848), (294, 848), (296, 886), (274, 906), (242, 907), (218, 895), (210, 870)], 0.35)
    ls_st, ls_crv = smooth_closed([(225, 892), (276, 892), (264, 924), (255, 956), (218, 954), (225, 922)], 0.28)
    ls_sh_st, ls_sh_crv = smooth_closed([(226, 896), (242, 896), (236, 926), (232, 950), (220, 950), (225, 922)], 0.28)
    lsh_sole_st, lsh_sole_crv = smooth_closed([(175, 962), (232, 965), (271, 955), (269, 974), (234, 976), (232, 970), (194, 973), (175, 968)], 0.18)
    lsh_up_st, lsh_up_crv = smooth_closed([
        (173, 960), (185, 948), (213, 941), (218, 928), (230, 929), (233, 946),
        (247, 951), (264, 945), (272, 952), (268, 963), (232, 966), (191, 967)
    ], 0.28)
    lsh_hi_st, lsh_hi_crv = ellipse_curves(206, 950, 15, 4.5, -14)

    left_leg_group = GroupNode("LeftHipPivot", pivot_ref=(252.0, 862.0), children=[
        GroupNode("LeftLeg", [
            PathItem("LeftStocking", ls_st, ls_crv, True,
                     fill=LinearGrad(220, 925, 272, 925, [Stop(0.0, PAL["white_sh"]), Stop(0.32, PAL["white_base"]), Stop(0.78, PAL["white_hi"]), Stop(1.0, PAL["white_sh"])]),
                     stroke=PAL["ink"], stroke_width=2.3),
            PathItem("LeftStockingFold", ls_sh_st, ls_sh_crv, True, fill=PAL["white_sh"], fill_opacity=0.62),
            PathItem("LeftBreeches", lb_st, lb_crv, True,
                     fill=LinearGrad(252, 855, 252, 908, [Stop(0.0, PAL["coat_deep"]), Stop(0.42, PAL["coat_base"]), Stop(1.0, PAL["coat_hi"])]),
                     extra_fills=[ExtraFill(PAL["coat_deep"], 0.28, FeatherSpec(5.0, 0, 4.0, inner=True))],
                     stroke=PAL["ink"], stroke_width=2.4),
        ]),
        GroupNode("LeftShoe", [
            PathItem("LeftShoeSole", lsh_sole_st, lsh_sole_crv, True,
                     fill=LinearGrad(220, 956, 220, 976, [Stop(0.0, PAL["sole_base"]), Stop(1.0, PAL["sole_sh"])]),
                     stroke=PAL["ink"], stroke_width=2.2),
            PathItem("LeftShoeUpper", lsh_up_st, lsh_up_crv, True,
                     fill=LinearGrad(205, 932, 232, 966, [Stop(0.0, PAL["shoe_hi"]), Stop(0.48, PAL["shoe_base"]), Stop(1.0, PAL["shoe_deep"])]),
                     stroke=PAL["ink"], stroke_width=2.3),
            PathItem("LeftShoeHi", lsh_hi_st, lsh_hi_crv, True, fill=PAL["shoe_hi"], fill_opacity=0.65),
        ]),
    ])

    rb_st, rb_crv = smooth_closed([(290, 848), (388, 848), (388, 886), (368, 908), (324, 910), (296, 900), (288, 875)], 0.35)
    rs_st, rs_crv = smooth_closed([(320, 896), (373, 896), (360, 928), (350, 958), (314, 956), (320, 925)], 0.28)
    rs_sh_st, rs_sh_crv = smooth_closed([(321, 900), (338, 900), (332, 930), (327, 954), (315, 954), (320, 925)], 0.28)
    rsh_sole_st, rsh_sole_crv = smooth_closed([(270, 968), (328, 970), (365, 961), (363, 979), (329, 981), (327, 974), (289, 978), (270, 973)], 0.18)
    rsh_up_st, rsh_up_crv = smooth_closed([
        (268, 966), (280, 953), (308, 945), (313, 932), (325, 933), (329, 950),
        (344, 956), (360, 950), (367, 958), (362, 969), (326, 972), (285, 973)
    ], 0.28)
    rsh_hi_st, rsh_hi_crv = ellipse_curves(300, 955, 15, 4.5, -14)

    right_leg_group = GroupNode("RightHipPivot", pivot_ref=(342.0, 865.0), children=[
        GroupNode("RightLeg", [
            PathItem("RightStocking", rs_st, rs_crv, True,
                     fill=LinearGrad(315, 928, 368, 928, [Stop(0.0, PAL["white_sh"]), Stop(0.32, PAL["white_base"]), Stop(0.78, PAL["white_hi"]), Stop(1.0, PAL["white_sh"])]),
                     stroke=PAL["ink"], stroke_width=2.3),
            PathItem("RightStockingFold", rs_sh_st, rs_sh_crv, True, fill=PAL["white_sh"], fill_opacity=0.62),
            PathItem("RightBreeches", rb_st, rb_crv, True,
                     fill=LinearGrad(338, 855, 338, 910, [Stop(0.0, PAL["coat_deep"]), Stop(0.42, PAL["coat_base"]), Stop(1.0, PAL["coat_hi"])]),
                     extra_fills=[ExtraFill(PAL["coat_deep"], 0.28, FeatherSpec(5.0, 0, 4.0, inner=True))],
                     stroke=PAL["ink"], stroke_width=2.4),
        ]),
        GroupNode("RightShoe", [
            PathItem("RightShoeSole", rsh_sole_st, rsh_sole_crv, True,
                     fill=LinearGrad(318, 960, 318, 981, [Stop(0.0, PAL["sole_base"]), Stop(1.0, PAL["sole_sh"])]),
                     stroke=PAL["ink"], stroke_width=2.2),
            PathItem("RightShoeUpper", rsh_up_st, rsh_up_crv, True,
                     fill=LinearGrad(300, 935, 326, 972, [Stop(0.0, PAL["shoe_hi"]), Stop(0.48, PAL["shoe_base"]), Stop(1.0, PAL["shoe_deep"])]),
                     stroke=PAL["ink"], stroke_width=2.3),
            PathItem("RightShoeHi", rsh_hi_st, rsh_hi_crv, True, fill=PAL["shoe_hi"], fill_opacity=0.65),
        ]),
    ])
    legs_and_shoes = GroupNode("LegsAndShoes", [left_leg_group, right_leg_group])

    # --- 2b. TorsoCoat ---
    cb_st, cb_crv = smooth_closed([(195, 818), (415, 818), (415, 868), (300, 880), (195, 864)], 0.28)
    coat_back = GroupNode("CoatBack", [PathItem("CoatBackLining", cb_st, cb_crv, True, fill=PAL["coat_deep"])])

    lpanel_st, lpanel_crv = smooth_closed([
        (140, 695), (255, 692), (262, 854), (241, 878), (192, 870), (146, 852), (118, 834), (132, 784)
    ], 0.25)
    rpanel_st, rpanel_crv = smooth_closed([
        (242, 702), (350, 682), (425, 646), (455, 708), (484, 782), (504, 845),
        (444, 875), (365, 891), (290, 888), (252, 868), (241, 832), (241, 765)
    ], 0.28)
    torso_base = GroupNode("TorsoBase", [
        PathItem("CoatLeftPanel", lpanel_st, lpanel_crv, True,
                 fill=LinearGrad(145, 720, 245, 875, [Stop(0.0, PAL["coat_sh"]), Stop(0.42, PAL["coat_base"]), Stop(1.0, PAL["coat_sh"])]),
                 stroke=PAL["ink"], stroke_width=2.5),
        PathItem("CoatRightPanel", rpanel_st, rpanel_crv, True,
                 fill=LinearGrad(385, 685, 340, 892, [Stop(0.0, PAL["coat_hi"]), Stop(0.48, PAL["coat_base"]), Stop(0.92, PAL["coat_sh"]), Stop(1.0, PAL["coat_sh"])]),
                 extra_fills=[ExtraFill(PAL["coat_deep"], 0.20, FeatherSpec(8.0, 4.0, -5.0, inner=True))],
                 stroke=PAL["ink"], stroke_width=2.5),
    ])

    cs1_st, cs1_crv = smooth_closed([(244, 782), (332, 774), (355, 814), (315, 832), (246, 822)], 0.35)
    coat_shading = GroupNode("CoatShading", [
        PathItem("CoatUnderSleeveShadow", cs1_st, cs1_crv, True, fill=PAL["coat_deep"], fill_opacity=0.28, feather=FeatherSpec(6.0, inner=False)),
        PathItem("CoatFoldArmpit1", *smooth_open([(334, 738), (344, 725), (355, 718)], 0.35), False, stroke=PAL["ink"], stroke_width=1.8),
        PathItem("CoatFoldArmpit2", *smooth_open([(334, 748), (344, 756), (350, 764)], 0.35), False, stroke=PAL["ink"], stroke_width=1.7),
        PathItem("CoatFoldCrease", *smooth_open([(332, 810), (362, 795), (392, 772)], 0.35), False, stroke=PAL["ink"], stroke_width=2.0),
    ])

    lpk_sh_st, lpk_sh_crv = smooth_closed([(132, 798), (190, 804), (186, 821), (150, 823), (129, 814)], 0.25)
    lpk_st, lpk_crv = smooth_closed([(134, 792), (189, 799), (187, 814), (160, 815), (149, 821), (140, 814), (130, 808)], 0.22)
    rpk_sh_st, rpk_sh_crv = smooth_closed([(340, 816), (422, 812), (418, 836), (378, 851), (344, 836)], 0.25)
    rpk_st, rpk_crv = smooth_closed([(341, 810), (421, 806), (422, 822), (402, 833), (384, 835), (378, 845), (368, 836), (345, 828)], 0.22)
    pocket_flaps = GroupNode("PocketFlaps", [
        PathItem("LeftPocketShadow", lpk_sh_st, lpk_sh_crv, True, fill=PAL["coat_deep"], fill_opacity=0.50),
        PathItem("LeftPocketFlap", lpk_st, lpk_crv, True,
                 fill=LinearGrad(155, 792, 155, 820, [Stop(0.0, PAL["coat_hi"]), Stop(1.0, PAL["coat_base"])]),
                 stroke=PAL["ink"], stroke_width=2.1),
        PathItem("RightPocketShadow", rpk_sh_st, rpk_sh_crv, True, fill=PAL["coat_deep"], fill_opacity=0.50),
        PathItem("RightPocketFlap", rpk_st, rpk_crv, True,
                 fill=LinearGrad(380, 806, 380, 845, [Stop(0.0, PAL["coat_hi"]), Stop(1.0, PAL["coat_base"])]),
                 stroke=PAL["ink"], stroke_width=2.1),
    ])

    front_button = GroupNode("FrontButton", [
        *make_button("CoatFrontButton", 254, 839, 8.4, 9.2, -10),
        PathItem("CoatButtonhole", *smooth_open([(264, 841), (273, 842)], 0.2), False, stroke=PAL["ink"], stroke_width=1.8),
    ])
    torso_coat = GroupNode("TorsoCoat", [coat_back, torso_base, coat_shading, pocket_flaps, front_button])

    # --- 2c. NeckAndCravat ---
    nk_st, nk_crv = smooth_closed([(248, 662), (372, 658), (375, 712), (245, 715)], 0.25)
    neck_node = GroupNode("Neck", [
        PathItem("NeckCylinder", nk_st, nk_crv, True,
                 fill=LinearGrad(310, 660, 310, 715, [Stop(0.0, PAL["skin_deep"]), Stop(1.0, PAL["skin_mid"])]),
                 stroke=PAL["ink"], stroke_width=2.0)
    ])

    cband_st, cband_crv = smooth_closed([(235, 692), (315, 692), (412, 660), (402, 682), (366, 706), (312, 718), (242, 718)], 0.30)
    cjabot_back_st, cjabot_back_crv = smooth_closed([(225, 725), (275, 725), (276, 795), (248, 808), (206, 807), (198, 792), (208, 772)], 0.30)
    cjabot_mid_st, cjabot_mid_crv = smooth_closed([(232, 722), (268, 724), (266, 782), (236, 794), (195, 790), (188, 778), (212, 750)], 0.30)
    cknot_st, cknot_crv = smooth_closed([(238, 696), (290, 695), (294, 728), (272, 735), (240, 728)], 0.28)
    cravat_node = GroupNode("Cravat", [
        PathItem("CravatNeckband", cband_st, cband_crv, True,
                 fill=LinearGrad(315, 665, 315, 720, [Stop(0.0, PAL["white_sh"]), Stop(0.45, PAL["white_base"]), Stop(1.0, PAL["white_hi"])]),
                 stroke=PAL["ink"], stroke_width=2.3),
        PathItem("CravatJabotBack", cjabot_back_st, cjabot_back_crv, True,
                 fill=LinearGrad(235, 730, 235, 808, [Stop(0.0, PAL["white_sh"]), Stop(0.65, PAL["white_base"]), Stop(1.0, PAL["white_sh"])]),
                 stroke=PAL["ink"], stroke_width=2.2),
        PathItem("CravatJabotFront", cjabot_mid_st, cjabot_mid_crv, True,
                 fill=LinearGrad(215, 725, 250, 792, [Stop(0.0, PAL["white_hi"]), Stop(0.62, PAL["white_base"]), Stop(1.0, PAL["white_sh"])]),
                 stroke=PAL["ink"], stroke_width=2.2),
        PathItem("CravatKnot", cknot_st, cknot_crv, True,
                 fill=LinearGrad(240, 712, 292, 712, [Stop(0.0, PAL["white_sh"]), Stop(0.5, PAL["white_hi"]), Stop(1.0, PAL["white_sh"])]),
                 stroke=PAL["ink"], stroke_width=2.2),
        PathItem("CravatKnotLine1", *smooth_open([(254, 700), (255, 724)], 0.3), False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("CravatKnotLine2", *smooth_open([(272, 699), (270, 726)], 0.3), False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("CravatBandFold1", *smooth_open([(296, 706), (314, 705)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
        PathItem("CravatBandFold2", *smooth_open([(295, 713), (312, 713)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
        PathItem("CravatJabotFold1", *smooth_open([(238, 735), (222, 765), (214, 786)], 0.35), False, stroke=PAL["ink"], stroke_width=1.6),
        PathItem("CravatJabotFold2", *smooth_open([(252, 738), (246, 772), (240, 796)], 0.35), False, stroke=PAL["ink"], stroke_width=1.6),
    ])
    neck_and_cravat = GroupNode("NeckAndCravat", [neck_node, cravat_node])

    # --- 2d. LeftArmGroup (Solo Mode A: Locked Round 3 HoldApple | Mode B: Articulated GestureArm) ---
    lua_st, lua_crv = smooth_closed([(134, 694), (156, 715), (140, 760), (105, 764), (84, 745), (96, 714)], 0.35)
    lfa_st, lfa_crv = smooth_closed([(84, 744), (118, 742), (170, 765), (152, 796), (118, 804), (88, 784)], 0.34)
    lcuff_st, lcuff_crv = smooth_closed([
        (112, 724), (132, 725), (152, 738), (175, 756), (172, 772), (155, 776),
        (148, 785), (132, 788), (122, 778), (108, 774), (102, 758), (97, 744), (104, 730)
    ], 0.34)

    # Articulated Gesture Left Arm (Shoulder (140, 728) -> Elbow (80, 728) -> Wrist (10, 728))
    lgua_st, lgua_crv = smooth_closed([
        (158, 716), (158, 742), (136, 754), (96, 751), (72, 746),
        (60, 736), (60, 720), (72, 710), (98, 705), (138, 704)
    ], 0.34)
    lgfa_st, lgfa_crv = smooth_closed([
        (92, 714), (92, 742), (76, 748), (44, 753), (22, 758),
        (18, 742), (18, 714), (22, 698), (44, 703), (76, 708)
    ], 0.30)
    lgcuff_st, lgcuff_crv = smooth_closed([
        (26, 700), (30, 728), (26, 756), (14, 754), (4, 744),
        (0, 728), (4, 712), (14, 702)
    ], 0.34)

    la_hold_apple = GroupNode("LA_HoldApple", [
        GroupNode("LeftShoulderPivot", pivot_ref=(134.0, 712.0), children=[
            GroupNode("LeftUpperArm", [
                PathItem("LeftUpperSleeve", lua_st, lua_crv, True,
                         fill=LinearGrad(92, 710, 145, 755, [Stop(0.0, PAL["coat_hi"]), Stop(0.65, PAL["coat_base"]), Stop(1.0, PAL["coat_sh"])]),
                         stroke=PAL["ink"], stroke_width=2.4)
            ]),
            GroupNode("LeftElbowPivot", pivot_ref=(104.0, 760.0), children=[
                GroupNode("LeftForearm", [
                    PathItem("LeftForearmSleeve", lfa_st, lfa_crv, True,
                             fill=LinearGrad(95, 748, 130, 804, [Stop(0.0, PAL["coat_base"]), Stop(0.75, PAL["coat_sh"]), Stop(1.0, PAL["coat_deep"])]),
                             stroke=PAL["ink"], stroke_width=2.4),
                    *make_button("LeftCuffBtn1", 98, 772, 5.4, 5.8, 28),
                    *make_button("LeftCuffBtn2", 120, 791, 5.8, 4.8, 14),
                ]),
                GroupNode("LeftCuff", [
                    PathItem("LeftCuffRuffle", lcuff_st, lcuff_crv, True,
                             fill=LinearGrad(115, 730, 155, 785, [Stop(0.0, PAL["white_hi"]), Stop(0.65, PAL["white_base"]), Stop(1.0, PAL["white_sh"])]),
                             stroke=PAL["ink"], stroke_width=2.2),
                    PathItem("LeftCuffFold1", *smooth_open([(112, 756), (124, 768)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                    PathItem("LeftCuffFold2", *smooth_open([(144, 768), (150, 777)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                ]),
                GroupNode("LeftWristPivot", pivot_ref=(136.0, 756.0), children=[
                    GroupNode("LeftHand", [build_left_hold_apple_hand()]),
                ]),
            ]),
        ]),
    ])

    la_gesture_arm = GroupNode("LA_GestureArm", [
        GroupNode("LeftGestShoulder", pivot_ref=(140.0, 728.0), children=[
            PathItem("LeftGestUpperSleeve", lgua_st, lgua_crv, True,
                     fill=LinearGrad(110, 704, 110, 754, [Stop(0.0, PAL["coat_hi"]), Stop(0.55, PAL["coat_base"]), Stop(1.0, PAL["coat_sh"])]),
                     extra_fills=[ExtraFill(PAL["coat_deep"], 0.20, FeatherSpec(4.5, 0.0, -3.0, inner=True))],
                     stroke=PAL["ink"], stroke_width=2.4),
            GroupNode("LeftGestElbow", pivot_ref=(80.0, 728.0), children=[
                PathItem("LeftGestForearmSleeve", lgfa_st, lgfa_crv, True,
                         fill=LinearGrad(54, 700, 54, 756, [Stop(0.0, PAL["coat_hi"]), Stop(0.58, PAL["coat_base"]), Stop(1.0, PAL["coat_deep"])]),
                         stroke=PAL["ink"], stroke_width=2.4),
                PathItem("LeftGestCuffSeam", *smooth_open([(46, 704), (48, 728), (46, 752)], 0.3), False, stroke=PAL["ink"], stroke_width=1.8),
                *make_button("LeftGestBtn1", 34, 718, 5.2, 5.4, 0),
                *make_button("LeftGestBtn2", 34, 738, 5.2, 5.4, 0),
                PathItem("LeftGestCuffRuffle", lgcuff_st, lgcuff_crv, True,
                         fill=LinearGrad(15, 702, 15, 754, [Stop(0.0, PAL["white_hi"]), Stop(0.62, PAL["white_base"]), Stop(1.0, PAL["white_sh"])]),
                         stroke=PAL["ink"], stroke_width=2.2),
                PathItem("LeftGestCuffFold1", *smooth_open([(10, 718), (22, 720)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                PathItem("LeftGestCuffFold2", *smooth_open([(10, 738), (22, 736)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                GroupNode("LeftGestWrist", pivot_ref=(10.0, 728.0), children=[
                    build_left_hand_solo(10.0, 728.0, 1.38),
                ]),
            ]),
        ]),
    ])

    left_arm_group = GroupNode("LeftArmGroup", [
        GroupNode("LeftArmModeSolo", is_solo=True, active_child="LA_HoldApple", children=[
            la_hold_apple, la_gesture_arm
        ])
    ])

    # --- 2e. RightArmGroup (Solo Mode A: Locked Round 3 HoldApple | Mode B: Articulated GestureArm) ---
    rua_st, rua_crv = smooth_closed([(292, 718), (326, 712), (344, 748), (336, 798), (308, 816), (268, 818), (248, 804), (242, 765), (270, 728)], 0.34)
    rfa_sh_st, rfa_sh_crv = smooth_closed([(248, 784), (295, 792), (332, 778), (318, 812), (272, 816), (250, 804)], 0.34)
    rcuff_st, rcuff_crv = smooth_closed([
        (248, 714), (268, 716), (284, 726), (292, 742), (299, 762), (294, 776),
        (280, 791), (262, 792), (246, 782), (232, 774), (228, 756), (234, 732)
    ], 0.34)

    # Articulated Gesture Right Arm (Shoulder (378, 736) -> Elbow (444, 736) -> Wrist (528, 736))
    # Extra +20px reach clears Newton's cascading right Baroque wig tail crisply on point_right/shrug/encourage!
    rgua_st, rgua_crv = smooth_closed([
        (360, 724), (360, 750), (384, 762), (428, 759), (452, 754),
        (464, 744), (464, 728), (452, 718), (426, 713), (380, 712)
    ], 0.34)
    rgfa_st, rgfa_crv = smooth_closed([
        (432, 722), (432, 750), (452, 756), (492, 761), (516, 766),
        (520, 750), (520, 722), (516, 706), (492, 711), (452, 716)
    ], 0.30)
    rgcuff_st, rgcuff_crv = smooth_closed([
        (512, 708), (508, 736), (512, 764), (524, 762), (534, 752),
        (538, 736), (534, 720), (524, 710)
    ], 0.34)

    ra_hold_apple = GroupNode("RA_HoldApple", [
        GroupNode("RightShoulderPivot", pivot_ref=(324.0, 726.0), children=[
            GroupNode("RightUpperArm", [
                PathItem("RightSleeveBase", rua_st, rua_crv, True,
                         fill=LinearGrad(272, 718, 322, 818, [Stop(0.0, PAL["coat_hi"]), Stop(0.55, PAL["coat_base"]), Stop(1.0, PAL["coat_sh"])]),
                         extra_fills=[ExtraFill(PAL["coat_deep"], 0.22, FeatherSpec(6.0, 2.0, -4.0, inner=True))],
                         stroke=PAL["ink"], stroke_width=2.5),
                PathItem("RightSleeveUnderShadow", rfa_sh_st, rfa_sh_crv, True, fill=PAL["coat_deep"], fill_opacity=0.28),
            ]),
            GroupNode("RightElbowPivot", pivot_ref=(296.0, 774.0), children=[
                GroupNode("RightForearm", [
                    *make_button("RightCuffBtn1", 331, 768, 6.2, 7.2, 8),
                    *make_button("RightCuffBtn2", 328, 792, 6.2, 7.2, 12),
                    PathItem("RightCuffStitch1", *smooth_open([(338, 768), (344, 767)], 0.2), False, stroke=PAL["ink"], stroke_width=1.5),
                    PathItem("RightCuffStitch2", *smooth_open([(334, 792), (340, 792)], 0.2), False, stroke=PAL["ink"], stroke_width=1.5),
                ]),
                GroupNode("RightCuff", [
                    PathItem("RightCuffRuffle", rcuff_st, rcuff_crv, True,
                             fill=LinearGrad(242, 720, 286, 790, [Stop(0.0, PAL["white_hi"]), Stop(0.62, PAL["white_base"]), Stop(1.0, PAL["white_sh"])]),
                             stroke=PAL["ink"], stroke_width=2.2),
                    PathItem("RightCuffFold1", *smooth_open([(272, 738), (284, 744)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                    PathItem("RightCuffFold2", *smooth_open([(265, 764), (278, 774)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                    PathItem("RightCuffFold3", *smooth_open([(246, 760), (242, 772)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                ]),
                GroupNode("RightWristPivot", pivot_ref=(252.0, 738.0), children=[
                    GroupNode("RightHand", [build_right_hold_apple_hand()]),
                ]),
            ]),
        ]),
    ])

    ra_gesture_arm = GroupNode("RA_GestureArm", [
        GroupNode("RightGestShoulder", pivot_ref=(378.0, 736.0), children=[
            PathItem("RightGestUpperSleeve", rgua_st, rgua_crv, True,
                     fill=LinearGrad(408, 712, 408, 762, [Stop(0.0, PAL["coat_hi"]), Stop(0.55, PAL["coat_base"]), Stop(1.0, PAL["coat_sh"])]),
                     extra_fills=[ExtraFill(PAL["coat_deep"], 0.20, FeatherSpec(4.5, 0.0, -3.0, inner=True))],
                     stroke=PAL["ink"], stroke_width=2.4),
            GroupNode("RightGestElbow", pivot_ref=(444.0, 736.0), children=[
                PathItem("RightGestForearmSleeve", rgfa_st, rgfa_crv, True,
                         fill=LinearGrad(476, 708, 476, 764, [Stop(0.0, PAL["coat_hi"]), Stop(0.58, PAL["coat_base"]), Stop(1.0, PAL["coat_deep"])]),
                         stroke=PAL["ink"], stroke_width=2.4),
                PathItem("RightGestCuffSeam", *smooth_open([(492, 712), (490, 736), (492, 760)], 0.3), False, stroke=PAL["ink"], stroke_width=1.8),
                *make_button("RightGestBtn1", 504, 726, 5.2, 5.4, 0),
                *make_button("RightGestBtn2", 504, 746, 5.2, 5.4, 0),
                PathItem("RightGestCuffRuffle", rgcuff_st, rgcuff_crv, True,
                         fill=LinearGrad(523, 710, 523, 762, [Stop(0.0, PAL["white_hi"]), Stop(0.62, PAL["white_base"]), Stop(1.0, PAL["white_sh"])]),
                         stroke=PAL["ink"], stroke_width=2.2),
                PathItem("RightGestCuffFold1", *smooth_open([(516, 728), (528, 726)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                PathItem("RightGestCuffFold2", *smooth_open([(516, 744), (528, 746)], 0.3), False, stroke=PAL["ink"], stroke_width=1.5),
                GroupNode("RightGestWrist", pivot_ref=(528.0, 736.0), children=[
                    build_right_hand_solo(528.0, 736.0, 1.38),
                ]),
            ]),
        ]),
    ])

    right_arm_group = GroupNode("RightArmGroup", [
        GroupNode("RightArmModeSolo", is_solo=True, active_child="RA_HoldApple", children=[
            ra_hold_apple, ra_gesture_arm
        ])
    ])

    # --- 2f. AppleProp (inside ApplePropPivot so gestures can present/tuck/hide smoothly!) ---
    ap_st, ap_crv = smooth_closed([
        (173, 661), (193, 651), (212, 657),
        (214, 672), (223, 684), (229, 696), (239, 703),
        (241, 724), (228, 748), (200, 762), (167, 762),
        (139, 747), (127, 717), (130, 683), (149, 659)
    ], 0.31)
    ap_sh_st, ap_sh_crv = smooth_closed([
        (149, 665), (139, 696), (145, 732), (172, 751), (212, 750),
        (188, 761), (149, 751), (130, 720), (132, 685)
    ], 0.35)
    ap_hi_st, ap_hi_crv = ellipse_curves(190, 694, 30, 34, -10)
    ap_spec_st, ap_spec_crv = ellipse_curves(202, 681, 7.8, 9.8, -14)
    bite_st, bite_crv = smooth_closed([
        (211, 657), (223, 664), (233, 679), (240, 696), (239, 705),
        (228, 701), (222, 690), (214, 683), (212, 671), (206, 664)
    ], 0.22)
    stem_st, stem_crv = smooth_closed([
        (171, 668), (169, 655), (162, 643), (167, 638), (174, 641), (176, 655), (176, 668)
    ], 0.28)

    apple_prop_pivot = GroupNode("ApplePropPivot", pivot_ref=(184.0, 708.0), children=[
        GroupNode("AppleProp", [
            PathItem("AppleBody", ap_st, ap_crv, True,
                     fill=RadialGrad(196, 686, 82, [Stop(0.0, PAL["apple_hi"]), Stop(0.50, PAL["apple_base"]), Stop(0.88, PAL["apple_sh"]), Stop(1.0, PAL["apple_deep"])]),
                     extra_fills=[ExtraFill(PAL["apple_deep"], 0.20, FeatherSpec(5.5, 3.0, -4.0, inner=True))],
                     stroke=PAL["ink"], stroke_width=2.4),
            PathItem("AppleCrescentShadow", ap_sh_st, ap_sh_crv, True, fill=PAL["apple_sh"], fill_opacity=0.58),
            PathItem("AppleSoftGlow", ap_hi_st, ap_hi_crv, True, fill=PAL["apple_hi"], fill_opacity=0.45, feather=FeatherSpec(5.0, inner=False)),
            PathItem("AppleSpecularPill", ap_spec_st, ap_spec_crv, True, fill=PAL["apple_spec"], fill_opacity=0.96),
            PathItem("AppleBiteFlesh", bite_st, bite_crv, True,
                     fill=LinearGrad(210, 660, 238, 700, [Stop(0.0, "#FFFFFF"), Stop(0.65, PAL["bite_base"]), Stop(1.0, PAL["bite_sh"])]),
                     stroke=PAL["ink"], stroke_width=2.1),
            PathItem("AppleBiteRim", *smooth_open([(210, 662), (217, 674), (225, 688), (235, 699)], 0.3), False, stroke=PAL["bite_sh"], stroke_width=1.8),
            PathItem("AppleDimple", *smooth_open([(162, 667), (173, 671), (184, 666)], 0.35), False, stroke=PAL["ink"], stroke_width=2.0),
            PathItem("AppleStem", stem_st, stem_crv, True,
                     fill=LinearGrad(164, 640, 176, 666, [Stop(0.0, PAL["stem_hi"]), Stop(0.6, PAL["stem_base"]), Stop(1.0, "#2A1E0E")]),
                     stroke=PAL["ink"], stroke_width=2.1),
        ])
    ])

    body_root = GroupNode("BodyRoot", [
        legs_and_shoes, torso_coat, neck_and_cravat, left_arm_group, right_arm_group, apple_prop_pivot
    ])

    # =======================================================================
    # 3. HEAD ROOT (2.5D Parallax Layers + Clipped Eyes + 12 Visemes + 7 Wig Clusters)
    # =======================================================================

    # --- 3a. BackWigMass (counter-shifts -0.5x during 2.5D head yaw/pitch!) ---
    bw_inner_st, bw_inner_crv = smooth_closed([
        (118, 122), (295, 52), (485, 76), (566, 178), (598, 340), (592, 510),
        (552, 635), (430, 660), (150, 635), (102, 540), (92, 350), (96, 200)
    ], 0.35)
    back_wig_parallax = GroupNode("BackWigParallax", pivot_ref=(330.0, 380.0), children=[
        GroupNode("BackWigMass", [
            PathItem("BackWigOccludedBase", bw_inner_st, bw_inner_crv, True,
                     fill=LinearGrad(340, 60, 340, 700, [Stop(0.0, PAL["wig_base"]), Stop(0.6, PAL["wig_mid"]), Stop(1.0, PAL["wig_core"])])),
            *make_organic_curl_lobe(
                "BackWigLeftUpper",
                [(18, 186), (38, 144), (78, 136), (102, 168), (94, 224), (50, 248), (18, 230)],
                [(28, 185), (44, 154), (72, 150), (62, 172), (38, 198)],
                accent_arcs=[[(28, 195), (42, 172), (58, 160)], [(34, 210), (50, 188)]],
                stroke_w=2.15,
            ),
            *make_organic_curl_lobe(
                "BackWigLeftMidBump",
                [(8, 286), (20, 250), (48, 246), (62, 280), (54, 326), (24, 330), (8, 310)],
                [(18, 282), (30, 260), (44, 262), (36, 286)],
                spiral_cfg=(32, 294, 15, 2.5, 1.4, False, 150),
                stroke_w=2.15,
            ),
            *make_organic_curl_lobe(
                "BackWigRightTopWave1",
                [(466, 36), (518, 22), (566, 40), (586, 82), (562, 122), (502, 124), (460, 82)],
                [(488, 42), (532, 34), (564, 56), (554, 82), (504, 70)],
                accent_arcs=[[(496, 54), (532, 52), (554, 72)], [(514, 78), (546, 82), (556, 104)], [(482, 74), (512, 82)]],
                stroke_w=2.15,
            ),
            *make_organic_curl_lobe(
                "BackWigRightTopWave2",
                [(544, 76), (596, 76), (632, 108), (642, 154), (610, 188), (552, 170), (534, 120)],
                [(564, 88), (602, 92), (626, 118), (612, 146), (566, 128)],
                accent_arcs=[[(574, 102), (606, 112), (614, 140)], [(562, 128), (594, 142), (598, 166)]],
                stroke_w=2.15,
            ),
            *make_organic_curl_lobe(
                "BackWigRightUpperBridge",
                [(572, 148), (628, 152), (664, 188), (666, 238), (624, 266), (568, 230)],
                [(590, 162), (630, 168), (652, 198), (626, 218)],
                accent_arcs=[[(598, 180), (632, 192), (638, 222)], [(588, 204), (620, 220)]],
                stroke_w=2.15,
            ),
            *make_organic_curl_lobe(
                "BackWigRightSideWave1",
                [(584, 382), (644, 372), (676, 396), (674, 424), (686, 444), (664, 470), (598, 466), (572, 424)],
                [(606, 388), (648, 388), (668, 412), (652, 434), (614, 416)],
                accent_arcs=[[(622, 402), (652, 414), (660, 442)], [(638, 426), (652, 448)]],
                stroke_w=2.15,
            ),
            *make_organic_curl_lobe(
                "BackWigRightSideWave2",
                [(590, 456), (652, 458), (678, 480), (672, 504), (688, 526), (684, 550), (654, 568), (588, 554), (574, 500)],
                [(612, 470), (654, 474), (670, 498), (654, 524), (618, 506)],
                accent_arcs=[[(632, 482), (660, 496), (662, 520)], [(644, 524), (670, 534), (664, 552)]],
                stroke_w=2.15,
            ),
            *make_organic_curl_lobe(
                "BackWigRightSideWave3",
                [(568, 556), (628, 562), (646, 586), (632, 610), (608, 624), (624, 646), (608, 672), (566, 678), (546, 622)],
                [(584, 572), (622, 578), (630, 596), (608, 608)],
                accent_arcs=[[(596, 590), (620, 600), (614, 618)], [(586, 636), (608, 646), (600, 664)]],
                stroke_w=2.15,
            ),
        ])
    ])

    # --- 3b. WigInnerShadow ---
    wis_st, wis_crv = smooth_closed([
        (86, 305), (114, 192), (222, 140), (354, 156), (446, 244),
        (486, 396), (496, 535), (464, 620), (360, 640), (218, 632), (124, 596), (84, 482)
    ], 0.36)
    wig_inner_shadow = GroupNode("WigInnerShadow", [
        PathItem("WigFaceDepthHalo", wis_st, wis_crv, True,
                 fill=PAL["wig_deep"], fill_opacity=0.28,
                 feather=FeatherSpec(strength=8.0, offset_x=-2.5, offset_y=3.0, inner=False))
    ])

    # --- 3c. FaceBase (100% LOCKED Round 3 Balloon Cheeks + Subtle CheekBlushFX for Happy/Excited!) ---
    face_st, face_crv = smooth_closed([
        (262, 138), (362, 158), (434, 236), (470, 358),
        (486, 456), (492, 540), (480, 602), (446, 654),
        (402, 684), (354, 692),
        (322, 680),
        (298, 702), (260, 708), (218, 701),
        (164, 676), (118, 622), (98, 550), (92, 466),
        (82, 378), (88, 286), (120, 200), (180, 150)
    ], 0.36)
    fsh_left_st, fsh_left_crv = smooth_closed([
        (162, 165), (120, 224), (104, 326), (108, 458), (126, 566), (168, 652),
        (132, 634), (102, 558), (92, 462), (84, 378), (92, 276), (125, 196)
    ], 0.36)
    fsh_right_st, fsh_right_crv = smooth_closed([
        (370, 180), (432, 248), (464, 366), (484, 468), (492, 542), (478, 606),
        (444, 656), (398, 684), (350, 691), (322, 679), (296, 701), (256, 707), (218, 698),
        (264, 694), (308, 684), (326, 668), (366, 674), (414, 654), (452, 610),
        (468, 544), (462, 454), (442, 324), (402, 222)
    ], 0.36)
    fsh_jowl_deep_st, fsh_jowl_deep_crv = smooth_closed([
        (468, 578), (446, 646), (400, 682), (350, 690), (322, 679),
        (296, 701), (252, 706), (222, 698), (262, 698), (300, 690),
        (324, 672), (358, 680), (402, 668), (444, 630)
    ], 0.36)
    fsh_brow_st, fsh_brow_crv = smooth_closed([(168, 392), (258, 388), (250, 460), (204, 484), (176, 454)], 0.38)
    fsh_undernose_st, fsh_undernose_crv = smooth_closed([(164, 604), (242, 588), (262, 618), (235, 640), (180, 630)], 0.38)
    fsh_chin_under_st, fsh_chin_under_crv = smooth_closed([(322, 679), (356, 690), (336, 697), (306, 699)], 0.34)

    fhi_forehead_st, fhi_forehead_crv = smooth_closed([(297, 194), (309, 200), (311, 252), (304, 298), (293, 294), (294, 242)], 0.36)
    fhi_cheek_st, fhi_cheek_crv = smooth_closed([
        (392, 488), (405, 496), (404, 524), (390, 550), (362, 570),
        (350, 563), (368, 544), (382, 520), (383, 496)
    ], 0.38)
    fhi_cheek_dome_st, fhi_cheek_dome_crv = ellipse_curves(398, 562, 54, 64, -10)
    fhi_chin_st, fhi_chin_crv = ellipse_curves(272, 678, 28, 17, -6)
    fhi_chin_core_st, fhi_chin_core_crv = ellipse_curves(273, 676, 17, 10.5, -6)
    fhi_lcheek_st, fhi_lcheek_crv = ellipse_curves(132, 578, 22, 30, 12)
    fhi_forehead_soft_st, fhi_forehead_soft_crv = ellipse_curves(232, 242, 74, 58, -5)

    # Subtle warm coral cheek blush (opacity=0 at neutral, gently lifts on Happy/Excited/Proud!)
    blush_r_st, blush_r_crv = ellipse_curves(368, 556, 36, 22, -10)
    blush_l_st, blush_l_crv = ellipse_curves(134, 562, 22, 16, 10)
    cheek_blush = GroupNode("CheekBlushFX", opacity=0.0, children=[
        PathItem("BlushRight", blush_r_st, blush_r_crv, True, fill=PAL["nose_base"], fill_opacity=0.35, feather=FeatherSpec(14.0, inner=False)),
        PathItem("BlushLeft", blush_l_st, blush_l_crv, True, fill=PAL["nose_base"], fill_opacity=0.28, feather=FeatherSpec(12.0, inner=False)),
    ])

    face_base_parallax = GroupNode("FaceBaseParallax", pivot_ref=(282.0, 430.0), children=[
        GroupNode("FaceBase", [
            GroupNode("FaceSilhouette", [
                PathItem("FaceSkin", face_st, face_crv, True,
                         fill=RadialGrad(272, 365, 340, [Stop(0.0, PAL["skin_light"]), Stop(0.60, PAL["skin_base"]), Stop(0.88, PAL["skin_mid"]), Stop(1.0, PAL["skin_deep"])]),
                         extra_fills=[ExtraFill(PAL["skin_deep"], 0.20, FeatherSpec(12.0, 5.0, -6.0, inner=True))],
                         stroke=PAL["ink"], stroke_width=2.5),
            ]),
            GroupNode("FaceShading25D", [
                PathItem("FaceLeftRimShadow", fsh_left_st, fsh_left_crv, True, fill=PAL["skin_mid"], fill_opacity=0.46, feather=FeatherSpec(6.0, inner=False)),
                PathItem("FaceRightJawShadow", fsh_right_st, fsh_right_crv, True, fill=PAL["skin_mid"], fill_opacity=0.62, feather=FeatherSpec(9.0, inner=False)),
                PathItem("FaceJowlDeepRim", fsh_jowl_deep_st, fsh_jowl_deep_crv, True, fill=PAL["skin_deep"], fill_opacity=0.38, feather=FeatherSpec(7.0, inner=False)),
                PathItem("FaceGlabellaShadow", fsh_brow_st, fsh_brow_crv, True, fill=PAL["skin_deep"], fill_opacity=0.26, feather=FeatherSpec(8.0, inner=False)),
                PathItem("FaceUnderNoseShadow", fsh_undernose_st, fsh_undernose_crv, True, fill=PAL["skin_deep"], fill_opacity=0.20, feather=FeatherSpec(7.0, inner=False)),
                PathItem("FaceChinCleftShadow", fsh_chin_under_st, fsh_chin_under_crv, True, fill=PAL["skin_deep"], fill_opacity=0.40),
            ]),
            GroupNode("FaceHighlights", [
                PathItem("ForeheadSoftSheen", fhi_forehead_soft_st, fhi_forehead_soft_crv, True, fill=PAL["skin_hi"], fill_opacity=0.30, feather=FeatherSpec(14.0, inner=False)),
                PathItem("RightCheekBalloonGlow", fhi_cheek_dome_st, fhi_cheek_dome_crv, True, fill=PAL["skin_hi"], fill_opacity=0.34, feather=FeatherSpec(16.0, inner=False)),
                PathItem("LeftCheekBalloonGlow", fhi_lcheek_st, fhi_lcheek_crv, True, fill=PAL["skin_hi"], fill_opacity=0.24, feather=FeatherSpec(10.0, inner=False)),
                PathItem("ForeheadGlossPill", fhi_forehead_st, fhi_forehead_crv, True, fill=PAL["skin_hi"], fill_opacity=0.80),
                PathItem("RightCheekGloss", fhi_cheek_st, fhi_cheek_crv, True, fill=PAL["skin_hi"], fill_opacity=0.72, feather=FeatherSpec(2.5, inner=False)),
                PathItem("ChinGlossPill", fhi_chin_st, fhi_chin_crv, True, fill=PAL["skin_hi"], fill_opacity=0.68, feather=FeatherSpec(6.5, inner=False)),
                PathItem("ChinGlossCore", fhi_chin_core_st, fhi_chin_core_crv, True, fill="#FFE1C8", fill_opacity=0.28, feather=FeatherSpec(4.5, inner=False)),
            ]),
            cheek_blush,
            GroupNode("ChinCleft", [
                PathItem("DoubleChinLine", *smooth_open([(312, 691), (318, 685), (322, 680)], 0.34), False, stroke=PAL["ink"], stroke_width=1.8),
            ]),
        ])
    ])

    # --- 3d. LeftEye (Clipped + Non-Colliding Gaze, Open, Blink, Emotion, HappyArc!) ---
    le_ring_st, le_ring_crv = ellipse_curves(166, 478, 41, 56, -5)
    le_open_st, le_open_crv = ellipse_curves(168, 473, 30, 42.5, -4)
    le_sclera_st, le_sclera_crv = ellipse_curves(168, 473, 36, 49, -4)
    le_scl_sh_st, le_scl_sh_crv = smooth_closed([(126, 439), (208, 433), (208, 449), (126, 455)], 0.2)
    le_pup_st, le_pup_crv = ellipse_curves(186.5, 463.5, 9.6, 9.8, 0)
    le_cat_st, le_cat_crv = ellipse_curves(189.8, 460.2, 2.7, 2.7, 0)
    # Taller upper eyelid (extends up to y=360) so blinking all the way down never exposes top gap!
    le_ulid_st, le_ulid_crv = smooth_closed([(120, 355), (216, 353), (212, 438), (122, 447)], 0.06)
    le_ulash_st, le_ulash_crv = smooth_open([(122, 447), (168, 442.5), (212, 438)], 0.1)
    # Lower eyelid extends cleanly down to y=590 for squinting/happy cheek raise
    le_llid_st, le_llid_crv = smooth_closed([(122, 520), (212, 520), (212, 595), (122, 595)], 0.1)
    le_llash_st, le_llash_crv = smooth_open([(122, 520), (168, 519), (212, 520)], 0.1)
    # Happy/Proud closed eye cover + bold joyful "^" arc (opacity=0 at neutral!)
    le_hap_fill_st, le_hap_fill_crv = ellipse_curves(168, 473, 38, 52, -4)
    le_hap_arc_st, le_hap_arc_crv = smooth_open([(138, 492), (151, 464), (168, 454), (185, 464), (198, 490)], 0.36)

    left_eye = GroupNode("LeftEyePerspective", pivot_ref=(166.0, 478.0), children=[
        GroupNode("LeftEye", [
            PathItem("LeftOrbitalRing", le_ring_st, le_ring_crv, True,
                     fill=LinearGrad(158, 422, 172, 534, [Stop(0.0, PAL["mauve_sh"]), Stop(0.45, PAL["mauve_base"]), Stop(1.0, PAL["mauve_hi"])]),
                     stroke=PAL["ink"], stroke_width=2.3),
            GroupNode(
                "LeftEyeOpening",
                clip_shape=PathItem("LeftEyeClipPath", le_open_st, le_open_crv, True, is_clipper=True),
                children=[
                    PathItem("LeftSclera", le_sclera_st, le_sclera_crv, True,
                             fill=RadialGrad(174, 473, 49, [Stop(0.0, PAL["sclera"]), Stop(0.80, PAL["sclera"]), Stop(1.0, PAL["sclera_sh"])])),
                    PathItem("LeftScleraLidShadow", le_scl_sh_st, le_scl_sh_crv, True, fill="#C8CCD6", fill_opacity=0.38, feather=FeatherSpec(3.5, inner=False)),
                    GroupNode("LeftPupilEmotionPivot", pivot_ref=(186.5, 463.5), children=[
                        GroupNode("LeftPupilGazePivot", pivot_ref=(186.5, 463.5), children=[
                            GroupNode("LeftPupilGroup", [
                                PathItem("LeftPupil", le_pup_st, le_pup_crv, True, fill=PAL["pupil"]),
                                PathItem("LeftCatchlight", le_cat_st, le_cat_crv, True, fill="#FFFFFF"),
                            ]),
                        ]),
                    ]),
                    GroupNode("LeftUpperEyelidOpen", pivot_ref=(166.0, 478.0), children=[
                        GroupNode("LeftUpperEyelidBlink", pivot_ref=(168.0, 442.0), children=[
                            GroupNode("LeftUpperEyelidEmotion", pivot_ref=(168.0, 442.0), children=[
                                GroupNode("LeftUpperEyelid", [
                                    PathItem("LeftUpperEyelidSkin", le_ulid_st, le_ulid_crv, True,
                                             fill=LinearGrad(168, 405, 168, 447, [Stop(0.0, PAL["eyelid_sh"]), Stop(1.0, PAL["eyelid"])])),
                                    PathItem("LeftUpperEyelidLash", le_ulash_st, le_ulash_crv, False, stroke=PAL["ink"], stroke_width=2.3),
                                ]),
                            ]),
                        ]),
                    ]),
                    GroupNode("LeftLowerEyelidOpen", pivot_ref=(166.0, 478.0), children=[
                        GroupNode("LeftLowerEyelidEmotion", pivot_ref=(168.0, 520.0), children=[
                            GroupNode("LeftLowerEyelid", [
                                PathItem("LeftLowerEyelidSkin", le_llid_st, le_llid_crv, True, fill=PAL["eyelid"]),
                                PathItem("LeftLowerEyelidLash", le_llash_st, le_llash_crv, False, stroke=PAL["ink"], stroke_width=1.8),
                            ]),
                        ]),
                    ]),
                    GroupNode("LeftHappyEyeArc", opacity=0.0, children=[
                        PathItem("LeftHappyLidFill", le_hap_fill_st, le_hap_fill_crv, True,
                                 fill=LinearGrad(168, 425, 168, 520, [Stop(0.0, PAL["eyelid_sh"]), Stop(0.55, PAL["eyelid"]), Stop(1.0, PAL["skin_base"])])),
                        PathItem("LeftHappyArcStroke", le_hap_arc_st, le_hap_arc_crv, False, stroke=PAL["ink"], stroke_width=4.2),
                    ]),
                ]
            ),
            PathItem("LeftEyeOutline", le_open_st, le_open_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.2),
        ])
    ])

    # --- 3e. RightEye (Clipped + Identical Non-Colliding Layers!) ---
    re_ring_st, re_ring_crv = ellipse_curves(288, 474, 54.5, 64, -6)
    re_open_st, re_open_crv = ellipse_curves(287, 469, 42.5, 50, -5)
    re_sclera_st, re_sclera_crv = ellipse_curves(287, 469, 49, 57, -5)
    re_scl_sh_st, re_scl_sh_crv = smooth_closed([(236, 429), (338, 427), (338, 443), (236, 445)], 0.2)
    re_pup_st, re_pup_crv = ellipse_curves(308.5, 458.5, 10.4, 10.6, 0)
    re_cat_st, re_cat_crv = ellipse_curves(312.2, 455.0, 2.8, 2.8, 0)
    re_ulid_st, re_ulid_crv = smooth_closed([(230, 340), (346, 340), (342, 433), (234, 435)], 0.06)
    re_ulash_st, re_ulash_crv = smooth_open([(234, 435), (287, 434), (342, 433)], 0.1)
    re_llid_st, re_llid_crv = smooth_closed([(234, 524), (342, 524), (342, 605), (234, 605)], 0.1)
    re_llash_st, re_llash_crv = smooth_open([(234, 524), (287, 523), (342, 524)], 0.1)
    re_hap_fill_st, re_hap_fill_crv = ellipse_curves(287, 469, 51, 59, -5)
    re_hap_arc_st, re_hap_arc_crv = smooth_open([(249, 488), (266, 456), (288, 446), (310, 456), (326, 486)], 0.36)

    right_eye = GroupNode("RightEyePerspective", pivot_ref=(288.0, 474.0), children=[
        GroupNode("RightEye", [
            PathItem("RightOrbitalRing", re_ring_st, re_ring_crv, True,
                     fill=LinearGrad(282, 410, 294, 538, [Stop(0.0, PAL["mauve_sh"]), Stop(0.45, PAL["mauve_base"]), Stop(1.0, PAL["mauve_hi"])]),
                     stroke=PAL["ink"], stroke_width=2.3),
            GroupNode(
                "RightEyeOpening",
                clip_shape=PathItem("RightEyeClipPath", re_open_st, re_open_crv, True, is_clipper=True),
                children=[
                    PathItem("RightSclera", re_sclera_st, re_sclera_crv, True,
                             fill=RadialGrad(294, 469, 57, [Stop(0.0, PAL["sclera"]), Stop(0.80, PAL["sclera"]), Stop(1.0, PAL["sclera_sh"])])),
                    PathItem("RightScleraLidShadow", re_scl_sh_st, re_scl_sh_crv, True, fill="#C8CCD6", fill_opacity=0.38, feather=FeatherSpec(3.5, inner=False)),
                    GroupNode("RightPupilEmotionPivot", pivot_ref=(308.5, 458.5), children=[
                        GroupNode("RightPupilGazePivot", pivot_ref=(308.5, 458.5), children=[
                            GroupNode("RightPupilGroup", [
                                PathItem("RightPupil", re_pup_st, re_pup_crv, True, fill=PAL["pupil"]),
                                PathItem("RightCatchlight", re_cat_st, re_cat_crv, True, fill="#FFFFFF"),
                            ]),
                        ]),
                    ]),
                    GroupNode("RightUpperEyelidOpen", pivot_ref=(288.0, 474.0), children=[
                        GroupNode("RightUpperEyelidBlink", pivot_ref=(287.0, 434.0), children=[
                            GroupNode("RightUpperEyelidEmotion", pivot_ref=(287.0, 434.0), children=[
                                GroupNode("RightUpperEyelid", [
                                    PathItem("RightUpperEyelidSkin", re_ulid_st, re_ulid_crv, True,
                                             fill=LinearGrad(287, 395, 287, 435, [Stop(0.0, PAL["eyelid_sh"]), Stop(1.0, PAL["eyelid"])])),
                                    PathItem("RightUpperEyelidLash", re_ulash_st, re_ulash_crv, False, stroke=PAL["ink"], stroke_width=2.3),
                                ]),
                            ]),
                        ]),
                    ]),
                    GroupNode("RightLowerEyelidOpen", pivot_ref=(288.0, 474.0), children=[
                        GroupNode("RightLowerEyelidEmotion", pivot_ref=(287.0, 524.0), children=[
                            GroupNode("RightLowerEyelid", [
                                PathItem("RightLowerEyelidSkin", re_llid_st, re_llid_crv, True, fill=PAL["eyelid"]),
                                PathItem("RightLowerEyelidLash", re_llash_st, re_llash_crv, False, stroke=PAL["ink"], stroke_width=1.8),
                            ]),
                        ]),
                    ]),
                    GroupNode("RightHappyEyeArc", opacity=0.0, children=[
                        PathItem("RightHappyLidFill", re_hap_fill_st, re_hap_fill_crv, True,
                                 fill=LinearGrad(287, 420, 287, 522, [Stop(0.0, PAL["eyelid_sh"]), Stop(0.55, PAL["eyelid"]), Stop(1.0, PAL["skin_base"])])),
                        PathItem("RightHappyArcStroke", re_hap_arc_st, re_hap_arc_crv, False, stroke=PAL["ink"], stroke_width=4.2),
                    ]),
                ]
            ),
            PathItem("RightEyeOutline", re_open_st, re_open_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.2),
        ])
    ])

    # --- 3f. ForeheadWrinkle ---
    fw_pts = [(128, 368), (154, 370), (168, 356), (177, 342), (190, 338), (203, 344), (216, 356), (236, 355), (256, 350)]
    fw_sh_pts = [(x + 1, y + 3) for x, y in fw_pts]
    forehead_wrinkle = GroupNode("ForeheadWrinklePivot", pivot_ref=(192.0, 354.0), children=[
        GroupNode("ForeheadWrinkle", [
            PathItem("ForeheadWrinkleShade", *smooth_open(fw_sh_pts, 0.36), False, stroke=PAL["skin_mid"], stroke_width=3.6, stroke_opacity=0.45),
            PathItem("ForeheadWrinkleLine", *smooth_open(fw_pts, 0.36), False, stroke=PAL["ink"], stroke_width=2.1),
        ])
    ])

    # --- 3g. LeftEyebrow & RightEyebrow ---
    lbrow_st, lbrow_crv = smooth_closed([
        (108, 424), (118, 405), (138, 410), (158, 405), (174, 395),
        (182, 408), (176, 414), (171, 411), (167, 418), (143, 416), (122, 411)
    ], 0.20)
    left_eyebrow = GroupNode("LeftEyebrowPivot", pivot_ref=(148.0, 408.0), children=[
        GroupNode("LeftEyebrow", [
            PathItem("LeftBrowFill", lbrow_st, lbrow_crv, True,
                     fill=LinearGrad(145, 395, 145, 422, [Stop(0.0, PAL["brow_hi"]), Stop(1.0, PAL["brow"])]),
                     stroke=PAL["ink"], stroke_width=2.0),
            PathItem("LeftBrowInnerFurrow", *smooth_open([(169, 386), (176, 400), (192, 415)], 0.25), False, stroke=PAL["ink"], stroke_width=1.8),
            PathItem("LeftBrowFeatherTick", *smooth_open([(164, 406), (170, 415)], 0.2), False, stroke=PAL["ink"], stroke_width=1.4),
        ])
    ])

    rbrow_st, rbrow_crv = smooth_closed([
        (212, 396), (236, 398), (272, 388), (306, 375), (320, 379), (332, 395),
        (312, 385), (274, 399), (244, 409), (237, 405), (239, 413),
        (228, 409), (230, 417), (221, 412), (213, 405)
    ], 0.16)
    right_eyebrow = GroupNode("RightEyebrowPivot", pivot_ref=(268.0, 392.0), children=[
        GroupNode("RightEyebrow", [
            PathItem("RightBrowFill", rbrow_st, rbrow_crv, True,
                     fill=LinearGrad(270, 375, 270, 416, [Stop(0.0, PAL["brow_hi"]), Stop(1.0, PAL["brow"])]),
                     stroke=PAL["ink"], stroke_width=2.0),
            PathItem("RightBrowNotchTick1", *smooth_open([(210, 388), (213, 401)], 0.2), False, stroke=PAL["ink"], stroke_width=1.7),
            PathItem("RightBrowNotchTick2", *smooth_open([(221, 400), (225, 413)], 0.2), False, stroke=PAL["ink"], stroke_width=1.4),
        ])
    ])

    # --- 3h. Mouth (Non-colliding nested pivots: Perspective -> Emotion -> Smile -> Open -> SpeakBounce -> 12-Viseme Solo!) ---
    # Subtle smile corner lift accent (opacity=0 at smileIntensity=0, blends smoothly up at smileIntensity=1!)
    smile_corners = GroupNode("SmileCornerLift", opacity=0.0, children=[
        PathItem("SmileLiftL", *smooth_open([(206, 608), (215, 615), (224, 617)], 0.35), False, stroke=PAL["ink"], stroke_width=2.0),
        PathItem("SmileLiftR", *smooth_open([(254, 617), (266, 614), (276, 606)], 0.35), False, stroke=PAL["ink"], stroke_width=2.0),
        PathItem("SmileDimpleTickR", *smooth_open([(274, 603), (279, 609)], 0.2), False, stroke=PAL["ink"], stroke_width=1.5),
    ])

    mouth = GroupNode("MouthPerspective", pivot_ref=(238.0, 616.0), children=[
        GroupNode("MouthEmotionPivot", pivot_ref=(238.0, 616.0), children=[
            GroupNode("MouthSmilePivot", pivot_ref=(238.0, 616.0), children=[
                GroupNode("MouthOpenPivot", pivot_ref=(238.0, 616.0), children=[
                    GroupNode("MouthSpeakBouncePivot", pivot_ref=(238.0, 616.0), children=[
                        GroupNode("Mouth", [build_viseme_solo(), smile_corners]),
                    ]),
                ]),
            ]),
        ]),
    ])

    # --- 3i. Nose (Highest 2.5D Z-depth — 1.45x Parallax Multiplier!) ---
    nose_st, nose_crv = smooth_closed([
        (215, 450), (230, 460), (241, 496), (237, 537),
        (254, 543), (265, 557), (266, 574), (256, 586), (236, 591), (212, 594),
        (194, 609), (168, 621), (146, 618), (141, 599),
        (158, 568), (182, 524), (200, 474)
    ], 0.35)
    nsh_st, nsh_crv = smooth_closed([
        (146, 605), (170, 609), (206, 585), (242, 581), (262, 569),
        (257, 585), (236, 591), (212, 594), (192, 609), (166, 620), (146, 617)
    ], 0.34)
    nhi_bridge_st, nhi_bridge_crv = smooth_closed([
        (213, 464), (219, 467), (203, 520), (186, 562), (176, 568), (174, 558), (192, 512)
    ], 0.34)
    nhi_tip_st, nhi_tip_crv = ellipse_curves(164, 593, 12.2, 19.5, 34)
    nhi_wing_st, nhi_wing_crv = ellipse_curves(248, 558, 8.8, 11.4, -22)

    nose = GroupNode("NoseParallax", pivot_ref=(210.0, 535.0), children=[
        GroupNode("Nose", [
            GroupNode("NoseBase", [
                PathItem("NoseShape", nose_st, nose_crv, True,
                         fill=RadialGrad(198, 530, 108, [Stop(0.0, PAL["nose_light"]), Stop(0.58, PAL["nose_base"]), Stop(0.92, PAL["nose_sh"]), Stop(1.0, "#B84A3E")]),
                         extra_fills=[ExtraFill("#9E382D", 0.26, FeatherSpec(7.0, 3.0, -5.0, inner=True))]),
            ]),
            GroupNode("NoseShading", [
                PathItem("NoseUndersideShadow", nsh_st, nsh_crv, True, fill=PAL["nose_sh"], fill_opacity=0.64, feather=FeatherSpec(3.5, inner=False)),
            ]),
            GroupNode("NoseHighlight", [
                PathItem("NoseBridgeStreak", nhi_bridge_st, nhi_bridge_crv, True, fill=PAL["nose_hi"], fill_opacity=0.82),
                PathItem("NoseTipGloss", nhi_tip_st, nhi_tip_crv, True,
                         fill=RadialGrad(163, 591, 18, [Stop(0.0, PAL["nose_spec"]), Stop(0.75, PAL["nose_hi"]), Stop(1.0, PAL["nose_hi"], 0.15)])),
                PathItem("NoseWingGloss", nhi_wing_st, nhi_wing_crv, True, fill=PAL["nose_hi"], fill_opacity=0.76),
            ]),
            GroupNode("NoseOutline", [
                PathItem("NoseContour", nose_st, nose_crv, True, fill=None, stroke=PAL["ink"], stroke_width=2.45),
                PathItem("NoseNostrilFold", *smooth_open([(238, 537), (229, 539), (220, 543.5)], 0.34), False, stroke=PAL["ink"], stroke_width=2.25),
            ]),
        ])
    ])

    face_features_parallax = GroupNode("FaceFeaturesParallax", pivot_ref=(240.0, 480.0), children=[
        left_eye, right_eye, forehead_wrinkle, left_eyebrow, right_eyebrow, mouth, nose
    ])

    # --- 3j. FrontWig (5 Modular Separately-Riggable Front Wig Clusters w/ Parallax & Sway Pivots!) ---
    crown_base_st, crown_base_crv = smooth_closed([
        (114, 114), (144, 62), (196, 32), (250, 34), (298, 5), (358, 12),
        (404, 4), (456, 16), (506, 32), (512, 92), (458, 148), (368, 140),
        (312, 144), (242, 142), (178, 138), (124, 136)
    ], 0.34)
    crown_curls = GroupNode("CrownWigParallax", pivot_ref=(310.0, 95.0), children=[
        GroupNode("CrownCurls", [
            PathItem("CrownCohesiveMass", crown_base_st, crown_base_crv, True,
                     fill=LinearGrad(310, 10, 310, 168, [Stop(0.0, PAL["wig_light"]), Stop(0.55, PAL["wig_base"]), Stop(1.0, PAL["wig_mid"])]),
                     extra_fills=[ExtraFill(PAL["wig_deep"], 0.20, FeatherSpec(7.0, -3.0, -4.0, inner=True))],
                     stroke=PAL["ink"], stroke_width=2.25),
            *make_organic_curl_lobe(
                "CrownUR_Outer",
                [(416, 28), (466, 16), (502, 30), (508, 70), (488, 114), (438, 120), (404, 86)],
                [(434, 30), (474, 24), (496, 40), (492, 62), (454, 48)],
                spiral_cfg=(456, 64, 27, 4, 1.4, True, 20),
                accent_arcs=[[(440, 34), (476, 38), (488, 64)], [(466, 78), (490, 90), (482, 112)]],
                stroke_w=1.50,
            ),
            *make_organic_curl_lobe(
                "CrownUR_Inner",
                [(344, 18), (392, 6), (432, 22), (442, 68), (422, 114), (374, 120), (342, 84)],
                [(364, 20), (400, 16), (424, 38), (414, 66), (376, 46)],
                accent_arcs=[[(372, 24), (408, 36), (414, 72), (392, 98)], [(384, 52), (400, 68), (390, 88)]],
                stroke_w=1.50,
            ),
            *make_organic_curl_lobe(
                "CrownMidRightWave",
                [(358, 102), (420, 86), (472, 100), (480, 142), (444, 170), (382, 164), (348, 134)],
                [(380, 106), (430, 98), (462, 116), (448, 134), (400, 126)],
                accent_arcs=[[(398, 114), (436, 118), (448, 144)], [(416, 136), (432, 152)]],
                stroke_w=1.45,
            ),
            *make_organic_curl_lobe(
                "CrownCenterTop",
                [(242, 38), (294, 8), (350, 14), (382, 50), (382, 96), (342, 122), (274, 110), (242, 74)],
                [(266, 36), (314, 18), (356, 30), (364, 56), (322, 44), (282, 54)],
                spiral_cfg=(334, 58, 35, 4.5, 1.8, True, -35),
                accent_arcs=[[(262, 46), (276, 26), (298, 16)], [(274, 62), (284, 40)]],
                stroke_w=1.55,
            ),
            *make_organic_curl_lobe(
                "CrownForeheadMid",
                [(282, 104), (336, 94), (372, 112), (366, 148), (328, 162), (286, 150), (274, 128)],
                [(298, 106), (340, 102), (358, 120), (338, 132), (304, 124)],
                spiral_cfg=(326, 128, 22, 3.5, 1.35, False, 190),
                stroke_w=1.50,
            ),
            *make_organic_curl_lobe(
                "CrownUL",
                [(136, 68), (186, 36), (242, 38), (264, 74), (254, 124), (194, 144), (138, 128), (126, 96)],
                [(156, 68), (198, 46), (238, 52), (242, 76), (202, 72), (168, 86)],
                spiral_cfg=(178, 100, 30, 4.0, 1.6, False, 140),
                stroke_w=1.55,
            ),
            *make_organic_curl_lobe(
                "CrownForeheadLeft",
                [(190, 102), (232, 84), (278, 94), (288, 126), (264, 154), (218, 156), (186, 132)],
                [(206, 102), (242, 94), (270, 106), (262, 120), (226, 114)],
                spiral_cfg=(238, 122, 29, 3.8, 1.9, True, -15),
                stroke_w=1.55,
            ),
        ])
    ])

    l_base_st, l_base_crv = smooth_closed([
        (60, 112), (104, 86), (148, 102), (154, 156), (122, 222), (102, 282),
        (98, 354), (96, 444), (88, 496), (48, 502), (14, 474), (16, 412),
        (20, 344), (22, 266), (22, 206), (46, 154)
    ], 0.34)
    left_upper_rolls = GroupNode("LeftUpperWigParallax", pivot_ref=(75.0, 290.0), children=[
        GroupNode("LeftUpperRolls", [
            PathItem("LeftSideCohesiveMass", l_base_st, l_base_crv, True,
                     fill=LinearGrad(62, 95, 76, 498, [Stop(0.0, PAL["wig_light"]), Stop(0.55, PAL["wig_base"]), Stop(1.0, PAL["wig_mid"])]),
                     extra_fills=[ExtraFill(PAL["wig_deep"], 0.18, FeatherSpec(6.0, -2.0, -3.0, inner=True))],
                     stroke=PAL["ink"], stroke_width=2.20),
            *make_organic_curl_lobe(
                "LeftTempleWave",
                [(58, 116), (98, 90), (140, 104), (152, 148), (144, 192), (112, 214), (74, 202), (52, 162)],
                [(72, 118), (104, 102), (134, 116), (132, 146), (100, 138), (74, 156)],
                spiral_cfg=(98, 148, 27, 3.8, 1.5, False, 135),
                accent_arcs=[[(118, 148), (138, 162), (134, 184)], [(94, 184), (122, 194)], [(68, 136), (82, 120), (100, 114)]],
                stroke_w=1.45,
            ),
            *make_organic_curl_lobe(
                "LeftCheekRoll1",
                [(24, 214), (48, 182), (88, 188), (102, 226), (94, 268), (58, 284), (26, 266)],
                [(36, 210), (58, 192), (82, 202), (80, 222), (52, 220)],
                spiral_cfg=(56, 234, 24, 3.4, 1.75, False, 115),
                accent_arcs=[[(32, 232), (42, 210), (58, 200)]],
                stroke_w=1.45,
            ),
            *make_organic_curl_lobe(
                "LeftCheekRoll2",
                [(22, 344), (42, 304), (80, 302), (100, 338), (92, 384), (58, 402), (26, 384)],
                [(36, 334), (56, 312), (82, 318), (80, 338), (52, 336)],
                core_cfg=(62, 354, 23, 23),
                spiral_cfg=(62, 354, 29, 3.4, 1.95, True, -20),
                accent_arcs=[[(38, 312), (66, 310), (84, 322)]],
                stroke_w=1.45,
            ),
            *make_organic_curl_lobe(
                "LeftCheekRoll3",
                [(18, 444), (38, 406), (78, 408), (96, 444), (88, 488), (52, 500), (20, 480)],
                [(30, 436), (52, 416), (76, 422), (74, 440), (44, 442)],
                core_cfg=(56, 454, 21, 21),
                spiral_cfg=(56, 454, 27, 3.4, 1.85, False, 145),
                accent_arcs=[[(36, 406), (64, 408), (80, 418)], [(40, 396), (66, 398)]],
                stroke_w=1.45,
            ),
        ])
    ])

    left_lower_ringlets = GroupNode("WigSwayLeftPivot", pivot_ref=(102.0, 520.0), children=[
        GroupNode("LeftLowerWigParallax", pivot_ref=(92.0, 610.0), children=[
            GroupNode("LeftLowerRinglets", [
                *make_baroque_roll(
                    "LeftDanglingRinglet",
                    spine=[(65, 708), (88, 682), (108, 652), (116, 616)],
                    radii=[25, 25, 24, 23],
                    cap_rx=25, cap_ry=23, cap_tilt=22,
                    spiral_turns=1.9, spiral_cw=True, spiral_start_deg=-40,
                    strand_specs=[(0.24, 0.78, -0.56, 0.30), (0.38, 0.76, -0.42, 0.32), (0.52, 0.80, -0.55, 0.34), (0.68, 0.76, -0.44, 0.32), (0.82, 0.72, -0.36, 0.28)],
                    scallop_amp=0.06, body_stroke=2.10, end_scallop_lobe=False,
                ),
                *make_organic_curl_lobe(
                    "LeftLowerTransition",
                    [(82, 610), (104, 590), (132, 600), (138, 636), (118, 660), (88, 650)],
                    [(92, 610), (112, 600), (124, 616), (112, 626)],
                    spiral_cfg=(110, 626, 18, 3.0, 1.55, False, 150),
                    stroke_w=1.55,
                ),
                *make_organic_curl_lobe(
                    "LeftLowerRoll4",
                    [(52, 548), (76, 514), (110, 520), (122, 558), (112, 596), (80, 604), (54, 582)],
                    [(64, 542), (84, 524), (108, 532), (104, 552), (74, 550)],
                    core_cfg=(88, 560, 20, 22),
                    spiral_cfg=(88, 560, 26, 3.2, 1.9, True, -15),
                    stroke_w=1.75,
                ),
            ])
        ])
    ])

    right_upper_rolls = GroupNode("RightUpperWigParallax", pivot_ref=(535.0, 290.0), children=[
        GroupNode("RightUpperRolls", [
            *make_baroque_roll(
                "RightUpperRoll4",
                spine=[(466, 424), (536, 412), (596, 384), (636, 352)],
                radii=[45, 46, 45, 40], cap_rx=44, cap_ry=45, cap_tilt=-14,
                spiral_turns=2.15, spiral_cw=True, spiral_start_deg=-65,
                strand_specs=[(0.20, 0.84, -0.58, 0.34), (0.31, 0.78, -0.18, 0.32), (0.42, 0.86, -0.68, 0.40),
                              (0.54, 0.76, -0.26, 0.34), (0.66, 0.84, -0.62, 0.38), (0.78, 0.78, -0.34, 0.36), (0.88, 0.76, -0.52, 0.34)],
                scallop_amp=0.095, scallop_freq=2.5, scallop_phase=0.5, body_stroke=2.15,
            ),
            *make_baroque_roll(
                "RightUpperRoll3",
                spine=[(468, 330), (546, 314), (610, 286), (648, 264)],
                radii=[46, 47, 46, 42], cap_rx=46, cap_ry=43, cap_tilt=-16,
                spiral_turns=2.2, spiral_cw=True, spiral_start_deg=-45,
                strand_specs=[(0.19, 0.86, -0.62, 0.35), (0.30, 0.78, -0.20, 0.32), (0.41, 0.86, -0.70, 0.40),
                              (0.53, 0.76, -0.24, 0.34), (0.65, 0.84, -0.64, 0.40), (0.77, 0.80, -0.36, 0.36), (0.88, 0.78, -0.54, 0.34)],
                scallop_amp=0.10, scallop_freq=2.7, scallop_phase=1.2, body_stroke=2.15,
            ),
            *make_baroque_roll(
                "RightUpperRoll2",
                spine=[(448, 248), (520, 224), (580, 192), (618, 168)],
                radii=[43, 44, 43, 39], cap_rx=43, cap_ry=40, cap_tilt=-20,
                spiral_turns=2.1, spiral_cw=True, spiral_start_deg=-30,
                strand_specs=[(0.21, 0.84, -0.60, 0.34), (0.33, 0.76, -0.20, 0.32), (0.45, 0.86, -0.66, 0.40),
                              (0.58, 0.76, -0.26, 0.34), (0.71, 0.84, -0.60, 0.38), (0.84, 0.76, -0.46, 0.34)],
                scallop_amp=0.095, scallop_freq=2.6, scallop_phase=2.0, body_stroke=2.15,
            ),
            *make_baroque_roll(
                "RightUpperRoll1",
                spine=[(396, 184), (464, 158), (520, 130), (558, 108)],
                radii=[40, 41, 40, 36], cap_rx=40, cap_ry=36, cap_tilt=-22,
                spiral_turns=2.05, spiral_cw=True, spiral_start_deg=-20,
                strand_specs=[(0.22, 0.82, -0.58, 0.34), (0.36, 0.74, -0.20, 0.30), (0.50, 0.84, -0.62, 0.38),
                              (0.65, 0.76, -0.32, 0.34), (0.80, 0.78, -0.48, 0.32)],
                scallop_amp=0.09, scallop_freq=2.5, scallop_phase=0.3, body_stroke=2.15,
            ),
        ])
    ])

    cascade_st, cascade_crv = smooth_closed([
        (482, 466), (538, 456), (598, 452), (640, 474), (648, 512), (634, 540),
        (648, 570), (640, 610), (614, 640), (618, 672), (588, 692), (538, 698),
        (488, 706), (456, 686), (464, 650), (484, 626), (478, 594), (492, 560),
        (484, 526), (474, 496)
    ], 0.34)
    right_lower_ringlets = GroupNode("WigSwayRightPivot", pivot_ref=(520.0, 475.0), children=[
        GroupNode("RightLowerWigParallax", pivot_ref=(530.0, 610.0), children=[
            GroupNode("RightLowerRinglets", [
                *make_baroque_roll(
                    "RightBottomRinglet4",
                    spine=[(576, 772), (582, 740), (578, 706), (572, 672)],
                    radii=[30, 28, 26, 24], cap_rx=30, cap_ry=22, cap_tilt=8,
                    spiral_turns=1.85, spiral_cw=True, spiral_start_deg=15,
                    strand_specs=[(0.25, 0.78, -0.55, 0.30), (0.44, 0.75, -0.46, 0.32), (0.64, 0.78, -0.50, 0.32), (0.80, 0.70, -0.35, 0.28)],
                    scallop_amp=0.06, body_stroke=2.05, end_scallop_lobe=False,
                ),
                *make_baroque_roll(
                    "RightBottomRinglet3",
                    spine=[(528, 770), (536, 740), (542, 708), (546, 674)],
                    radii=[22, 21, 20, 19], cap_rx=22, cap_ry=19, cap_tilt=5,
                    spiral_turns=1.7, spiral_cw=True, spiral_start_deg=10,
                    strand_specs=[(0.26, 0.74, -0.52, 0.28), (0.48, 0.74, -0.44, 0.30), (0.68, 0.72, -0.42, 0.28)],
                    scallop_amp=0.055, body_stroke=2.05, end_scallop_lobe=False,
                ),
                *make_baroque_roll(
                    "RightBottomRinglet2",
                    spine=[(480, 778), (494, 746), (504, 712), (508, 674)],
                    radii=[27, 26, 25, 24], cap_rx=27, cap_ry=22, cap_tilt=12,
                    spiral_turns=1.9, spiral_cw=True, spiral_start_deg=-10,
                    strand_specs=[(0.24, 0.78, -0.58, 0.30), (0.42, 0.76, -0.46, 0.32), (0.60, 0.78, -0.50, 0.32), (0.76, 0.72, -0.40, 0.28)],
                    scallop_amp=0.06, body_stroke=2.05, end_scallop_lobe=False,
                ),
                *make_baroque_roll(
                    "RightBottomRinglet1",
                    spine=[(408, 762), (438, 736), (460, 704), (474, 668)],
                    radii=[30, 29, 28, 26], cap_rx=31, cap_ry=25, cap_tilt=28,
                    spiral_turns=2.05, spiral_cw=True, spiral_start_deg=-35,
                    strand_specs=[(0.22, 0.80, -0.60, 0.32), (0.34, 0.76, -0.50, 0.32), (0.46, 0.80, -0.56, 0.34),
                                  (0.58, 0.76, -0.46, 0.32), (0.70, 0.78, -0.50, 0.32), (0.82, 0.72, -0.36, 0.28)],
                    scallop_amp=0.06, body_stroke=2.10, end_scallop_lobe=False,
                ),
                PathItem("RightCascadeCohesiveMass", cascade_st, cascade_crv, True,
                         fill=LinearGrad(548, 454, 548, 704, [
                             Stop(0.0, PAL["wig_light"]), Stop(0.45, PAL["wig_base"]), Stop(0.88, PAL["wig_mid"]), Stop(1.0, PAL["wig_mid"])
                         ]),
                         extra_fills=[ExtraFill(PAL["wig_deep"], 0.20, FeatherSpec(8.0, -3.5, -4.0, inner=True))],
                         stroke=PAL["ink"], stroke_width=2.20),
                PathItem("RightCascadeHi1", *smooth_closed([(528, 472), (584, 464), (626, 488), (616, 522), (564, 514), (524, 502)], 0.36), True, fill=PAL["wig_hi"], fill_opacity=0.68),
                PathItem("RightCascadeHi2", *smooth_closed([(536, 546), (592, 542), (630, 568), (616, 604), (568, 594), (530, 578)], 0.36), True, fill=PAL["wig_hi"], fill_opacity=0.68),
                PathItem("RightCascadeHi3", *smooth_closed([(528, 628), (582, 626), (606, 650), (582, 670), (534, 662)], 0.36), True, fill=PAL["wig_hi"], fill_opacity=0.65),
                PathItem("RightCascadeTrough1", *smooth_closed([(518, 530), (580, 528), (610, 542), (568, 550), (516, 544)], 0.36), True, fill=PAL["wig_mid"], fill_opacity=0.55),
                PathItem("RightCascadeTrough2", *smooth_closed([(522, 612), (584, 610), (608, 626), (564, 634), (518, 624)], 0.36), True, fill=PAL["wig_mid"], fill_opacity=0.55),
                PathItem("RightCascadeWaveArc1", *smooth_open([(544, 470), (584, 482), (598, 514), (576, 542)], 0.38), False, stroke=PAL["ink"], stroke_width=1.50),
                PathItem("RightCascadeWaveArc2", *smooth_open([(568, 468), (608, 484), (618, 516), (600, 538)], 0.38), False, stroke=PAL["ink"], stroke_width=1.40),
                PathItem("RightCascadeWaveArc3", *smooth_open([(526, 482), (554, 496), (560, 524)], 0.38), False, stroke=PAL["ink"], stroke_width=1.45),
                PathItem("RightCascadeWaveArc4", *smooth_open([(554, 546), (602, 560), (612, 594), (588, 622)], 0.38), False, stroke=PAL["ink"], stroke_width=1.50),
                PathItem("RightCascadeWaveArc5", *smooth_open([(580, 554), (620, 574), (622, 606), (602, 628)], 0.38), False, stroke=PAL["ink"], stroke_width=1.40),
                PathItem("RightCascadeWaveArc6", *smooth_open([(540, 574), (572, 592), (574, 618)], 0.38), False, stroke=PAL["ink"], stroke_width=1.40),
                PathItem("RightCascadeWaveArc7", *smooth_open([(544, 626), (584, 642), (588, 672), (564, 688)], 0.38), False, stroke=PAL["ink"], stroke_width=1.50),
                PathItem("RightCascadeWaveArc8", *smooth_open([(568, 636), (602, 654), (598, 678)], 0.38), False, stroke=PAL["ink"], stroke_width=1.40),
                *make_organic_curl_lobe(
                    "RightCascadeFront1",
                    [(470, 500), (498, 480), (532, 490), (538, 520), (514, 540), (480, 532)],
                    [(482, 496), (506, 486), (524, 500), (510, 512), (488, 508)],
                    spiral_cfg=(498, 510, 21, 3.0, 1.7, True, -30),
                    stroke_w=1.45,
                ),
                *make_organic_curl_lobe(
                    "RightCascadeFront2",
                    [(474, 578), (506, 552), (550, 558), (562, 594), (540, 628), (494, 628), (470, 604)],
                    [(488, 572), (518, 560), (546, 574), (538, 590), (504, 584)],
                    core_cfg=(514, 592, 22, 20),
                    spiral_cfg=(514, 592, 29, 3.4, 1.95, True, -20),
                    stroke_w=1.50,
                ),
                *make_organic_curl_lobe(
                    "RightCascadeFront3",
                    [(458, 658), (488, 632), (528, 642), (536, 676), (510, 702), (468, 698), (454, 678)],
                    [(470, 652), (500, 642), (522, 656), (512, 672), (482, 666)],
                    core_cfg=(492, 668, 21, 19),
                    spiral_cfg=(492, 668, 27, 3.2, 1.95, True, -15),
                    stroke_w=1.50,
                ),
            ])
        ])
    ])

    front_wig = GroupNode("FrontWig", [
        crown_curls, left_upper_rolls, left_lower_ringlets, right_upper_rolls, right_lower_ringlets
    ])

    optional_effects = build_optional_effects()

    head_root = GroupNode("HeadRoot", [
        back_wig_parallax, wig_inner_shadow, face_base_parallax,
        face_features_parallax, front_wig, optional_effects
    ])

    # Non-colliding nested master pivot hierarchy!
    # Head sits inside BodyLeanPivot so leaning/breathing/jumping moves the whole character cleanly,
    # while GroundShadow remains anchored at the floor plane under CharacterRoot!
    head_stack = GroupNode("HeadBreathPivot", pivot_ref=(300.0, 678.0), children=[
        GroupNode("HeadGesturePivot", pivot_ref=(300.0, 678.0), children=[
            GroupNode("HeadTiltPivot", pivot_ref=(300.0, 678.0), children=[
                head_root,
            ]),
        ]),
    ])

    body_stack = GroupNode("BodyCelebratePivot", pivot_ref=(295.0, 965.0), children=[
        GroupNode("BodyActivityPivot", pivot_ref=(295.0, 965.0), children=[
            GroupNode("BodyBreathPivot", pivot_ref=(295.0, 835.0), children=[
                GroupNode("BodyLeanPivot", pivot_ref=(295.0, 845.0), children=[
                    body_root,
                    head_stack,
                ]),
            ]),
        ]),
    ])

    return GroupNode("CharacterRoot", [ground_shadow, body_stack])
