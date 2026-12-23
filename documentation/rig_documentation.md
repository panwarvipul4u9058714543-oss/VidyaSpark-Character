# VidyaSpark 2.5D Interactive Character — Rig Documentation

**Asset:** `rive-project/scene.rml` → `exports/runtime/vidyaspark_newton.riv` (`193,029 B` / `188.5 KB`) & `exports/editable/vidyaspark_newton.rev` (`365,744 B` / `357.2 KB`)  
**Artboard:** `Artboard` (`1000 × 1000 px`, transparent backdrop, 100% Native Rive Vector, `0` raster assets)  
**Coordinate Scale:** Source `#1 Original` (`700 × 1000` active art) mapped into `1000 × 1000` Rive artboard via uniform scale factor `0.82` (ref delta `Δ` × `0.82` = artboard px).  
**Current Verification Status:**
- **Checkpoint 1 Neutral Identity (`vidyaspark_newton_neutral.riv`):** QA-Verified (`PASS` 13/13, `#22`)
- **Full Interactive 2.5D Rig (`vidyaspark_newton.riv`, Round 2 `#32`):** **Rig QA Certified (`PASS` 7/7 contact sheets, `#33`, `validation/test-results/rig_qa_report.md`)** — Neutral lock foreground MAE `0.28%`, `0 errors`, `0 warnings`, `problems: []`, all 19 `CharacterViewModel` properties & 51 enum values verified.

---

## 1. Scene Statistics (`rive inspect --summary`)

| Metric | Count | Notes |
|---|---:|---|
| Total Artboard Objects | `11,263` | Zero structural `problems` |
| Root Objects | `99` | `ViewModel` (`1`), `ViewModelInstance` (`1`), `DataEnumCustom` (`4`), `DataEnumValue` (`51`), Converters (`3`) |
| `Node` Hierarchy Pivots / Groups | `169` | Strictly non-colliding nested layer pivots |
| `Solo` Variant Switchers | `6` | Mouth visemes, emotion mouths, dual-mode arms, L/R hand poses |
| `Shape` / `PointsPath` | `512` | `3,644` `CubicDetachedVertex` points |
| `LinearGradient` / `RadialGradient` | `104` / `33` | 2.5D volumetric fills & highlights |
| `Feather` Soft Shading Fills | `66` | **100% `fillRule="clockwise"`** (requires `@rive-app/webgl2`) |
| `ClippingShape` Masks | `2` | `LeftEyeOpening` & `RightEyeOpening` |
| `DrawRules` / `DrawTarget` | `9` | Preserves semantic rig hierarchy while honoring `#1 Original` Z-interleaving |
| `Joystick` 2D Scrubbers | `2` | `HeadPerspectiveJoystick`, `EyeGazeJoystick` |
| `StateMachineLayer`s | `14` | All zero-collision simultaneous layers inside `CharacterController` |
| `LinearAnimation`s | `83` | `60 fps` (static 1-frame poses, loops, one-shots, 60-frame joystick sweeps) |

---

## 2. Non-Colliding Nested Pivot Hierarchy

Every animation layer owns a dedicated parent `<Node>` pivot so all 14 `StateMachineLayer`s + 2 `Joystick`s compose simultaneously without overwriting one another's transforms:

