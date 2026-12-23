#!/usr/bin/env python3
"""
Complete Rive 1.16.0 Interactive Rig, Animations, Joysticks, ViewModel (19 properties),
and Multi-Layer StateMachine (`CharacterController`) builder for Sir Isaac Newton.

Strictly follows the live-verified Rive 1.16.0 contract in:
    documentation/rive_rig_architecture_spec.md
"""

from __future__ import annotations
import math
from typing import Dict, List, Optional, Tuple
from newton_core import ts

# ---------------------------------------------------------------------------
# Authoritative Enum Lists (Exact lowercase protocol strings!)
# ---------------------------------------------------------------------------
ACTIVITIES = [
    "idle", "listening", "thinking", "speaking", "explaining",
    "encouraging", "celebrating", "entering", "exiting",
]

EMOTIONS = [
    "neutral", "happy", "curious", "thinking", "confused",
    "surprised", "concerned", "excited", "realization", "encouraging",
    "proud", "focused", "listening", "skeptical", "gentle_correction",
]

GESTURES = [
    "none", "relaxed", "wave", "point_left", "point_right",
    "point_up", "point_down", "open_palm", "thumbs_up", "hand_on_chin",
    "shrug", "fist_pump", "present_object", "demonstrate_idea", "encourage",
]

MOUTH_SHAPES = [
    "neutral", "mbp", "aa", "ee", "oo", "uu",
    "fv", "l", "th", "sz", "smile", "speak_slight",
]

def deg(d: float) -> float:
    return math.radians(d)

class RigBuilder:
    """Emits root ViewModel/Enums/Converters, Artboard Joysticks, StateMachine, and LinearAnimations."""

    def __init__(self, named_ids: Dict[str, str], node_base_xy: Dict[str, Tuple[float, float]], alloc_id):
        self.named_ids = named_ids
        self.node_base_xy = node_base_xy
        self.alloc_id = alloc_id

        # Allocate top-level IDs
        self.sm_id = alloc_id()
        self.vm_id = alloc_id()
        self.vmi_id = alloc_id()
        self.conv_neg1_id = alloc_id()   # [-1, 1] -> [0, 100]
        self.conv_0_1_id = alloc_id()    # [0, 1]  -> [0, 100]
        self.conv_smooth_id = alloc_id() # 0.08s smooth interpolator for Joysticks

        # Enum definitions & value IDs
        self.enum_ids: Dict[str, str] = {}
        self.enum_val_ids: Dict[str, Dict[str, str]] = {}
        for ename, values in [
            ("Activity", ACTIVITIES),
            ("Emotion", EMOTIONS),
            ("Gesture", GESTURES),
            ("MouthShape", MOUTH_SHAPES),
        ]:
            self.enum_ids[ename] = alloc_id()
            self.enum_val_ids[ename] = {v: alloc_id() for v in values}

        # ViewModel property IDs (all 19 flat properties)
        self.prop_ids: Dict[str, str] = {}
        for pname in [
            "activity", "emotion", "gesture", "mouthShape",
            "lookX", "lookY", "headTurnX", "headTurnY", "headTilt",
            "bodyLean", "energy", "eyeOpen", "mouthOpen", "smileIntensity",
            "speaking", "reducedMotion", "celebrate", "blink", "reset",
        ]:
            self.prop_ids[pname] = alloc_id()

        self.animations_xml: List[str] = []
        self.anim_ids: Dict[str, str] = {}

    def src_path(self, prop_name: str) -> str:
        return f"{self.vm_id}-{self.prop_ids[prop_name]}"

    # -----------------------------------------------------------------------
    # Keyframe & Animation Authoring Helpers
    # -----------------------------------------------------------------------
    def add_anim(
        self,
        name: str,
        duration: int,
        tracks: Dict[str, Dict[str, List[Tuple[int, float | str, str]]]],
        loop: str = "oneShot",
    ) -> str:
        """
        Create a <LinearAnimation>.
        `tracks` maps node_name -> { prop_name: [(frame, value, interp), ...] }.
        For `x` and `y`, `value` is a DELTA in #1 Original reference pixels;
        it is scaled by 0.82 and added to the node's exact base (local_x, local_y)!
        For `rotation`, `value` is radians.
        For `scaleX`, `scaleY`, `opacity`, `value` is absolute float.
        For `activeComponentId`, `value` is the child GroupNode name (resolved to ID!).
        """
        aid = self.alloc_id()
        self.anim_ids[name] = aid
        loop_attr = f' loopValue="{loop}"' if loop != "oneShot" else ""
        lines = [f'        <LinearAnimation fps="60" duration="{duration}"{loop_attr} name="{name}" id="{aid}">']
        for node_name, prop_map in tracks.items():
            oid = self.named_ids[node_name]
            bx, by = self.node_base_xy.get(node_name, (0.0, 0.0))
            lines.append(f'            <KeyedObject objectId="{oid}">')
            for prop, kfs in prop_map.items():
                lines.append(f'                <KeyedProperty property="{prop}">')
                for frame, val, interp in kfs:
                    if prop == "activeComponentId":
                        target_id = self.named_ids[str(val)]
                        lines.append(f'                    <KeyFrameId value="{target_id}" frame="{frame}" interpolationType="hold"/>')
                    else:
                        fval = float(val)
                        if prop == "x":
                            fval = bx + ts(fval)
                        elif prop == "y":
                            fval = by + ts(fval)
                        if interp == "cubic":
                            lines.append(f'                    <KeyFrameDouble value="{fval:.4f}" frame="{frame}" interpolationType="cubic">')
                            lines.append(f'                        <CubicEaseInterpolator x1="0.42" y1="0" x2="0.58" y2="1"/>')
                            lines.append(f'                    </KeyFrameDouble>')
                        elif interp == "hold":
                            lines.append(f'                    <KeyFrameDouble value="{fval:.4f}" frame="{frame}" interpolationType="hold"/>')
                        else:
                            lines.append(f'                    <KeyFrameDouble value="{fval:.4f}" frame="{frame}" interpolationType="linear"/>')
                lines.append(f'                </KeyedProperty>')
            lines.append(f'            </KeyedObject>')
        lines.append(f'        </LinearAnimation>')
        self.animations_xml.append("\n".join(lines))
        return aid

    def add_pose(self, name: str, pose: Dict[str, Dict[str, float | str]]) -> str:
        """Create a 1-frame static pose animation (ideal for BlendStates & smooth StateTransitions!)."""
        tracks = {
            node: {prop: [(0, val, "hold" if prop == "activeComponentId" else "linear")]
                   for prop, val in pmap.items()}
            for node, pmap in pose.items()
        }
        return self.add_anim(name, 1, tracks, loop="oneShot")

    # -----------------------------------------------------------------------
    # Condition XML Helpers (Exact verified propertyKeys: 636, 637, 634, 686)
    # -----------------------------------------------------------------------
    def cond_enum(self, prop_name: str, enum_name: str, val: str, op: str = "equal", ind: str = "                    ") -> str:
        vid = self.enum_val_ids[enum_name][val]
        return (
            f'{ind}<TransitionViewModelCondition opValue="{op}">\n'
            f'{ind}    <TransitionPropertyViewModelComparator>\n'
            f'{ind}        <BindablePropertyEnum>\n'
            f'{ind}            <DataBindContext sourcePathIds="{self.src_path(prop_name)}" propertyKey="637"/>\n'
            f'{ind}        </BindablePropertyEnum>\n'
            f'{ind}    </TransitionPropertyViewModelComparator>\n'
            f'{ind}    <TransitionValueEnumComparator value="{vid}"/>\n'
            f'{ind}</TransitionViewModelCondition>'
        )

    def cond_bool(self, prop_name: str, val: bool, op: str = "equal", ind: str = "                    ") -> str:
        sval = "true" if val else "false"
        return (
            f'{ind}<TransitionViewModelCondition opValue="{op}">\n'
            f'{ind}    <TransitionPropertyViewModelComparator>\n'
            f'{ind}        <BindablePropertyBoolean>\n'
            f'{ind}            <DataBindContext sourcePathIds="{self.src_path(prop_name)}" propertyKey="634"/>\n'
            f'{ind}        </BindablePropertyBoolean>\n'
            f'{ind}    </TransitionPropertyViewModelComparator>\n'
            f'{ind}    <TransitionValueBooleanComparator value="{sval}"/>\n'
            f'{ind}</TransitionViewModelCondition>'
        )

    def cond_trigger(self, prop_name: str, ind: str = "                    ") -> str:
        return (
            f'{ind}<TransitionViewModelCondition opValue="equal">\n'
            f'{ind}    <TransitionPropertyViewModelComparator>\n'
            f'{ind}        <BindablePropertyTrigger propertyValue="1">\n'
            f'{ind}            <DataBindContext sourcePathIds="{self.src_path(prop_name)}" propertyKey="686"/>\n'
            f'{ind}        </BindablePropertyTrigger>\n'
            f'{ind}    </TransitionPropertyViewModelComparator>\n'
            f'{ind}    <TransitionValueTriggerComparator/>\n'
            f'{ind}</TransitionViewModelCondition>'
        )

    # -----------------------------------------------------------------------
    # Build ALL Animations across All 9+ Modular Non-Colliding Layers!
    # -----------------------------------------------------------------------
    def build_all_animations(self) -> None:
        # ===================================================================
        # LAYER 1: BASE BODY ACTIVITIES + CELEBRATE + RESET
        # Owned nodes: BodyActivityPivot, LeftHipPivot, RightHipPivot, GroundShadow
        # ===================================================================
        def body_pose(x=0, y=0, rot=0, sx=1, sy=1, op=1, lhip=0, rhip=0, gs_sx=1, gs_sy=1, gs_op=1):
            return {
                "BodyActivityPivot": {"x": x, "y": y, "rotation": deg(rot), "scaleX": sx, "scaleY": sy, "opacity": op},
                "LeftHipPivot": {"rotation": deg(lhip), "y": 0},
                "RightHipPivot": {"rotation": deg(rhip), "y": 0},
                "GroundShadow": {"scaleX": gs_sx, "scaleY": gs_sy, "opacity": gs_op},
            }

        self.add_pose("Act_idle", body_pose())
        self.add_pose("Act_listening", body_pose(x=-4, y=2, rot=-1.8, sx=1.0, sy=0.995))
        self.add_pose("Act_thinking", body_pose(x=4, y=2, rot=2.2, sx=0.995, sy=1.005))
        self.add_pose("Act_speaking", body_pose(x=0, y=-2, rot=-0.5, sx=1.005, sy=1.005))
        self.add_pose("Act_explaining", body_pose(x=-6, y=-4, rot=-2.0, sx=1.01, sy=1.01))
        self.add_pose("Act_encouraging", body_pose(x=-3, y=-5, rot=-1.2, sx=1.015, sy=1.015, gs_sx=0.97))

        # Celebrating: lively joyful anticipation -> hop -> land bounce loop (48 frames)
        self.add_anim("Act_celebrating", 48, {
            "BodyActivityPivot": {
                "x": [(0, 0, "linear"), (48, 0, "linear")],
                "y": [(0, 0, "cubic"), (8, 12, "cubic"), (22, -42, "cubic"), (36, 8, "cubic"), (48, 0, "linear")],
                "rotation": [(0, 0, "cubic"), (14, deg(-3.5), "cubic"), (30, deg(3.5), "cubic"), (48, 0, "linear")],
                "scaleX": [(0, 1.0, "cubic"), (8, 1.06, "cubic"), (22, 0.95, "cubic"), (36, 1.04, "cubic"), (48, 1.0, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (8, 0.93, "cubic"), (22, 1.06, "cubic"), (36, 0.96, "cubic"), (48, 1.0, "linear")],
                "opacity": [(0, 1.0, "linear"), (48, 1.0, "linear")],
            },
            "LeftHipPivot": {
                "rotation": [(0, 0, "cubic"), (22, deg(14), "cubic"), (36, deg(-4), "cubic"), (48, 0, "linear")],
                "y": [(0, 0, "cubic"), (22, -6, "cubic"), (48, 0, "linear")],
            },
            "RightHipPivot": {
                "rotation": [(0, 0, "cubic"), (22, deg(-14), "cubic"), (36, deg(4), "cubic"), (48, 0, "linear")],
                "y": [(0, 0, "cubic"), (22, -6, "cubic"), (48, 0, "linear")],
            },
            "GroundShadow": {
                "scaleX": [(0, 1.0, "cubic"), (8, 1.06, "cubic"), (22, 0.72, "cubic"), (36, 1.03, "cubic"), (48, 1.0, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (22, 0.74, "cubic"), (48, 1.0, "linear")],
                "opacity": [(0, 1.0, "cubic"), (22, 0.55, "cubic"), (48, 1.0, "linear")],
            },
        }, loop="loop")

        # One-shot Celebrate Burst (owns BodyCelebratePivot + CelebrateBurstFX exclusively!)
        self.add_pose("Celebrate_Still", {
            "BodyCelebratePivot": {"y": 0, "rotation": 0, "scaleX": 1.0, "scaleY": 1.0},
            "CelebrateBurstFX": {"opacity": 0.0, "y": 14, "scaleX": 0.72, "scaleY": 0.72, "rotation": 0.0},
        })
        self.add_anim("Act_celebrate_oneshot", 44, {
            "BodyCelebratePivot": {
                "y": [(0, 0, "cubic"), (7, 12, "cubic"), (20, -46, "cubic"), (34, 8, "cubic"), (44, 0, "linear")],
                "rotation": [(0, 0, "cubic"), (14, deg(-4.0), "cubic"), (28, deg(3.5), "cubic"), (44, 0, "linear")],
                "scaleX": [(0, 1.0, "cubic"), (7, 1.07, "cubic"), (20, 0.94, "cubic"), (34, 1.04, "cubic"), (44, 1.0, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (7, 0.92, "cubic"), (20, 1.07, "cubic"), (34, 0.96, "cubic"), (44, 1.0, "linear")],
            },
            "CelebrateBurstFX": {
                "opacity": [(0, 0.0, "cubic"), (8, 1.0, "cubic"), (28, 0.95, "cubic"), (44, 0.0, "linear")],
                "y": [(0, 14, "cubic"), (20, -18, "cubic"), (44, 10, "linear")],
                "scaleX": [(0, 0.75, "cubic"), (20, 1.16, "cubic"), (44, 0.75, "linear")],
                "scaleY": [(0, 0.75, "cubic"), (20, 1.16, "cubic"), (44, 0.75, "linear")],
                "rotation": [(0, deg(-5), "cubic"), (22, deg(5), "cubic"), (44, 0.0, "linear")],
            },
        }, loop="oneShot")

        # Entering: crisp walk-in stride from off-screen left into center + settle!
        self.add_anim("Act_entering", 42, {
            "BodyActivityPivot": {
                "x": [(0, -240, "cubic"), (24, -48, "cubic"), (36, 8, "cubic"), (42, 0, "linear")],
                "y": [(0, 0, "cubic"), (10, -14, "cubic"), (20, 0, "cubic"), (30, -10, "cubic"), (42, 0, "linear")],
                "rotation": [(0, deg(4.5), "cubic"), (24, deg(2.5), "cubic"), (36, deg(-1.2), "cubic"), (42, 0, "linear")],
                "scaleX": [(0, 0.94, "cubic"), (36, 1.02, "cubic"), (42, 1.0, "linear")],
                "scaleY": [(0, 0.96, "cubic"), (36, 0.99, "cubic"), (42, 1.0, "linear")],
                "opacity": [(0, 0.0, "cubic"), (12, 1.0, "linear"), (42, 1.0, "linear")],
            },
            "LeftHipPivot": {
                "rotation": [(0, deg(14), "cubic"), (12, deg(-14), "cubic"), (24, deg(12), "cubic"), (34, deg(-6), "cubic"), (42, 0, "linear")],
                "y": [(0, 0, "linear"), (42, 0, "linear")],
            },
            "RightHipPivot": {
                "rotation": [(0, deg(-14), "cubic"), (12, deg(14), "cubic"), (24, deg(-12), "cubic"), (34, deg(6), "cubic"), (42, 0, "linear")],
                "y": [(0, 0, "linear"), (42, 0, "linear")],
            },
            "GroundShadow": {
                "scaleX": [(0, 0.65, "cubic"), (24, 0.95, "cubic"), (42, 1.0, "linear")],
                "scaleY": [(0, 0.65, "cubic"), (42, 1.0, "linear")],
                "opacity": [(0, 0.0, "cubic"), (14, 1.0, "linear"), (42, 1.0, "linear")],
            },
        }, loop="oneShot")

        # Exiting: polite step-out glide to viewer's right and fade!
        self.add_anim("Act_exiting", 40, {
            "BodyActivityPivot": {
                "x": [(0, 0, "cubic"), (10, -14, "cubic"), (40, 250, "cubic")],
                "y": [(0, 0, "cubic"), (18, -12, "cubic"), (30, 0, "cubic"), (40, -6, "linear")],
                "rotation": [(0, 0, "cubic"), (10, deg(-2.0), "cubic"), (40, deg(5.5), "linear")],
                "scaleX": [(0, 1.0, "cubic"), (40, 0.92, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (40, 0.95, "linear")],
                "opacity": [(0, 1.0, "linear"), (26, 1.0, "cubic"), (40, 0.0, "linear")],
            },
            "LeftHipPivot": {
                "rotation": [(0, 0, "cubic"), (16, deg(-14), "cubic"), (28, deg(14), "cubic"), (40, deg(-10), "linear")],
                "y": [(0, 0, "linear"), (40, 0, "linear")],
            },
            "RightHipPivot": {
                "rotation": [(0, 0, "cubic"), (16, deg(14), "cubic"), (28, deg(-14), "cubic"), (40, deg(10), "linear")],
                "y": [(0, 0, "linear"), (40, 0, "linear")],
            },
            "GroundShadow": {
                "scaleX": [(0, 1.0, "cubic"), (40, 0.55, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (40, 0.55, "linear")],
                "opacity": [(0, 1.0, "linear"), (24, 0.8, "cubic"), (40, 0.0, "linear")],
            },
        }, loop="oneShot")

        # ===================================================================
        # LAYER 1b: IDLE BREATHING & SECONDARY WIG SWAY (Energy-modulated, ReducedMotion-safe!)
        # Owned nodes: BodyBreathPivot, HeadBreathPivot, WigSwayLeftPivot, WigSwayRightPivot
        # ===================================================================
        self.add_pose("Breath_still", {
            "BodyBreathPivot": {"y": 0, "scaleX": 1.0, "scaleY": 1.0},
            "HeadBreathPivot": {"y": 0, "rotation": 0},
            "WigSwayLeftPivot": {"rotation": 0},
            "WigSwayRightPivot": {"rotation": 0},
        })
        # Phase-locked 180-frame (3.0s) calm vs lively breath cycles!
        self.add_anim("Breath_calm", 180, {
            "BodyBreathPivot": {
                "y": [(0, 0, "cubic"), (90, -2.5, "cubic"), (180, 0, "linear")],
                "scaleX": [(0, 1.0, "cubic"), (90, 1.006, "cubic"), (180, 1.0, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (90, 1.008, "cubic"), (180, 1.0, "linear")],
            },
            "HeadBreathPivot": {
                "y": [(0, 0, "cubic"), (96, -2.0, "cubic"), (180, 0, "linear")],
                "rotation": [(0, 0, "cubic"), (90, deg(0.6), "cubic"), (180, 0, "linear")],
            },
            "WigSwayLeftPivot": {"rotation": [(0, 0, "cubic"), (100, deg(1.0), "cubic"), (180, 0, "linear")]},
            "WigSwayRightPivot": {"rotation": [(0, 0, "cubic"), (100, deg(-1.0), "cubic"), (180, 0, "linear")]},
        }, loop="loop")
        self.add_anim("Breath_lively", 180, {
            "BodyBreathPivot": {
                "y": [(0, 0, "cubic"), (45, -5.0, "cubic"), (90, 1.5, "cubic"), (135, -5.5, "cubic"), (180, 0, "linear")],
                "scaleX": [(0, 1.0, "cubic"), (45, 1.016, "cubic"), (90, 0.994, "cubic"), (135, 1.018, "cubic"), (180, 1.0, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (45, 1.020, "cubic"), (90, 0.992, "cubic"), (135, 1.022, "cubic"), (180, 1.0, "linear")],
            },
            "HeadBreathPivot": {
                "y": [(0, 0, "cubic"), (50, -4.5, "cubic"), (95, 1.5, "cubic"), (140, -5.0, "cubic"), (180, 0, "linear")],
                "rotation": [(0, 0, "cubic"), (50, deg(1.8), "cubic"), (110, deg(-1.6), "cubic"), (180, 0, "linear")],
            },
            "WigSwayLeftPivot": {"rotation": [(0, 0, "cubic"), (55, deg(3.2), "cubic"), (115, deg(-2.8), "cubic"), (180, 0, "linear")]},
            "WigSwayRightPivot": {"rotation": [(0, 0, "cubic"), (55, deg(-3.2), "cubic"), (115, deg(2.8), "cubic"), (180, 0, "linear")]},
        }, loop="loop")

        # ===================================================================
        # LAYER 2: 2.5D HEAD PERSPECTIVE JOYSTICK (`headTurnX` [-1..1], `headTurnY` [-1..1])
        # Frame 0 = -1 (Left / Down), Frame 30 = 0 (EXACT Neutral!), Frame 60 = +1 (Right / Up)
        # Reproduces all 9 2.5D head perspective poses via depth-layered parallax + foreshortening!
        # ===================================================================
        self.add_anim("HeadTurnX_Sweep", 60, {
            # Back wig counter-shifts opposite head yaw!
            "BackWigParallax": {
                "x": [(0, 20, "linear"), (30, 0, "linear"), (60, -24, "linear")],
                "scaleX": [(0, 0.96, "linear"), (30, 1.0, "linear"), (60, 1.04, "linear")],
            },
            # Face contour shifts modestly and slightly widens/compresses for 3/4 -> front -> 3/4 right!
            "FaceBaseParallax": {
                "x": [(0, -10, "linear"), (30, 0, "linear"), (60, 14, "linear")],
                "scaleX": [(0, 0.95, "linear"), (30, 1.0, "linear"), (60, 1.03, "linear")],
            },
            # Main facial plane shifts proportionally (+1.0x)
            "FaceFeaturesParallax": {
                "x": [(0, -22, "linear"), (30, 0, "linear"), (60, 32, "linear")],
            },
            # Near/far eye foreshortening & horizontal spacing compression!
            "LeftEyePerspective": {
                "x": [(0, -4, "linear"), (30, 0, "linear"), (60, 8, "linear")],
                "scaleX": [(0, 0.80, "linear"), (30, 1.0, "linear"), (60, 1.18, "linear")],
            },
            "RightEyePerspective": {
                "x": [(0, -2, "linear"), (30, 0, "linear"), (60, -4, "linear")],
                "scaleX": [(0, 1.06, "linear"), (30, 1.0, "linear"), (60, 0.82, "linear")],
            },
            # Highest Z-depth: Nose shifts extra (+1.45x total!) & tilts smoothly across bridge!
            "NoseParallax": {
                "x": [(0, -14, "linear"), (30, 0, "linear"), (60, 26, "linear")],
                "scaleX": [(0, 1.08, "linear"), (30, 1.0, "linear"), (60, 0.82, "linear")],
                "rotation": [(0, deg(6.0), "linear"), (30, 0, "linear"), (60, deg(-12.0), "linear")],
            },
            # Mouth follows face plane with slight extra foreground shift
            "MouthPerspective": {
                "x": [(0, -4, "linear"), (30, 0, "linear"), (60, 10, "linear")],
                "scaleX": [(0, 0.90, "linear"), (30, 1.0, "linear"), (60, 1.04, "linear")],
            },
            # Front wig clusters shift & foreshorten asymmetrically (near widens, far narrows!)
            "CrownWigParallax": {
                "x": [(0, -4, "linear"), (30, 0, "linear"), (60, 6, "linear")],
                "scaleX": [(0, 0.98, "linear"), (30, 1.0, "linear"), (60, 1.02, "linear")],
            },
            "LeftUpperWigParallax": {
                "x": [(0, 8, "linear"), (30, 0, "linear"), (60, -10, "linear")],
                "scaleX": [(0, 0.78, "linear"), (30, 1.0, "linear"), (60, 1.24, "linear")],
            },
            "LeftLowerWigParallax": {
                "x": [(0, 10, "linear"), (30, 0, "linear"), (60, -8, "linear")],
                "scaleX": [(0, 0.82, "linear"), (30, 1.0, "linear"), (60, 1.18, "linear")],
            },
            "RightUpperWigParallax": {
                "x": [(0, -10, "linear"), (30, 0, "linear"), (60, -6, "linear")],
                "scaleX": [(0, 1.12, "linear"), (30, 1.0, "linear"), (60, 0.78, "linear")],
            },
            "RightLowerWigParallax": {
                "x": [(0, -8, "linear"), (30, 0, "linear"), (60, -4, "linear")],
                "scaleX": [(0, 1.08, "linear"), (30, 1.0, "linear"), (60, 0.82, "linear")],
            },
        })

        # Pitch Y sweep: Frame 0 = DOWN (-1), Frame 30 = NEUTRAL (0), Frame 60 = UP (+1)
        self.add_anim("HeadTurnY_Sweep", 60, {
            # Back wig counter-shifts (up when head pitches down, down when pitching up!)
            "BackWigParallax": {
                "y": [(0, -18, "linear"), (30, 0, "linear"), (60, 18, "linear")],
            },
            "FaceBaseParallax": {
                "y": [(0, 10, "linear"), (30, 0, "linear"), (60, -12, "linear")],
                "scaleY": [(0, 0.96, "linear"), (30, 1.0, "linear"), (60, 1.03, "linear")],
            },
            "FaceFeaturesParallax": {
                "y": [(0, 24, "linear"), (30, 0, "linear"), (60, -26, "linear")],
            },
            "LeftEyePerspective": {"y": [(0, 3, "linear"), (30, 0, "linear"), (60, -3, "linear")]},
            "RightEyePerspective": {"y": [(0, 3, "linear"), (30, 0, "linear"), (60, -3, "linear")]},
            "NoseParallax": {
                "y": [(0, 12, "linear"), (30, 0, "linear"), (60, -14, "linear")],
            },
            "MouthPerspective": {
                "y": [(0, 4, "linear"), (30, 0, "linear"), (60, -6, "linear")],
            },
            # Crown rolls forward/down on Pitch-Down, recedes up on Pitch-Up!
            "CrownWigParallax": {
                "y": [(0, 18, "linear"), (30, 0, "linear"), (60, -14, "linear")],
            },
            "LeftUpperWigParallax": {"y": [(0, 8, "linear"), (30, 0, "linear"), (60, -6, "linear")]},
            "LeftLowerWigParallax": {"y": [(0, 4, "linear"), (30, 0, "linear"), (60, -2, "linear")]},
            "RightUpperWigParallax": {"y": [(0, 8, "linear"), (30, 0, "linear"), (60, -6, "linear")]},
            "RightLowerWigParallax": {"y": [(0, 4, "linear"), (30, 0, "linear"), (60, -2, "linear")]},
        })

        # ===================================================================
        # LAYER 3a/3b/3c: HEAD TILT, BODY LEAN & ACTIVITY HEAD GESTURES
        # ===================================================================
        self.add_pose("HeadTilt_Left",  {"HeadTiltPivot": {"rotation": deg(-15.0), "x": -10}})
        self.add_pose("HeadTilt_Zero",  {"HeadTiltPivot": {"rotation": 0.0,        "x": 0}})
        self.add_pose("HeadTilt_Right", {"HeadTiltPivot": {"rotation": deg(15.0),  "x": 10}})

        self.add_pose("BodyLean_Left",  {"BodyLeanPivot": {"rotation": deg(-9.0), "x": -14}})
        self.add_pose("BodyLean_Zero",  {"BodyLeanPivot": {"rotation": 0.0,       "x": 0}})
        self.add_pose("BodyLean_Right", {"BodyLeanPivot": {"rotation": deg(9.0),  "x": 14}})

        self.add_pose("HeadGest_still", {"HeadGesturePivot": {"rotation": 0.0, "y": 0}})
        self.add_anim("HeadGest_nod", 64, {
            "HeadGesturePivot": {
                "rotation": [(0, 0, "cubic"), (16, deg(-4.5), "cubic"), (32, deg(1.5), "cubic"), (48, deg(-3.5), "cubic"), (64, 0, "linear")],
                "y": [(0, 0, "cubic"), (16, 7, "cubic"), (32, -2, "cubic"), (48, 5, "cubic"), (64, 0, "linear")],
            }
        }, loop="loop")
        self.add_anim("HeadGest_think_tilt", 120, {
            "HeadGesturePivot": {
                "rotation": [(0, deg(5.5), "cubic"), (60, deg(8.0), "cubic"), (120, deg(5.5), "linear")],
                "y": [(0, -2, "cubic"), (60, -4, "cubic"), (120, -2, "linear")],
            }
        }, loop="loop")
        self.add_anim("HeadGest_speak_bob", 72, {
            "HeadGesturePivot": {
                "rotation": [(0, 0, "cubic"), (18, deg(-2.8), "cubic"), (38, deg(2.2), "cubic"), (56, deg(-1.8), "cubic"), (72, 0, "linear")],
                "y": [(0, 0, "cubic"), (18, 4, "cubic"), (38, -3, "cubic"), (56, 3, "cubic"), (72, 0, "linear")],
            }
        }, loop="loop")

        # ===================================================================
        # LAYER 4: EYE GAZE JOYSTICK (`lookX` [-1..1], `lookY` [-1..1])
        # Clamped safely inside both clipped sclera ovals!
        # Frame 0 = -1 (Left / Down), Frame 30 = 0 (Neutral!), Frame 60 = +1 (Right / Up)
        # ===================================================================
        self.add_anim("EyeGazeX_Sweep", 60, {
            "LeftPupilGazePivot":  {"x": [(0, -22, "linear"), (30, 0, "linear"), (60, 10, "linear")]},
            "RightPupilGazePivot": {"x": [(0, -28, "linear"), (30, 0, "linear"), (60, 14, "linear")]},
        })
        self.add_anim("EyeGazeY_Sweep", 60, {
            "LeftPupilGazePivot":  {"y": [(0, 22, "linear"), (30, 0, "linear"), (60, -10, "linear")]},
            "RightPupilGazePivot": {"y": [(0, 26, "linear"), (30, 0, "linear"), (60, -12, "linear")]},
        })

        # ===================================================================
        # LAYER 5a & 5b: EYE OPENNESS (`eyeOpen` 0..1) + NATURAL & TRIGGERED BLINK!
        # Default eyeOpen=1 -> y=0 (exact Round 3 ~21% pensive upper-lid droop!)
        # eyeOpen=0 -> lids meet cleanly in the center of the mauve eye rings!
        # ===================================================================
        self.add_pose("EyeOpen_Closed", {
            "LeftUpperEyelidOpen":  {"y": 72},
            "RightUpperEyelidOpen": {"y": 80},
            "LeftLowerEyelidOpen":  {"y": -8},
            "RightLowerEyelidOpen": {"y": -10},
        })
        self.add_pose("EyeOpen_Full", {
            "LeftUpperEyelidOpen":  {"y": 0},
            "RightUpperEyelidOpen": {"y": 0},
            "LeftLowerEyelidOpen":  {"y": 0},
            "RightLowerEyelidOpen": {"y": 0},
        })

        self.add_pose("Blink_Still", {
            "LeftUpperEyelidBlink":  {"y": 0},
            "RightUpperEyelidBlink": {"y": 0},
        })
        # One-shot crisp natural 10-frame (~165ms) blink!
        self.add_anim("Blink_OneShot", 10, {
            "LeftUpperEyelidBlink":  {"y": [(0, 0, "cubic"), (4, 74, "cubic"), (6, 74, "cubic"), (10, 0, "linear")]},
            "RightUpperEyelidBlink": {"y": [(0, 0, "cubic"), (4, 84, "cubic"), (6, 84, "cubic"), (10, 0, "linear")]},
        }, loop="oneShot")
        # Periodic auto-blink every ~4.0 seconds (240 frames)
        self.add_anim("Blink_AutoLoop", 240, {
            "LeftUpperEyelidBlink":  {"y": [(0, 0, "hold"), (224, 0, "cubic"), (228, 74, "cubic"), (230, 74, "cubic"), (235, 0, "hold"), (240, 0, "linear")]},
            "RightUpperEyelidBlink": {"y": [(0, 0, "hold"), (224, 0, "cubic"), (228, 84, "cubic"), (230, 84, "cubic"), (235, 0, "hold"), (240, 0, "linear")]},
        }, loop="loop")

        # ===================================================================
        # LAYER 6a: ALL 15 FACIAL EXPRESSIONS (`EmotionLayer`)
        # Owned nodes: LeftEyebrowPivot, RightEyebrowPivot, ForeheadWrinklePivot,
        #   LeftUpperEyelidEmotion, RightUpperEyelidEmotion, LeftLowerEyelidEmotion, RightLowerEyelidEmotion,
        #   LeftHappyEyeArc, RightHappyEyeArc, LeftPupilEmotionPivot, RightPupilEmotionPivot,
        #   MouthEmotionPivot, CheekBlushFX
        # ===================================================================
        def expr_pose(
            lb_y=0, lb_r=0, rb_y=0, rb_r=0,
            fw_y=0, fw_sy=1.0, fw_op=1.0,
            lul_y=0, lul_r=0, rul_y=0, rul_r=0,
            lll_y=0, rll_y=0, happy_op=0.0,
            lp_x=0, lp_y=0, lp_s=1.0, rp_x=0, rp_y=0, rp_s=1.0,
            m_x=0, m_y=0, m_r=0, m_sx=1.0, m_sy=1.0, blush=0.0,
            em_mouth="EM_neutral",
        ):
            return {
                "LeftEyebrowPivot":       {"x": 0, "y": lb_y, "rotation": deg(lb_r)},
                "RightEyebrowPivot":      {"x": 0, "y": rb_y, "rotation": deg(rb_r)},
                "ForeheadWrinklePivot":   {"y": fw_y, "scaleY": fw_sy, "opacity": fw_op},
                "LeftUpperEyelidEmotion": {"y": lul_y, "rotation": deg(lul_r)},
                "RightUpperEyelidEmotion":{"y": rul_y, "rotation": deg(rul_r)},
                "LeftLowerEyelidEmotion": {"y": lll_y},
                "RightLowerEyelidEmotion":{"y": rll_y},
                "LeftHappyEyeArc":        {"opacity": happy_op},
                "RightHappyEyeArc":       {"opacity": happy_op},
                "LeftPupilEmotionPivot":  {"x": lp_x, "y": lp_y, "scaleX": lp_s, "scaleY": lp_s},
                "RightPupilEmotionPivot": {"x": rp_x, "y": rp_y, "scaleX": rp_s, "scaleY": rp_s},
                "MouthEmotionPivot":      {"x": m_x, "y": m_y, "rotation": deg(m_r), "scaleX": m_sx, "scaleY": m_sy},
                "EmotionMouthSolo":       {"activeComponentId": em_mouth},
                "CheekBlushFX":           {"opacity": blush},
            }

        # Exact 15 expressions from reference sheet 12_28_06 AM.png while preserving #1 Original identity!
        expressions = {
            "neutral":           expr_pose(em_mouth="EM_neutral"),  # 100% locked Round 3 neutral!
            "happy":             expr_pose(lb_y=-10, lb_r=-6, rb_y=-10, rb_r=6, fw_y=-8, fw_sy=0.7, fw_op=0.55,
                                           lul_y=-10, rul_y=-10, lll_y=-10, rll_y=-12, m_y=-2, m_sx=1.04, m_sy=1.02,
                                           blush=0.72, em_mouth="EM_smile_warm"),
            "curious":           expr_pose(lb_y=3, lb_r=5, rb_y=-15, rb_r=-8, fw_y=-5, fw_sy=0.95,
                                           lul_y=-6, rul_y=-16, m_x=2, m_r=-3, blush=0.0, em_mouth="EM_curious_smirk"),
            "thinking":          expr_pose(lb_y=6, lb_r=10, rb_y=-9, rb_r=-6, fw_y=4, fw_sy=1.15,
                                           lul_y=6, rul_y=-4, lll_y=-6, rll_y=-6, lp_y=-7, rp_y=-8,
                                           m_x=4, m_r=4, m_sx=0.94, em_mouth="EM_pensive"),
            "confused":          expr_pose(lb_y=7, lb_r=11, rb_y=-13, rb_r=-10, fw_y=3, fw_sy=1.20,
                                           lul_y=8, lul_r=5, rul_y=-12, rul_r=-4, m_x=-2, m_y=2, m_r=6,
                                           em_mouth="EM_concerned"),
            "surprised":         expr_pose(lb_y=-20, lb_r=-10, rb_y=-22, rb_r=10, fw_y=-16, fw_sy=0.55, fw_op=0.5,
                                           lul_y=-26, rul_y=-28, lp_s=0.86, rp_s=0.86, m_y=2, m_sx=1.0, m_sy=1.08,
                                           em_mouth="EM_surprised_o"),
            "concerned":         expr_pose(lb_y=-6, lb_r=-16, rb_y=-6, rb_r=16, fw_y=-4, fw_sy=1.15,
                                           lul_y=6, lul_r=-10, rul_y=6, rul_r=10, lll_y=-4, rll_y=-4, m_y=3,
                                           em_mouth="EM_concerned"),
            "excited":           expr_pose(lb_y=-16, lb_r=-8, rb_y=-18, rb_r=8, fw_y=-14, fw_sy=0.6, fw_op=0.45,
                                           lul_y=-22, rul_y=-24, lll_y=-8, rll_y=-8, lp_s=1.08, rp_s=1.08,
                                           m_y=-1, m_sx=1.04, m_sy=1.06, blush=0.85, em_mouth="EM_smile_grin"),
            "realization":       expr_pose(lb_y=-18, lb_r=-6, rb_y=-20, rb_r=6, fw_y=-14, fw_sy=0.65, fw_op=0.55,
                                           lul_y=-24, rul_y=-26, lp_y=-5, rp_y=-6, m_y=1, m_sx=1.02, m_sy=1.04,
                                           blush=0.45, em_mouth="EM_open_aha"),
            "encouraging":       expr_pose(lb_y=-9, lb_r=-8, rb_y=-10, rb_r=8, fw_y=-8, fw_sy=0.75, fw_op=0.6,
                                           lul_y=-6, rul_y=-6, lll_y=-12, rll_y=-14, m_y=-2, m_r=-2,
                                           blush=0.58, em_mouth="EM_smile_warm"),
            "proud":             expr_pose(lb_y=-12, lb_r=-6, rb_y=-12, rb_r=6, fw_y=-9, fw_sy=0.7, fw_op=0.48,
                                           lul_y=-24, rul_y=-26, happy_op=1.0, m_y=-2, m_sx=1.02, m_sy=1.0,
                                           blush=0.82, em_mouth="EM_smile_grin"),
            "focused":           expr_pose(lb_y=10, lb_r=14, rb_y=10, rb_r=-14, fw_y=7, fw_sy=1.25,
                                           lul_y=12, lul_r=8, rul_y=12, rul_r=-8, lll_y=-8, rll_y=-8,
                                           m_y=1, m_sx=0.92, m_sy=0.96, em_mouth="EM_pensive"),
            "listening":         expr_pose(lb_y=-8, lb_r=-4, rb_y=-8, rb_r=4, fw_y=-5, fw_sy=0.85, fw_op=0.75,
                                           lul_y=-10, rul_y=-10, m_y=-1, em_mouth="EM_curious_smirk"),
            "skeptical":         expr_pose(lb_y=8, lb_r=6, rb_y=-14, rb_r=-6, fw_y=2, fw_sy=1.1,
                                           lul_y=12, rul_y=-6, lll_y=-8, rll_y=-4, m_x=3, m_r=5, m_sx=0.94,
                                           em_mouth="EM_pensive"),
            "gentle_correction": expr_pose(lb_y=-5, lb_r=-11, rb_y=-7, rb_r=11, fw_y=-4, fw_sy=0.9, fw_op=0.7,
                                           lul_y=2, lul_r=-5, rul_y=2, rul_r=5, lll_y=-6, rll_y=-6,
                                           m_x=2, m_y=-1, m_r=-3, m_sx=0.96, blush=0.35, em_mouth="EM_smile_warm"),
        }
        for ename, ep in expressions.items():
            self.add_pose(f"Expr_{ename}", ep)

        # ===================================================================
        # LAYER 6b: CONTINUOUS SMILE INTENSITY (`smileIntensity` [0..1])
        # Owned nodes: MouthSmilePivot, SmileCornerLift
        # ===================================================================
        self.add_pose("Smile_0", {
            "MouthSmilePivot": {"y": 0, "scaleX": 1.0, "scaleY": 1.0},
            "SmileCornerLift": {"opacity": 0.0},
        })
        self.add_pose("Smile_100", {
            "MouthSmilePivot": {"y": -3.5, "scaleX": 1.24, "scaleY": 1.04},
            "SmileCornerLift": {"opacity": 1.0},
        })

        # ===================================================================
        # LAYER 7a & 7b: SPEECH VISEMES (`MouthVisemeSolo`) + `speaking` LOOP + `mouthOpen` [0..1]
        # ===================================================================
        for vname in MOUTH_SHAPES:
            self.add_pose(f"Viseme_{vname}", {
                "MouthVisemeSolo": {"activeComponentId": f"V_{vname}"},
                "MouthSpeakBouncePivot": {"y": 0, "scaleY": 1.0},
            })

        # Autonomous lively speaking cycle when `speaking == true` (60 frames = 1.0s natural syllables!)
        self.add_anim("Speaking_AutoCycle", 60, {
            "MouthVisemeSolo": {
                "activeComponentId": [
                    (0,  "V_speak_slight", "hold"),
                    (8,  "V_aa",           "hold"),
                    (16, "V_ee",           "hold"),
                    (24, "V_mbp",          "hold"),
                    (30, "V_oo",           "hold"),
                    (38, "V_l",            "hold"),
                    (46, "V_fv",           "hold"),
                    (52, "V_speak_slight", "hold"),
                ]
            },
            "MouthSpeakBouncePivot": {
                "y": [(0, 0, "cubic"), (8, 3, "cubic"), (24, 0, "cubic"), (30, 2.5, "cubic"), (46, 0.5, "cubic"), (60, 0, "linear")],
                "scaleY": [(0, 1.0, "cubic"), (8, 1.08, "cubic"), (24, 0.96, "cubic"), (30, 1.06, "cubic"), (60, 1.0, "linear")],
            },
        }, loop="loop")

        # Continuous mouthOpen [0..1]
        self.add_pose("MouthOpen_0",   {"MouthOpenPivot": {"y": 0, "scaleY": 1.0}})
        self.add_pose("MouthOpen_100", {"MouthOpenPivot": {"y": 5, "scaleY": 1.42}})

        # ===================================================================
        # LAYER 8: ALL 15 HAND & ARM GESTURES (`GestureLayer`)
        # Owned nodes: LeftArmModeSolo, RightArmModeSolo,
        #   HoldApple pivots (LeftShoulderPivot, LeftElbowPivot, LeftWristPivot,
        #                     RightShoulderPivot, RightElbowPivot, RightWristPivot),
        #   Articulated GestureArm pivots (LeftGestShoulder, LeftGestElbow, LeftGestWrist, LeftHandSolo,
        #                                  RightGestShoulder, RightGestElbow, RightGestWrist, RightHandSolo),
        #   ApplePropPivot
        # ===================================================================
        def gest_pose(
            la_mode="LA_GestureArm", ra_mode="RA_GestureArm",
            # HoldApple pivots (used in none, present_object, demonstrate_idea)
            ls_x=0, ls_y=0, ls_r=0, le_r=0, lw_r=0,
            rs_x=0, rs_y=0, rs_r=0, re_r=0, rw_r=0,
            # Articulated GestureArm pivots (Left points LEFT so +deg=UP, -deg=DOWN; Right points RIGHT so -deg=UP, +deg=DOWN)
            lgs_x=0, lgs_y=0, lgs_r=-68, lge_r=-14, lgw_r=0, lh="LH_Relaxed",
            rgs_x=-10, rgs_y=6, rgs_r=64, rge_r=18, rgw_r=0, rh="RH_Relaxed",
            ap_x=0, ap_y=28, ap_r=0, ap_s=0.4, ap_op=0.0,
        ):
            return {
                "LeftArmModeSolo":    {"activeComponentId": la_mode},
                "RightArmModeSolo":   {"activeComponentId": ra_mode},
                "LeftShoulderPivot":  {"x": ls_x, "y": ls_y, "rotation": deg(ls_r)},
                "LeftElbowPivot":     {"rotation": deg(le_r)},
                "LeftWristPivot":     {"rotation": deg(lw_r)},
                "RightShoulderPivot": {"x": rs_x, "y": rs_y, "rotation": deg(rs_r)},
                "RightElbowPivot":    {"rotation": deg(re_r)},
                "RightWristPivot":    {"rotation": deg(rw_r)},
                "LeftGestShoulder":   {"x": lgs_x, "y": lgs_y, "rotation": deg(lgs_r)},
                "LeftGestElbow":      {"rotation": deg(lge_r)},
                "LeftGestWrist":      {"rotation": deg(lgw_r)},
                "LeftHandSolo":       {"activeComponentId": lh},
                "RightGestShoulder":  {"x": rgs_x, "y": rgs_y, "rotation": deg(rgs_r)},
                "RightGestElbow":     {"rotation": deg(rge_r)},
                "RightGestWrist":     {"rotation": deg(rgw_r)},
                "RightHandSolo":      {"activeComponentId": rh},
                "ApplePropPivot":     {"x": ap_x, "y": ap_y, "rotation": deg(ap_r), "scaleX": ap_s, "scaleY": ap_s, "opacity": ap_op},
            }

        # 0. none -> 100% LOCKED Approved Round 3 neutral apple-holding pose!
        self.add_pose("Gest_none", gest_pose(
            la_mode="LA_HoldApple", ra_mode="RA_HoldApple",
            ap_x=0, ap_y=0, ap_r=0, ap_s=1.0, ap_op=1.0,
        ))

        # 1. relaxed -> both articulated arms resting comfortably at Newton's sides
        self.add_pose("Gest_relaxed", gest_pose(
            lgs_x=6, lgs_y=6, lgs_r=-66, lge_r=-14, lgw_r=8, lh="LH_Relaxed",
            rgs_x=-14, rgs_y=8, rgs_r=64, rge_r=16, rgw_r=-8, rh="RH_Relaxed",
        ))

        # 2. wave -> cheerful animated waving hand extended clearly outside Newton's left silhouette!
        self.add_anim("Gest_wave", 36, {
            "LeftArmModeSolo":    {"activeComponentId": [(0, "LA_GestureArm", "hold")]},
            "RightArmModeSolo":   {"activeComponentId": [(0, "RA_GestureArm", "hold")]},
            "LeftShoulderPivot":  {"x": [(0, 0, "linear")], "y": [(0, 0, "linear")], "rotation": [(0, 0, "linear")]},
            "LeftElbowPivot":     {"rotation": [(0, 0, "linear")]},
            "LeftWristPivot":     {"rotation": [(0, 0, "linear")]},
            "RightShoulderPivot": {"x": [(0, 0, "linear")], "y": [(0, 0, "linear")], "rotation": [(0, 0, "linear")]},
            "RightElbowPivot":    {"rotation": [(0, 0, "linear")]},
            "RightWristPivot":    {"rotation": [(0, 0, "linear")]},
            "LeftGestShoulder":   {"x": [(0, -4, "linear"), (36, -4, "linear")], "y": [(0, -8, "linear"), (36, -8, "linear")],
                                   "rotation": [(0, deg(18), "cubic"), (18, deg(10), "cubic"), (36, deg(18), "linear")]},
            "LeftGestElbow":      {"rotation": [(0, deg(54), "cubic"), (18, deg(70), "cubic"), (36, deg(54), "linear")]},
            "LeftGestWrist":      {"rotation": [(0, deg(-16), "cubic"), (18, deg(18), "cubic"), (36, deg(-16), "linear")]},
            "LeftHandSolo":       {"activeComponentId": [(0, "LH_Wave", "hold")]},
            "RightGestShoulder":  {"x": [(0, -14, "linear")], "y": [(0, 8, "linear")], "rotation": [(0, deg(64), "linear")]},
            "RightGestElbow":     {"rotation": [(0, deg(16), "linear")]},
            "RightGestWrist":     {"rotation": [(0, deg(-8), "linear")]},
            "RightHandSolo":      {"activeComponentId": [(0, "RH_Relaxed", "hold")]},
            "ApplePropPivot":     {"x": [(0, 0, "linear")], "y": [(0, 28, "linear")], "rotation": [(0, 0, "linear")],
                                   "scaleX": [(0, 0.4, "linear")], "scaleY": [(0, 0.4, "linear")], "opacity": [(0, 0.0, "linear")]},
        }, loop="loop")

        # 3. point_left -> crisp extended left arm pointing boldly straight left!
        self.add_pose("Gest_point_left", gest_pose(
            lgs_x=-4, lgs_y=-4, lgs_r=2, lge_r=-4, lgw_r=2, lh="LH_Point",
            rgs_x=-14, rgs_y=8, rgs_r=64, rge_r=16, rgw_r=-8, rh="RH_Relaxed",
        ))

        # 4. point_right -> crisp extended right arm pointing boldly clear past the right wig silhouette!
        self.add_pose("Gest_point_right", gest_pose(
            lgs_x=6, lgs_y=6, lgs_r=-66, lge_r=-14, lgw_r=8, lh="LH_Relaxed",
            rgs_x=34, rgs_y=-4, rgs_r=-3, rge_r=2, rgw_r=0, rh="RH_Point",
        ))

        # 5. point_up -> classic Newton "Aha!" index finger raised clearly upward!
        self.add_pose("Gest_point_up", gest_pose(
            lgs_x=-2, lgs_y=-10, lgs_r=14, lge_r=58, lgw_r=18, lh="LH_Point",
            rgs_x=-14, rgs_y=8, rgs_r=64, rge_r=16, rgw_r=-8, rh="RH_Relaxed",
        ))

        # 6. point_down -> extended arm & index finger pointing clearly down-left!
        self.add_pose("Gest_point_down", gest_pose(
            lgs_x=-2, lgs_y=6, lgs_r=-38, lge_r=-14, lgw_r=-10, lh="LH_Point",
            rgs_x=-14, rgs_y=8, rgs_r=64, rge_r=16, rgw_r=-8, rh="RH_Relaxed",
        ))

        # 7. open_palm -> warm explaining open palm reaching out to the left!
        self.add_pose("Gest_open_palm", gest_pose(
            lgs_x=-4, lgs_y=-2, lgs_r=-16, lge_r=24, lgw_r=6, lh="LH_OpenPalm",
            rgs_x=-14, rgs_y=8, rgs_r=64, rge_r=16, rgw_r=-8, rh="RH_Relaxed",
        ))

        # 8. thumbs_up -> bold approving thumbs-up raised out on the left!
        self.add_pose("Gest_thumbs_up", gest_pose(
            lgs_x=-4, lgs_y=-4, lgs_r=-14, lge_r=26, lgw_r=-10, lh="LH_ThumbsUp",
            rgs_x=-14, rgs_y=8, rgs_r=64, rge_r=16, rgw_r=-8, rh="RH_Relaxed",
        ))

        # 9. hand_on_chin -> classic Newton thinking pose (folded right forearm rising cleanly to cradle chin pouch!)
        self.add_pose("Gest_hand_on_chin", gest_pose(
            lgs_x=6, lgs_y=6, lgs_r=-66, lge_r=-14, lgw_r=8, lh="LH_Relaxed",
            rgs_x=-44, rgs_y=-14, rgs_r=126, rge_r=-216, rgw_r=-10, rh="RH_ChinRest",
        ))

        # 10. shrug -> both open palms raised wide outward inquisitively!
        self.add_pose("Gest_shrug", gest_pose(
            lgs_x=-4, lgs_y=-6, lgs_r=-22, lge_r=38, lgw_r=12, lh="LH_OpenPalm",
            rgs_x=2, rgs_y=-6, rgs_r=22, rge_r=-38, rgw_r=-12, rh="RH_OpenPalm",
        ))

        # 11. fist_pump -> animated victorious double fist pump!
        self.add_anim("Gest_fist_pump", 32, {
            "LeftArmModeSolo":    {"activeComponentId": [(0, "LA_GestureArm", "hold")]},
            "RightArmModeSolo":   {"activeComponentId": [(0, "RA_GestureArm", "hold")]},
            "LeftShoulderPivot":  {"x": [(0, 0, "linear")], "y": [(0, 0, "linear")], "rotation": [(0, 0, "linear")]},
            "LeftElbowPivot":     {"rotation": [(0, 0, "linear")]},
            "LeftWristPivot":     {"rotation": [(0, 0, "linear")]},
            "RightShoulderPivot": {"x": [(0, 0, "linear")], "y": [(0, 0, "linear")], "rotation": [(0, 0, "linear")]},
            "RightElbowPivot":    {"rotation": [(0, 0, "linear")]},
            "RightWristPivot":    {"rotation": [(0, 0, "linear")]},
            "LeftGestShoulder":   {"x": [(0, -4, "linear"), (32, -4, "linear")],
                                   "y": [(0, -4, "cubic"), (14, -18, "cubic"), (32, -4, "linear")],
                                   "rotation": [(0, deg(8), "cubic"), (14, deg(28), "cubic"), (32, deg(8), "linear")]},
            "LeftGestElbow":      {"rotation": [(0, deg(58), "cubic"), (14, deg(48), "cubic"), (32, deg(58), "linear")]},
            "LeftGestWrist":      {"rotation": [(0, deg(-12), "linear"), (32, deg(-12), "linear")]},
            "LeftHandSolo":       {"activeComponentId": [(0, "LH_Fist", "hold")]},
            "RightGestShoulder":  {"x": [(0, 4, "linear"), (32, 4, "linear")],
                                   "y": [(0, -4, "cubic"), (14, -18, "cubic"), (32, -4, "linear")],
                                   "rotation": [(0, deg(-8), "cubic"), (14, deg(-28), "cubic"), (32, deg(-8), "linear")]},
            "RightGestElbow":     {"rotation": [(0, deg(-58), "cubic"), (14, deg(-48), "cubic"), (32, deg(-58), "linear")]},
            "RightGestWrist":     {"rotation": [(0, deg(12), "linear"), (32, deg(12), "linear")]},
            "RightHandSolo":      {"activeComponentId": [(0, "RH_Fist", "hold")]},
            "ApplePropPivot":     {"x": [(0, 0, "linear")], "y": [(0, 28, "linear")], "rotation": [(0, 0, "linear")],
                                   "scaleX": [(0, 0.4, "linear")], "scaleY": [(0, 0.4, "linear")], "opacity": [(0, 0.0, "linear")]},
        }, loop="loop")

        # 12. present_object -> proudly holding the bitten green apple lifted forward!
        self.add_pose("Gest_present_object", gest_pose(
            la_mode="LA_HoldApple", ra_mode="RA_HoldApple",
            ls_x=-10, ls_y=-16, ls_r=14, le_r=-10, lw_r=-6,
            rs_x=-4, rs_y=-16, rs_r=-8, re_r=8, rw_r=6,
            ap_x=-6, ap_y=-20, ap_r=-6, ap_s=1.12, ap_op=1.0,
        ))

        # 13. demonstrate_idea -> left hand cradles the green apple while right arm points proudly clear outside right wig!
        self.add_pose("Gest_demonstrate_idea", gest_pose(
            la_mode="LA_HoldApple", ra_mode="RA_GestureArm",
            ls_x=-4, ls_y=-8, ls_r=8, le_r=-6, lw_r=-4,
            rgs_x=42, rgs_y=-6, rgs_r=-6, rge_r=-56, rgw_r=-22, rh="RH_Point",
            ap_x=-6, ap_y=-10, ap_r=-4, ap_s=1.06, ap_op=1.0,
        ))

        # 14. encourage -> warm inviting open hands welcoming the student!
        self.add_pose("Gest_encourage", gest_pose(
            lgs_x=-4, lgs_y=0, lgs_r=-28, lge_r=28, lgw_r=8, lh="LH_OpenPalm",
            rgs_x=2, rgs_y=0, rgs_r=28, rge_r=-28, rgw_r=-8, rh="RH_OpenPalm",
        ))

        # ===================================================================
        # LAYER 9: EFFECTS LAYER (`RealizationFX` & `CelebrationFX`)
        # ===================================================================
        self.add_pose("FX_Off", {
            "RealizationFX": {"opacity": 0.0, "y": 14, "scaleX": 0.65, "scaleY": 0.65},
            "CelebrationFX": {"opacity": 0.0, "y": 16, "scaleX": 0.70, "scaleY": 0.70, "rotation": 0.0},
        })
        self.add_anim("FX_Realization", 60, {
            "RealizationFX": {
                "opacity": [(0, 1.0, "linear"), (60, 1.0, "linear")],
                "y": [(0, -4, "cubic"), (30, -12, "cubic"), (60, -4, "linear")],
                "scaleX": [(0, 0.96, "cubic"), (30, 1.08, "cubic"), (60, 0.96, "linear")],
                "scaleY": [(0, 0.96, "cubic"), (30, 1.08, "cubic"), (60, 0.96, "linear")],
            },
            "CelebrationFX": {"opacity": [(0, 0.0, "linear")], "y": [(0, 16, "linear")],
                              "scaleX": [(0, 0.7, "linear")], "scaleY": [(0, 0.7, "linear")], "rotation": [(0, 0.0, "linear")]},
        }, loop="loop")
        self.add_anim("FX_Celebration", 48, {
            "RealizationFX": {"opacity": [(0, 0.0, "linear")], "y": [(0, 14, "linear")],
                              "scaleX": [(0, 0.65, "linear")], "scaleY": [(0, 0.65, "linear")]},
            "CelebrationFX": {
                "opacity": [(0, 0.2, "cubic"), (12, 1.0, "cubic"), (36, 0.95, "cubic"), (48, 0.2, "linear")],
                "y": [(0, 8, "cubic"), (24, -14, "cubic"), (48, 8, "linear")],
                "scaleX": [(0, 0.85, "cubic"), (24, 1.12, "cubic"), (48, 0.85, "linear")],
                "scaleY": [(0, 0.85, "cubic"), (24, 1.12, "cubic"), (48, 0.85, "linear")],
                "rotation": [(0, deg(-4), "cubic"), (24, deg(4), "cubic"), (48, deg(-4), "linear")],
            },
        }, loop="loop")

    # -----------------------------------------------------------------------
    # Emit Joysticks (Artboard children, bound directly to [-1, 1] ViewModel props!)
    # -----------------------------------------------------------------------
    def emit_joysticks_xml(self) -> str:
        j_head = self.alloc_id()
        j_gaze = self.alloc_id()
        return "\n".join([
            f'        <Joystick x="0" y="0" posX="140" posY="120" width="80" height="80" '
            f'xId="{self.anim_ids["HeadTurnX_Sweep"]}" yId="{self.anim_ids["HeadTurnY_Sweep"]}" '
            f'name="HeadPerspectiveJoystick" id="{j_head}">',
            f'            <DataBindContext sourcePathIds="{self.src_path("headTurnX")}" propertyKey="299" converterId="{self.conv_smooth_id}"/>',
            f'            <DataBindContext sourcePathIds="{self.src_path("headTurnY")}" propertyKey="300" converterId="{self.conv_smooth_id}"/>',
            f'        </Joystick>',
            f'        <Joystick x="0" y="0" posX="260" posY="120" width="80" height="80" '
            f'xId="{self.anim_ids["EyeGazeX_Sweep"]}" yId="{self.anim_ids["EyeGazeY_Sweep"]}" '
            f'name="EyeGazeJoystick" id="{j_gaze}">',
            f'            <DataBindContext sourcePathIds="{self.src_path("lookX")}" propertyKey="299" converterId="{self.conv_smooth_id}"/>',
            f'            <DataBindContext sourcePathIds="{self.src_path("lookY")}" propertyKey="300" converterId="{self.conv_smooth_id}"/>',
            f'        </Joystick>',
        ])

    # -----------------------------------------------------------------------
    # Emit Complete Multi-Layer StateMachine (`CharacterController`)
    # -----------------------------------------------------------------------
    def emit_state_machine_xml(self) -> str:
        layers: List[str] = []

        # Helper for clean Enum-driven StateMachineLayer
        def build_enum_layer(layer_name: str, prop_name: str, enum_name: str, values: List[str],
                             anim_prefix: str, trans_ms: int = 160,
                             extra_any_transitions: Optional[List[str]] = None,
                             extra_states: Optional[List[str]] = None,
                             extra_cond_fn=None) -> str:
            lid = self.alloc_id()
            any_id = self.alloc_id(); exit_id = self.alloc_id(); entry_id = self.alloc_id()
            sids = {v: self.alloc_id() for v in values}
            any_trans: List[str] = []
            if extra_any_transitions:
                any_trans.extend(extra_any_transitions)
            for v in values:
                conds = [self.cond_enum(prop_name, enum_name, v, ind="                        ")]
                if extra_cond_fn:
                    conds.extend(extra_cond_fn(v))
                cond_block = "\n".join(conds)
                any_trans.append(
                    f'                    <StateTransition stateToId="{sids[v]}" duration="{trans_ms}" enableEarlyExit="true">\n'
                    f'{cond_block}\n'
                    f'                    </StateTransition>'
                )
            state_lines: List[str] = []
            for idx, v in enumerate(values):
                sx = 180 + (idx % 5) * 180
                sy = (idx // 5) * 110
                state_lines.append(f'                <AnimationState x="{sx}" y="{sy}" animationId="{self.anim_ids[anim_prefix + v]}" id="{sids[v]}"/>')
            if extra_states:
                state_lines.extend(extra_states)
            return "\n".join([
                f'            <StateMachineLayer name="{layer_name}" id="{lid}">',
                f'                <AnyState x="220" y="-140" id="{any_id}">',
                *any_trans,
                f'                </AnyState>',
                f'                <ExitState x="440" y="-140" id="{exit_id}"/>',
                f'                <EntryState x="0" y="0" id="{entry_id}">',
                f'                    <StateTransition stateToId="{sids[values[0]]}"/>',
                f'                </EntryState>',
                *state_lines,
                f'            </StateMachineLayer>',
            ])

        # Helper for clean 1D BlendState Layer
        def build_blend1d_layer(layer_name: str, prop_name: str, conv_id: str, stops: List[Tuple[int, str]]) -> str:
            lid = self.alloc_id()
            any_id = self.alloc_id(); exit_id = self.alloc_id(); entry_id = self.alloc_id(); bid = self.alloc_id()
            anims = "\n".join(
                f'                    <BlendAnimation1D animationId="{self.anim_ids[aname]}" value="{val}"/>'
                for val, aname in stops
            )
            return "\n".join([
                f'            <StateMachineLayer name="{layer_name}" id="{lid}">',
                f'                <AnyState x="200" y="-120" id="{any_id}"/>',
                f'                <ExitState x="420" y="-120" id="{exit_id}"/>',
                f'                <EntryState x="0" y="0" id="{entry_id}">',
                f'                    <StateTransition stateToId="{bid}"/>',
                f'                </EntryState>',
                f'                <BlendState1DViewModel x="220" y="0" id="{bid}">',
                f'                    <BindablePropertyNumber>',
                f'                        <DataBindContext sourcePathIds="{self.src_path(prop_name)}" propertyKey="636" converterId="{conv_id}"/>',
                f'                    </BindablePropertyNumber>',
                anims,
                f'                </BlendState1DViewModel>',
                f'            </StateMachineLayer>',
            ])

        # --- LAYER 1: BaseBodyLayer (9 mutually-exclusive activities) ---
        layers.append(build_enum_layer("BaseBodyLayer", "activity", "Activity", ACTIVITIES, "Act_", trans_ms=180))

        # --- LAYER 1c: CelebrateTriggerLayer (non-colliding one-shot hop on BodyCelebratePivot!) ---
        ct_id = self.alloc_id(); ct_any = self.alloc_id(); ct_exit = self.alloc_id(); ct_entry = self.alloc_id()
        ct_still = self.alloc_id(); ct_hop = self.alloc_id()
        layers.append("\n".join([
            f'            <StateMachineLayer name="CelebrateTriggerLayer" id="{ct_id}">',
            f'                <AnyState x="220" y="-140" id="{ct_any}">',
            f'                    <StateTransition stateToId="{ct_hop}" duration="40" enableEarlyExit="true">',
            self.cond_trigger("celebrate", ind="                        "),
            self.cond_bool("reducedMotion", False, ind="                        "),
            f'                    </StateTransition>',
            f'                </AnyState>',
            f'                <ExitState x="440" y="-140" id="{ct_exit}"/>',
            f'                <EntryState x="0" y="0" id="{ct_entry}"><StateTransition stateToId="{ct_still}"/></EntryState>',
            f'                <AnimationState x="180" y="0" animationId="{self.anim_ids["Celebrate_Still"]}" id="{ct_still}"/>',
            f'                <AnimationState x="380" y="0" animationId="{self.anim_ids["Act_celebrate_oneshot"]}" reset="true" id="{ct_hop}">',
            f'                    <StateTransition stateToId="{ct_still}" duration="60" enableExitTime="true" exitTimeIsPercetange="true" exitTime="100"/>',
            f'                </AnimationState>',
            f'            </StateMachineLayer>',
        ]))

        # --- LAYER 1b: IdleBreathLayer (energy 0..1 blend vs reducedMotion=true still!) ---
        lb_id = self.alloc_id(); lb_any = self.alloc_id(); lb_exit = self.alloc_id(); lb_entry = self.alloc_id()
        lb_blend = self.alloc_id(); lb_still = self.alloc_id()
        layers.append("\n".join([
            f'            <StateMachineLayer name="IdleBreathLayer" id="{lb_id}">',
            f'                <AnyState x="220" y="-140" id="{lb_any}"/>',
            f'                <ExitState x="440" y="-140" id="{lb_exit}"/>',
            f'                <EntryState x="0" y="0" id="{lb_entry}"><StateTransition stateToId="{lb_blend}"/></EntryState>',
            f'                <BlendState1DViewModel x="200" y="0" id="{lb_blend}">',
            f'                    <BindablePropertyNumber><DataBindContext sourcePathIds="{self.src_path("energy")}" propertyKey="636" converterId="{self.conv_0_1_id}"/></BindablePropertyNumber>',
            f'                    <BlendAnimation1D animationId="{self.anim_ids["Breath_calm"]}" value="0"/>',
            f'                    <BlendAnimation1D animationId="{self.anim_ids["Breath_lively"]}" value="100"/>',
            f'                    <StateTransition stateToId="{lb_still}" duration="160" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", True, ind="                        "),
            f'                    </StateTransition>',
            f'                </BlendState1DViewModel>',
            f'                <AnimationState x="420" y="0" animationId="{self.anim_ids["Breath_still"]}" id="{lb_still}">',
            f'                    <StateTransition stateToId="{lb_blend}" duration="160" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            f'                    </StateTransition>',
            f'                </AnimationState>',
            f'            </StateMachineLayer>',
        ]))

        # --- LAYER 3a & 3b: HeadTiltBlendLayer & BodyLeanBlendLayer ---
        layers.append(build_blend1d_layer("HeadTiltBlendLayer", "headTilt", self.conv_neg1_id, [
            (0, "HeadTilt_Left"), (50, "HeadTilt_Zero"), (100, "HeadTilt_Right")
        ]))
        layers.append(build_blend1d_layer("BodyLeanBlendLayer", "bodyLean", self.conv_neg1_id, [
            (0, "BodyLean_Left"), (50, "BodyLean_Zero"), (100, "BodyLean_Right")
        ]))

        # --- LAYER 3c: HeadGestureLayer (activity-aligned subtle nods/tilts, paused in reducedMotion!) ---
        hg_id = self.alloc_id(); hg_any = self.alloc_id(); hg_exit = self.alloc_id(); hg_entry = self.alloc_id()
        hg_still = self.alloc_id(); hg_nod = self.alloc_id(); hg_think = self.alloc_id(); hg_speak = self.alloc_id()
        layers.append("\n".join([
            f'            <StateMachineLayer name="HeadGestureLayer" id="{hg_id}">',
            f'                <AnyState x="220" y="-140" id="{hg_any}">',
            f'                    <StateTransition stateToId="{hg_still}" duration="180" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", True, ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_nod}" duration="200" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "listening", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_nod}" duration="200" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "encouraging", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_think}" duration="220" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "thinking", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_speak}" duration="200" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "speaking", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_speak}" duration="200" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "explaining", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_still}" duration="180" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "idle", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_still}" duration="180" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "celebrating", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_still}" duration="180" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "entering", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{hg_still}" duration="180" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "exiting", ind="                        "),
            f'                    </StateTransition>',
            f'                </AnyState>',
            f'                <ExitState x="440" y="-140" id="{hg_exit}"/>',
            f'                <EntryState x="0" y="0" id="{hg_entry}"><StateTransition stateToId="{hg_still}"/></EntryState>',
            f'                <AnimationState x="180" y="0" animationId="{self.anim_ids["HeadGest_still"]}" id="{hg_still}"/>',
            f'                <AnimationState x="360" y="0" animationId="{self.anim_ids["HeadGest_nod"]}" id="{hg_nod}"/>',
            f'                <AnimationState x="540" y="0" animationId="{self.anim_ids["HeadGest_think_tilt"]}" id="{hg_think}"/>',
            f'                <AnimationState x="720" y="0" animationId="{self.anim_ids["HeadGest_speak_bob"]}" id="{hg_speak}"/>',
            f'            </StateMachineLayer>',
        ]))

        # --- LAYER 5a: EyeOpenBlendLayer (`eyeOpen` [0..1]) ---
        layers.append(build_blend1d_layer("EyeOpenBlendLayer", "eyeOpen", self.conv_0_1_id, [
            (0, "EyeOpen_Closed"), (100, "EyeOpen_Full")
        ]))

        # --- LAYER 5b: EyelidBlinkLayer (Auto periodic blink + instant `blink` trigger + `reducedMotion`) ---
        bl_id = self.alloc_id(); bl_any = self.alloc_id(); bl_exit = self.alloc_id(); bl_entry = self.alloc_id()
        bl_auto = self.alloc_id(); bl_still = self.alloc_id(); bl_now = self.alloc_id()
        layers.append("\n".join([
            f'            <StateMachineLayer name="EyelidBlinkLayer" id="{bl_id}">',
            f'                <AnyState x="220" y="-140" id="{bl_any}">',
            f'                    <StateTransition stateToId="{bl_now}" duration="0">',
            self.cond_trigger("blink", ind="                        "),
            f'                    </StateTransition>',
            f'                </AnyState>',
            f'                <ExitState x="440" y="-140" id="{bl_exit}"/>',
            f'                <EntryState x="0" y="0" id="{bl_entry}"><StateTransition stateToId="{bl_auto}"/></EntryState>',
            f'                <AnimationState x="180" y="0" animationId="{self.anim_ids["Blink_AutoLoop"]}" id="{bl_auto}">',
            f'                    <StateTransition stateToId="{bl_still}" duration="60">',
            self.cond_bool("reducedMotion", True, ind="                        "),
            f'                    </StateTransition>',
            f'                </AnimationState>',
            f'                <AnimationState x="380" y="0" animationId="{self.anim_ids["Blink_Still"]}" id="{bl_still}">',
            f'                    <StateTransition stateToId="{bl_auto}" duration="60">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            f'                    </StateTransition>',
            f'                </AnimationState>',
            f'                <AnimationState x="280" y="130" animationId="{self.anim_ids["Blink_OneShot"]}" reset="true" id="{bl_now}">',
            f'                    <StateTransition stateToId="{bl_still}" duration="0" enableExitTime="true" exitTimeIsPercetange="true" exitTime="100">',
            self.cond_bool("reducedMotion", True, ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{bl_auto}" duration="0" enableExitTime="true" exitTimeIsPercetange="true" exitTime="100">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            f'                    </StateTransition>',
            f'                </AnimationState>',
            f'            </StateMachineLayer>',
        ]))

        # --- LAYER 6a: EmotionLayer (All 15 Expressions!) ---
        layers.append(build_enum_layer("EmotionLayer", "emotion", "Emotion", EMOTIONS, "Expr_", trans_ms=170))

        # --- LAYER 6b: SmileIntensityLayer (`smileIntensity` [0..1]) ---
        layers.append(build_blend1d_layer("SmileIntensityLayer", "smileIntensity", self.conv_0_1_id, [
            (0, "Smile_0"), (100, "Smile_100")
        ]))

        # --- LAYER 7a: SpeechVisemeLayer (12 Visemes + Autonomous `speaking=true` cycle!) ---
        speak_sid = self.alloc_id()
        speak_trans = [
            f'                    <StateTransition stateToId="{speak_sid}" duration="40" enableEarlyExit="true">\n'
            f'{self.cond_bool("speaking", True, ind="                        ")}\n'
            f'                    </StateTransition>'
        ]
        speak_state = [
            f'                <AnimationState x="180" y="340" animationId="{self.anim_ids["Speaking_AutoCycle"]}" id="{speak_sid}"/>'
        ]
        layers.append(build_enum_layer(
            "SpeechVisemeLayer", "mouthShape", "MouthShape", MOUTH_SHAPES, "Viseme_", trans_ms=45,
            extra_any_transitions=speak_trans,
            extra_states=speak_state,
            extra_cond_fn=lambda _v: [self.cond_bool("speaking", False, ind="                        ")],
        ))

        # --- LAYER 7b: MouthOpenBlendLayer (`mouthOpen` [0..1]) ---
        layers.append(build_blend1d_layer("MouthOpenBlendLayer", "mouthOpen", self.conv_0_1_id, [
            (0, "MouthOpen_0"), (100, "MouthOpen_100")
        ]))

        # --- LAYER 8: GestureLayer (All 15 Gestures + `reset` trigger!) ---
        layers.append(build_enum_layer("GestureLayer", "gesture", "Gesture", GESTURES, "Gest_", trans_ms=200))

        # --- LAYER 9: EffectsLayer (100% mutually-exclusive guards — zero AnyState loops!) ---
        fx_id = self.alloc_id(); fx_any = self.alloc_id(); fx_exit = self.alloc_id(); fx_entry = self.alloc_id()
        fx_off = self.alloc_id(); fx_real = self.alloc_id(); fx_celeb = self.alloc_id()
        layers.append("\n".join([
            f'            <StateMachineLayer name="EffectsLayer" id="{fx_id}">',
            f'                <AnyState x="220" y="-140" id="{fx_any}">',
            f'                    <StateTransition stateToId="{fx_off}" duration="120" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", True, ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{fx_celeb}" duration="120" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "celebrating", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{fx_real}" duration="160" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "celebrating", op="notEqual", ind="                        "),
            self.cond_enum("emotion", "Emotion", "realization", ind="                        "),
            f'                    </StateTransition>',
            f'                    <StateTransition stateToId="{fx_off}" duration="140" enableEarlyExit="true">',
            self.cond_bool("reducedMotion", False, ind="                        "),
            self.cond_enum("activity", "Activity", "celebrating", op="notEqual", ind="                        "),
            self.cond_enum("emotion", "Emotion", "realization", op="notEqual", ind="                        "),
            f'                    </StateTransition>',
            f'                </AnyState>',
            f'                <ExitState x="440" y="-140" id="{fx_exit}"/>',
            f'                <EntryState x="0" y="0" id="{fx_entry}"><StateTransition stateToId="{fx_off}"/></EntryState>',
            f'                <AnimationState x="180" y="0" animationId="{self.anim_ids["FX_Off"]}" id="{fx_off}"/>',
            f'                <AnimationState x="380" y="0" animationId="{self.anim_ids["FX_Realization"]}" id="{fx_real}"/>',
            f'                <AnimationState x="580" y="0" animationId="{self.anim_ids["FX_Celebration"]}" id="{fx_celeb}"/>',
            f'            </StateMachineLayer>',
        ]))

        return "\n".join([
            f'        <StateMachine name="CharacterController" id="{self.sm_id}">',
            *layers,
            f'        </StateMachine>',
        ])

    # -----------------------------------------------------------------------
    # Emit Root-Level Converters, Custom Enums, and `CharacterViewModel`
    # -----------------------------------------------------------------------
    def emit_root_viewmodel_xml(self) -> str:
        lines: List[str] = [
            f'    <DataConverterRangeMapper minInput="-1" maxInput="1" minOutput="0" maxOutput="100" clampLower="true" clampUpper="true" name="MapNeg1To1_0To100" id="{self.conv_neg1_id}"/>',
            f'    <DataConverterRangeMapper minInput="0" maxInput="1" minOutput="0" maxOutput="100" clampLower="true" clampUpper="true" name="Map0To1_0To100" id="{self.conv_0_1_id}"/>',
            f'    <DataConverterInterpolator interpolationType="linear" duration="0.06" name="SmoothJoystick" id="{self.conv_smooth_id}"/>',
            '',
        ]
        # Custom Enums (key === value exact lowercase protocol strings!)
        for ename, values in [
            ("Activity", ACTIVITIES),
            ("Emotion", EMOTIONS),
            ("Gesture", GESTURES),
            ("MouthShape", MOUTH_SHAPES),
        ]:
            lines.append(f'    <DataEnumCustom name="{ename}" id="{self.enum_ids[ename]}">')
            for v in values:
                lines.append(f'        <DataEnumValue key="{v}" value="{v}" id="{self.enum_val_ids[ename][v]}"/>')
            lines.append('    </DataEnumCustom>')
        lines.append('')

        # CharacterViewModel + Default Instance (`exports="true"` REQUIRED!)
        lines.append(f'    <ViewModel defaultInstanceId="{self.vmi_id}" name="CharacterViewModel" id="{self.vm_id}">')
        # 4 Enum properties
        for pname, ename in [("activity", "Activity"), ("emotion", "Emotion"), ("gesture", "Gesture"), ("mouthShape", "MouthShape")]:
            lines.append(f'        <ViewModelPropertyEnumCustom enumId="{self.enum_ids[ename]}" name="{pname}" id="{self.prop_ids[pname]}"/>')
        # 10 Number properties
        for pname in ["lookX", "lookY", "headTurnX", "headTurnY", "headTilt", "bodyLean", "energy", "eyeOpen", "mouthOpen", "smileIntensity"]:
            lines.append(f'        <ViewModelPropertyNumber name="{pname}" id="{self.prop_ids[pname]}"/>')
        # 2 Boolean properties
        for pname in ["speaking", "reducedMotion"]:
            lines.append(f'        <ViewModelPropertyBoolean name="{pname}" id="{self.prop_ids[pname]}"/>')
        # 3 Trigger properties
        for pname in ["celebrate", "blink", "reset"]:
            lines.append(f'        <ViewModelPropertyTrigger name="{pname}" id="{self.prop_ids[pname]}"/>')

        lines.append(f'        <ViewModelInstance exports="true" name="Default" id="{self.vmi_id}">')
        # Exact neutral defaults!
        for pname, ename, def_val in [
            ("activity", "Activity", "idle"),
            ("emotion", "Emotion", "neutral"),
            ("gesture", "Gesture", "none"),
            ("mouthShape", "MouthShape", "neutral"),
        ]:
            lines.append(f'            <ViewModelInstanceEnum propertyValue="{self.enum_val_ids[ename][def_val]}" viewModelPropertyId="{self.prop_ids[pname]}"/>')
        for pname, def_num in [
            ("lookX", "0"), ("lookY", "0"), ("headTurnX", "0"), ("headTurnY", "0"),
            ("headTilt", "0"), ("bodyLean", "0"), ("energy", "0.5"), ("eyeOpen", "1"),
            ("mouthOpen", "0"), ("smileIntensity", "0"),
        ]:
            lines.append(f'            <ViewModelInstanceNumber propertyValue="{def_num}" viewModelPropertyId="{self.prop_ids[pname]}"/>')
        for pname in ["speaking", "reducedMotion"]:
            lines.append(f'            <ViewModelInstanceBoolean propertyValue="false" viewModelPropertyId="{self.prop_ids[pname]}"/>')
        for pname in ["celebrate", "blink", "reset"]:
            lines.append(f'            <ViewModelInstanceTrigger viewModelPropertyId="{self.prop_ids[pname]}"/>')
        lines.append('        </ViewModelInstance>')
        lines.append('    </ViewModel>')
        return "\n".join(lines)