```text
CharacterRoot (0, 0)
├── GroundShadow (456.90, 912.04)                        [Owned by L01 BaseBodyLayer]
└── BodyCelebratePivot (456.90, 906.30)                  [Owned by L02 CelebrateTriggerLayer]
    └── BodyActivityPivot (0, 0)                         [Owned by L01 BaseBodyLayer]
        └── BodyBreathPivot (0, -106.60)                 [Owned by L03 IdleBreathLayer]
            └── BodyLeanPivot (0, 8.20)                  [Owned by L05 BodyLeanBlendLayer]
                ├── BodyRoot (0, 0)
                │   ├── LegsAndShoes
                │   │   ├── LeftHipPivot (-35.26, 13.94)   [L01] → LeftLeg, LeftShoe
                │   │   └── RightHipPivot (38.54, 16.40)   [L01] → RightLeg, RightShoe
                │   ├── TorsoCoat → CoatBack, TorsoBase, CoatShading, PocketFlaps, FrontButton
                │   ├── NeckAndCravat → Neck (occluded), Cravat
                │   ├── LeftArmGroup
                │   │   └── [Solo] LeftArmModeSolo         [L13 GestureLayer]
                │   │       ├── LA_HoldApple → LeftShoulderPivot (-132.02,-109.06) → LeftElbowPivot → LeftWristPivot → LH_HoldApple
                │   │       └── LA_GestureArm → LeftGestShoulder (-127.10,-95.94) → LeftGestElbow (-49.20,0) → LeftGestWrist (-57.40,0) → [Solo] LeftHandSolo (7 poses)
                │   ├── RightArmGroup
                │   │   └── [Solo] RightArmModeSolo        [L13 GestureLayer]
                │   │       ├── RA_HoldApple → RightShoulderPivot (23.78,-97.58) → RightElbowPivot → RightWristPivot → RH_HoldApple
                │   │       └── RA_GestureArm → RightGestShoulder (68.06,-89.38) → RightGestElbow (54.12,0) → RightGestWrist (68.88,0) → [Solo] RightHandSolo (7 poses)
                │   └── ApplePropPivot (-91.02, -112.34)   [L13 GestureLayer] → AppleProp
                └── HeadBreathPivot (4.10, -136.94)        [Owned by L03 IdleBreathLayer]
                    └── HeadGesturePivot (0, 0)            [Owned by L06 HeadGestureLayer]
                        └── HeadTiltPivot (0, 0)           [Owned by L04 HeadTiltBlendLayer]
                            └── HeadRoot (0, 0)
                                ├── BackWigParallax (24.60, -244.36)       [HeadPerspectiveJoystick] → BackWigMass
                                ├── WigInnerShadow (0, 0)
                                ├── FaceBaseParallax (-14.76, -203.36)     [HeadPerspectiveJoystick] → FaceBase (FaceSilhouette, FaceShading25D, FaceHighlights, CheekBlushFX [L09], ChinCleft)
                                ├── FaceFeaturesParallax (-49.20, -162.36) [HeadPerspectiveJoystick]
                                │   ├── LeftEyePerspective (-60.68, -1.64) [HeadPerspectiveJoystick] → LeftEye → LeftEyeOpening (ClippingShape)
                                │   │   ├── LeftPupilEmotionPivot [L09] → LeftPupilGazePivot [EyeGazeJoystick] → LeftPupilGroup
                                │   │   ├── LeftUpperEyelidOpen [L07] → LeftUpperEyelidBlink [L08] → LeftUpperEyelidEmotion [L09] → LeftUpperEyelid
                                │   │   ├── LeftLowerEyelidOpen [L07] → LeftLowerEyelidEmotion [L09] → LeftLowerEyelid
                                │   │   └── LeftHappyEyeArc [L09]
                                │   ├── RightEyePerspective (39.36, -4.92) [HeadPerspectiveJoystick] → RightEye → RightEyeOpening (ClippingShape)
                                │   │   ├── RightPupilEmotionPivot [L09] → RightPupilGazePivot [EyeGazeJoystick] → RightPupilGroup
                                │   │   ├── RightUpperEyelidOpen [L07] → RightUpperEyelidBlink [L08] → RightUpperEyelidEmotion [L09] → RightUpperEyelid
                                │   │   ├── RightLowerEyelidOpen [L07] → RightLowerEyelidEmotion [L09] → RightLowerEyelid
                                │   │   └── RightHappyEyeArc [L09]
                                │   ├── ForeheadWrinklePivot (-39.36, -103.32) [L09] → ForeheadWrinkle
                                │   ├── LeftEyebrowPivot (-75.44, -59.04)      [L09] → LeftEyebrow
                                │   ├── RightEyebrowPivot (22.96, -72.16)      [L09] → RightEyebrow
                                │   ├── MouthPerspective (-1.64, 111.52)       [HeadPerspectiveJoystick]
                                │   │   └── MouthEmotionPivot [L09] → MouthSmilePivot [L10] → MouthOpenPivot [L12] → MouthSpeakBouncePivot [L11] → Mouth
                                │   │       ├── SmileCornerLift [L10]
                                │   │       └── [Solo] MouthVisemeSolo [L11] (12 visemes; V_neutral nests [Solo] EmotionMouthSolo [L09] with 8 expressive mouths)
                                │   └── NoseParallax (-24.60, 45.10)           [HeadPerspectiveJoystick] → Nose (NoseBase, NoseShading, NoseHighlight, NoseOutline)
                                ├── FrontWig (7 modular wig groups total incl. BackWigMass + WigInnerShadow)
                                │   ├── CrownWigParallax (8.20, -478.06)       [HeadPerspectiveJoystick] → CrownCurls
                                │   ├── LeftUpperWigParallax (-184.50, -318.16)[HeadPerspectiveJoystick] → LeftUpperRolls
                                │   ├── WigSwayLeftPivot (-162.36, -129.56)    [L03] → LeftLowerWigParallax → LeftLowerRinglets
                                │   ├── RightUpperWigParallax (192.70, -318.16)[HeadPerspectiveJoystick] → RightUpperRolls
                                │   └── WigSwayRightPivot (180.40, -166.46)    [L03] → RightLowerWigParallax → RightLowerRinglets
                                └── OptionalEffects
                                    ├── RealizationFX (-170.56, -534.64)       [L14 EffectsLayer]
                                    ├── CelebrationFX (24.60, -482.16)         [L14 EffectsLayer]
                                    └── CelebrateBurstFX (24.60, -482.16)      [L02 CelebrateTriggerLayer]
```

---

## 3. Joysticks & Continuous 2.5D Control Ranges

Both `<Joystick>` components bind directly to `CharacterViewModel` `[-1, 1]` numbers through `SmoothJoystick` (`DataConverterInterpolator`, linear `0.06s` smoothing) and scrub 60-frame linear sweep animations (`frame 0 = -1`, `frame 30 = 0` exact neutral, `frame 60 = +1`):

### 3.1 `HeadPerspectiveJoystick` (`headTurnX`, `headTurnY`)
- **Bindings:** `x` (`propertyKey="299"`) ← `headTurnX`; `y` (`propertyKey="300"`) ← `headTurnY` (`+1 = UP`, `-1 = DOWN`).
- **Swept Animations:** `HeadTurnX_Sweep` (`60f`) & `HeadTurnY_Sweep` (`60f`) across 12 depth-layered parallax nodes (all `Δ` values below in reference units × `0.82` = artboard px):

| Parallax Node | Yaw Left (`-1`) `Δx / scaleX` | Neutral (`0`) | Yaw Right (`+1`) `Δx / scaleX` | Pitch Down (`-1`) `Δy / scaleY` | Pitch Up (`+1`) `Δy / scaleY` |
|---|---|---|---|---|---|
| `BackWigParallax` *(counter-shift)* | `+20 / 0.96` | `0 / 1.00` | `-24 / 1.04` | `-18 / 1.00` | `+18 / 1.00` |
| `FaceBaseParallax` | `-10 / 0.95` | `0 / 1.00` | `+14 / 1.03` | `+10 / 0.96` | `-12 / 1.03` |
| `FaceFeaturesParallax` | `-22 / 1.00` | `0 / 1.00` | `+32 / 1.00` | `+24 / 1.00` | `-26 / 1.00` |
| `LeftEyePerspective` | `-4 / 0.80` | `0 / 1.00` | `+8 / 1.18` | `+3 / 1.00` | `-3 / 1.00` |
| `RightEyePerspective` | `-2 / 1.06` | `0 / 1.00` | `-4 / 0.82` | `+3 / 1.00` | `-3 / 1.00` |
| `NoseParallax` *(highest Z + tilt)* | `-14 / 1.08 / +6°` | `0 / 1.00 / 0°` | `+26 / 0.82 / -12°` | `+12` | `-14` |
| `MouthPerspective` | `-4 / 0.90` | `0 / 1.00` | `+10 / 1.04` | `+4` | `-6` |
| `CrownWigParallax` | `-4 / 0.98` | `0 / 1.00` | `+6 / 1.02` | `+18` | `-14` |
| `LeftUpperWigParallax` | `+8 / 0.78` | `0 / 1.00` | `-10 / 1.24` | `+8` | `-6` |
| `LeftLowerWigParallax` | `+10 / 0.82` | `0 / 1.00` | `-8 / 1.18` | `+4` | `-2` |
| `RightUpperWigParallax` | `-10 / 1.12` | `0 / 1.00` | `-6 / 0.78` | `+8` | `-6` |
| `RightLowerWigParallax` | `-8 / 1.08` | `0 / 1.00` | `-4 / 0.82` | `+4` | `-2` |

### 3.2 `EyeGazeJoystick` (`lookX`, `lookY`)
- **Bindings:** `x` (`299`) ← `lookX`; `y` (`300`) ← `lookY` (`+1 = UP`, `-1 = DOWN`).
- **Swept Animations:** `EyeGazeX_Sweep` (`60f`) & `EyeGazeY_Sweep` (`60f`), safely clamped inside both clipped sclera ovals:
  - `LeftPupilGazePivot`: `Δx ∈ [-22, +10]` ref units (`-18.0 .. +8.2 px`), `Δy ∈ [-10, +22]` (`-8.2 .. +18.0 px`, inverted so `+1 = UP`).
  - `RightPupilGazePivot`: `Δx ∈ [-28, +14]` ref units (`-23.0 .. +11.5 px`), `Δy ∈ [-12, +26]` (`-9.8 .. +21.3 px`).
  - Asymmetric travel reflects `#1 Original`'s 3/4-left resting eye alignment (pupils sit slightly right/up of sclera center at neutral).

### 3.3 Continuous 1D Blend Channels (`BlendState1DViewModel`)
All 6 continuous 1D channels use root `DataConverterRangeMapper` converters (`MapNeg1To1_0To100` or `Map0To1_0To100`, clamped both ends):

| Property | Input Range | Default | Owned Pivot(s) | Exact Physical Motion Range |
|---|---:|---:|---|---|
| `headTilt` | `[-1, 1]` | `0` | `HeadTiltPivot` | Rotation `-15° .. +15°`, `Δx = -10 .. +10` ref units (`±8.2 px`) |
| `bodyLean` | `[-1, 1]` | `0` | `BodyLeanPivot` | Rotation `-9° .. +9°`, `Δx = -14 .. +14` ref units (`±11.5 px`) |
| `energy` | `[0, 1]` | `0.5` | `BodyBreathPivot`, `HeadBreathPivot`, `WigSwayL/R` | Blends phase-locked `180f` `Breath_calm` (`±2.5u`, `±1°` wig) ↔ `Breath_lively` (`±5.5u`, `±3.2°` wig) |
| `eyeOpen` | `[0, 1]` | `1.0` | `Left/RightUpperEyelidOpen`, `Left/RightLowerEyelidOpen` | `1.0` = `Δy = 0` (**exact Round 3 ~21% pensive droop**); `0.0` = full seal (`Upper +72/+80`, `Lower -8/-10`) |
| `smileIntensity` | `[0, 1]` | `0` | `MouthSmilePivot`, `SmileCornerLift` | Scales mouth slightly wider/lifted + fades in warm cheek smile-corner lift lines |
| `mouthOpen` | `[0, 1]` | `0` | `MouthOpenPivot` | Vertically opens/scales active mouth shape (`scaleY` & downward jaw `y` drop) |

---

## 4. Modular `<Solo>` Variant Switchers (`6` Total)

| Solo Name | Owner Layer | Default Active Child | Children Count & Variant List |
|---|---|---|---|
| `MouthVisemeSolo` | `L11 SpeechVisemeLayer` | `V_neutral` | **12:** `V_neutral`, `V_mbp`, `V_aa`, `V_ee`, `V_oo`, `V_uu`, `V_fv`, `V_l`, `V_th`, `V_sz`, `V_smile`, `V_speak_slight` |
| `EmotionMouthSolo` *(nested inside `V_neutral`)* | `L09 EmotionLayer` | `EM_neutral` | **8:** `EM_neutral` *(Round 3 lock)*, `EM_smile_warm`, `EM_smile_grin`, `EM_open_aha`, `EM_surprised_o`, `EM_curious_smirk`, `EM_concerned`, `EM_pensive` *(auto-yields whenever `speaking=true` or `mouthShape != neutral`!)* |
| `LeftArmModeSolo` | `L13 GestureLayer` | `LA_HoldApple` | **2:** `LA_HoldApple` *(untouched Round 3 apple-hold)*, `LA_GestureArm` *(articulated 2-segment crimson sleeve w/ 2 cuff buttons)* |
| `RightArmModeSolo` | `L13 GestureLayer` | `RA_HoldApple` | **2:** `RA_HoldApple` *(untouched Round 3 apple-hold)*, `RA_GestureArm` *(articulated 2-segment crimson sleeve w/ 2 cuff buttons)* |
| `LeftHandSolo` *(inside `LA_GestureArm`)* | `L13 GestureLayer` | `LH_Relaxed` | **7:** `LH_Relaxed`, `LH_OpenPalm`, `LH_Point`, `LH_Wave`, `LH_ThumbsUp`, `LH_Fist`, `LH_ChinRest` |
| `RightHandSolo` *(inside `RA_GestureArm`)* | `L13 GestureLayer` | `RH_Relaxed` | **7:** `RH_Relaxed`, `RH_OpenPalm`, `RH_Point`, `RH_Wave`, `RH_ThumbsUp`, `RH_Fist`, `RH_ChinRest` |
