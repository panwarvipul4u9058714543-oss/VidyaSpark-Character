# VidyaSpark 2.5D Interactive Character — Animation Library

**Asset:** `rive-project/scene.rml` → `exports/runtime/vidyaspark_newton.riv`  
**Total `LinearAnimation` Timelines:** **83** (all authored at `60 fps`)  
**Status Honesty Legend:**
- **Rig QA-Verified (`#33`):** Confirmed via formal `visual-verifier` Rig QA Round 2 (`PASS` 7/7 contact sheets in `validation/comparisons/rig_*.png`, `validation/test-results/rig_qa_report.md`; `rive --verify`: `0 errors`, `0 warnings`).

---

## 1. Category Summary

| Category | Animation Count | Layer / Driver | Status |
|---|---:|---|---|
| A. Base Activities & Lifecycle | 9 | `L01 BaseBodyLayer` (`activity`) | Rig QA-Verified (`#33`) *(Neutral `Act_idle` locked to QA-Verified CP1)* |
| B. One-Shot Celebrate Burst | 2 | `L02 CelebrateTriggerLayer` (`celebrate`) | Rig QA-Verified (`#33`) |
| C. Idle Breathing & Wig Sway | 3 | `L03 IdleBreathLayer` (`energy`, `reducedMotion`) | Rig QA-Verified (`#33`) |
| D. 2.5D Head Perspective Sweeps | 2 | `HeadPerspectiveJoystick` (`headTurnX`, `headTurnY`) | Rig QA-Verified (`#33`) |
| E. Head Tilt & Body Lean Blends | 6 | `L04 HeadTiltBlendLayer`, `L05 BodyLeanBlendLayer` | Rig QA-Verified (`#33`) |
| F. Activity Head Gestures | 4 | `L06 HeadGestureLayer` (`activity`, `reducedMotion`) | Rig QA-Verified (`#33`) |
| G. Eye Gaze Sweeps | 2 | `EyeGazeJoystick` (`lookX`, `lookY`) | Rig QA-Verified (`#33`) |
| H. Eye Openness & Blinking | 5 | `L07 EyeOpenBlendLayer`, `L08 EyelidBlinkLayer` | Rig QA-Verified (`#33`) |
| I. Facial Expressions (15 Moods) | 15 | `L09 EmotionLayer` (`emotion`) | Rig QA-Verified (`#33`) |
| J. Smile Intensity Blend | 2 | `L10 SmileIntensityLayer` (`smileIntensity`) | Rig QA-Verified (`#33`) |
| K. Lip-Sync Visemes & Speaking | 15 | `L11 SpeechVisemeLayer`, `L12 MouthOpenBlendLayer` | Rig QA-Verified (`#33`) |
| L. Hand & Arm Gestures (15 States) | 15 | `L13 GestureLayer` (`gesture`) | Rig QA-Verified (`#33`) |
| M. Restraint Visual Effects (FX) | 3 | `L14 EffectsLayer` (`activity`, `emotion`, `reducedMotion`) | Rig QA-Verified (`#33`) |
| **Total** | **83** | **`CharacterController` + 2 Joysticks** | **83 / 83 Rig QA-Verified (`#33`)** |

---

## 2. Complete 83-Animation Catalog

### A. Base Activities & Lifecycle (`L01 BaseBodyLayer` — 9 animations)
Owns `BodyActivityPivot`, `LeftHipPivot`, `RightHipPivot`, `GroundShadow`.

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 1 | `Act_idle` | `1f` | oneShot | Exact `#1 Original` / Approved Round 3 resting neutral stance | QA-Verified Neutral + Rig QA (`#22`/`#33`) |
| 2 | `Act_listening` | `1f` | oneShot | Slight attentive lean left (`-1.8°`), grounded stance | Rig QA-Verified (`#33`) |
| 3 | `Act_thinking` | `1f` | oneShot | Contemplative slight pull-back (`+2.2°`) | Rig QA-Verified (`#33`) |
| 4 | `Act_speaking` | `1f` | oneShot | Subtle alert lift (`-2u`, `1.005` scale) | Rig QA-Verified (`#33`) |
| 5 | `Act_explaining` | `1f` | oneShot | Engaged teaching lean (`-6u`, `-2.0°`) | Rig QA-Verified (`#33`) |
| 6 | `Act_encouraging` | `1f` | oneShot | Warm buoyant upward posture (`-5u`, `1.015` scale) | Rig QA-Verified (`#33`) |
| 7 | `Act_celebrating` | `48f` (`0.80s`) | loop | Joyful anticipation crouch → `-42u` airborne hop w/ kicking legs & shrinking ground shadow → soft landing | Rig QA-Verified (`#33`) |
| 8 | `Act_entering` | `42f` (`0.70s`) | oneShot | Brisk stride in from off-screen left (`-240u → 0`) with fade-in, bobbing steps & settle | Rig QA-Verified (`#33`) |
| 9 | `Act_exiting` | `40f` (`0.67s`) | oneShot | Anticipation step-back then brisk glide out right (`0 → +250u`) with alternating hip stride & fade-out | Rig QA-Verified (`#33`) |

### B. One-Shot Celebrate Trigger (`L02 CelebrateTriggerLayer` — 2 animations)
Owns `BodyCelebratePivot`, `CelebrateBurstFX`.

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 10 | `Celebrate_Still` | `1f` | oneShot | Resting zero transform, `CelebrateBurstFX` opacity `0` | Rig QA-Verified (`#33`) |
| 11 | `Act_celebrate_oneshot` | `44f` (`0.73s`) | oneShot | Anticipation → `-46u` celebratory hop + golden sparkle burst pulse (`CelebrateBurstFX`) → auto-return to `Celebrate_Still` | Rig QA-Verified (`#33`) |

### C. Idle Breathing & Secondary Wig Sway (`L03 IdleBreathLayer` — 3 animations)
Owns `BodyBreathPivot`, `HeadBreathPivot`, `WigSwayLeftPivot`, `WigSwayRightPivot`.

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 12 | `Breath_still` | `1f` | oneShot | Frozen zero breath/sway (`reducedMotion=true`) | Rig QA-Verified (`#33`) |
| 13 | `Breath_calm` | `180f` (`3.00s`) | loop | Gentle chest rise (`-2.5u`), subtle head float, `±1.0°` delayed side-wig sway (`energy=0`) | Rig QA-Verified (`#33`) |
| 14 | `Breath_lively` | `180f` (`3.00s`) | loop | Phase-locked energetic double-cadence breath (`-5.5u`), `±1.8°` head bob, `±3.2°` wig swing (`energy=1`) | Rig QA-Verified (`#33`) |

### D. 2.5D Head Perspective Sweeps (`HeadPerspectiveJoystick` — 2 animations)
Owns all 12 parallax nodes (`BackWigParallax`, `FaceBaseParallax`, `FaceFeaturesParallax`, `Left/RightEyePerspective`, `NoseParallax`, `MouthPerspective`, `Crown/LeftUpper/LeftLower/RightUpper/RightLowerWigParallax`).

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 15 | `HeadTurnX_Sweep` | `60f` | oneShot | Frame `0` = Left (`-1`), `30` = Neutral (`0`), `60` = Right (`+1`); depth parallax + near/far eye & wig foreshortening + nose tilt | Rig QA-Verified (`#33`) |
| 16 | `HeadTurnY_Sweep` | `60f` | oneShot | Frame `0` = Down (`-1`), `30` = Neutral (`0`), `60` = Up (`+1`); crown roll, counter-shifting back wig, vertical feature parallax | Rig QA-Verified (`#33`) |

### E. Head Tilt & Body Lean Blends (`L04` & `L05` — 6 animations)
Owns `HeadTiltPivot` (`L04`) and `BodyLeanPivot` (`L05`).

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 17 | `HeadTilt_Left` | `1f` | oneShot | `-15°` CCW roll, `Δx = -10u` (`headTilt = -1`) | Rig QA-Verified (`#33`) |
| 18 | `HeadTilt_Zero` | `1f` | oneShot | Level `0°` (`headTilt = 0`) | Rig QA-Verified (`#33`) |
| 19 | `HeadTilt_Right` | `1f` | oneShot | `+15°` CW roll, `Δx = +10u` (`headTilt = +1`) | Rig QA-Verified (`#33`) |
| 20 | `BodyLean_Left` | `1f` | oneShot | `-9°` lean left, `Δx = -14u` (`bodyLean = -1`) | Rig QA-Verified (`#33`) |
| 21 | `BodyLean_Zero` | `1f` | oneShot | Upright `0°` (`bodyLean = 0`) | Rig QA-Verified (`#33`) |
| 22 | `BodyLean_Right` | `1f` | oneShot | `+9°` lean right, `Δx = +14u` (`bodyLean = +1`) | Rig QA-Verified (`#33`) |

### F. Activity-Aligned Head Gestures (`L06 HeadGestureLayer` — 4 animations)
Owns `HeadGesturePivot`.

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 23 | `HeadGest_still` | `1f` | oneShot | Zero secondary head motion (`idle`/`celebrating`/`entering`/`exiting`/`reducedMotion`) | Rig QA-Verified (`#33`) |
| 24 | `HeadGest_nod` | `64f` (`1.07s`) | loop | Gentle approving double nod (`listening`, `encouraging`) | Rig QA-Verified (`#33`) |
| 25 | `HeadGest_think_tilt` | `120f` (`2.00s`) | loop | Slow inquisitive contemplative tilt (`+5.5°..+8.0°`, `thinking`) | Rig QA-Verified (`#33`) |
| 26 | `HeadGest_speak_bob` | `72f` (`1.20s`) | loop | Natural conversational cadence bob (`speaking`, `explaining`) | Rig QA-Verified (`#33`) |

### G. Eye Gaze Sweeps (`EyeGazeJoystick` — 2 animations)
Owns `LeftPupilGazePivot`, `RightPupilGazePivot`.

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 27 | `EyeGazeX_Sweep` | `60f` | oneShot | Frame `0` = Left (`-1`), `30` = Neutral (`0`), `60` = Right (`+1`) | Rig QA-Verified (`#33`) |
| 28 | `EyeGazeY_Sweep` | `60f` | oneShot | Frame `0` = Down (`-1`), `30` = Neutral (`0`), `60` = Up (`+1`) | Rig QA-Verified (`#33`) |

### H. Eye Openness & Blinking (`L07` & `L08` — 5 animations)
Owns `Left/RightUpperEyelidOpen`, `Left/RightLowerEyelidOpen` (`L07`) and `Left/RightUpperEyelidBlink` (`L08`).

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 29 | `EyeOpen_Closed` | `1f` | oneShot | Fully sealed eyelids inside mauve orbital rings (`eyeOpen = 0`) | Rig QA-Verified (`#33`) |
| 30 | `EyeOpen_Full` | `1f` | oneShot | Exact `y = 0` (**locked to Round 3 ~21% pensive upper-lid droop**, `eyeOpen = 1`) | Rig QA-Verified (`#33`) |
| 31 | `Blink_Still` | `1f` | oneShot | Auto-blink paused (`reducedMotion = true`) | Rig QA-Verified (`#33`) |
| 32 | `Blink_OneShot` | `10f` (`167ms`) | oneShot | Crisp instant blink triggered by `blink` trigger (`4f` down, `2f` hold, `4f` open) | Rig QA-Verified (`#33`) |
| 33 | `Blink_AutoLoop` | `240f` (`4.00s`) | loop | Periodic natural blink every `4.0s` (frames `224..235`) | Rig QA-Verified (`#33`) |

### I. Facial Expressions (`L09 EmotionLayer` — 15 animations)
Owns `Left/RightEyebrowPivot`, `ForeheadWrinklePivot`, `Left/RightUpperEyelidEmotion`, `Left/RightLowerEyelidEmotion`, `Left/RightHappyEyeArc`, `Left/RightPupilEmotionPivot`, `MouthEmotionPivot`, `EmotionMouthSolo`, `CheekBlushFX`.

| # | Animation Name | Duration | Loop | Key Facial Styling & `EmotionMouthSolo` | Status |
|---|---|---:|---|---|---|
| 34 | `Expr_neutral` | `1f` | oneShot | Exact Round 3 lock (`EM_neutral`) | QA-Verified Neutral + Rig QA (`#22`/`#33`) |
| 35 | `Expr_happy` | `1f` | oneShot | Soft raised brows, warm cheek lift, blush `0.72`, `EM_smile_warm` | Rig QA-Verified (`#33`) |
| 36 | `Expr_curious` | `1f` | oneShot | Asymmetric high right brow, widened right eye, `EM_curious_smirk` | Rig QA-Verified (`#33`) |
| 37 | `Expr_thinking` | `1f` | oneShot | Asymmetric furrowed brows, deepened forehead wrinkle, `EM_pensive` | Rig QA-Verified (`#33`) |
| 38 | `Expr_confused` | `1f` | oneShot | Crooked opposing brows, tilted wrinkle, `EM_concerned` | Rig QA-Verified (`#33`) |
| 39 | `Expr_surprised` | `1f` | oneShot | High arched brows, wide-open lifted lids, `EM_surprised_o` | Rig QA-Verified (`#33`) |
| 40 | `Expr_concerned` | `1f` | oneShot | Inner-raised empathetic brows, softened lids, `EM_concerned` | Rig QA-Verified (`#33`) |
| 41 | `Expr_excited` | `1f` | oneShot | High joyful brows, bright wide eyes, blush, `EM_smile_grin` | Rig QA-Verified (`#33`) |
| 42 | `Expr_realization` | `1f` | oneShot | Bright uplifted brows/lids ("Aha!"), `EM_open_aha` | Rig QA-Verified (`#33`) |
| 43 | `Expr_encouraging` | `1f` | oneShot | Warm lifted brows, gentle smile, blush, `EM_smile_warm` | Rig QA-Verified (`#33`) |
| 44 | `Expr_proud` | `1f` | oneShot | Bold `4.2px` joyful closed-eye arcs (`^ ^` via `Left/RightHappyEyeArc`), blush, `EM_smile_grin` | Rig QA-Verified (`#33`) |
| 45 | `Expr_focused` | `1f` | oneShot | Sharp V-angled concentrated brows, slight squint, `EM_pensive` | Rig QA-Verified (`#33`) |
| 46 | `Expr_listening` | `1f` | oneShot | Open receptive brows & relaxed attentive smirk, `EM_curious_smirk` | Rig QA-Verified (`#33`) |
| 47 | `Expr_skeptical` | `1f` | oneShot | One flat heavy lid + one arched brow, `EM_pensive` | Rig QA-Verified (`#33`) |
| 48 | `Expr_gentle_correction` | `1f` | oneShot | Empathetic soft-raised inner brows + reassuring warm smile (`EM_smile_warm`) | Rig QA-Verified (`#33`) |

### J. Smile Intensity Blend (`L10 SmileIntensityLayer` — 2 animations)
Owns `MouthSmilePivot`, `SmileCornerLift`.

| # | Animation Name | Duration | Loop | Key Motion / Posture | Status |
|---|---|---:|---|---|---|
| 49 | `Smile_0` | `1f` | oneShot | Zero smile override (`smileIntensity = 0`) | Rig QA-Verified (`#33`) |
| 50 | `Smile_100` | `1f` | oneShot | Full continuous smile widen/lift + cheek corner accents (`smileIntensity = 1`) | Rig QA-Verified (`#33`) |

### K. Lip-Sync Visemes, Autonomous Speaking & Mouth Aperture (`L11` & `L12` — 15 animations)
Owns `MouthVisemeSolo`, `MouthSpeakBouncePivot` (`L11`) and `MouthOpenPivot` (`L12`).

| # | Animation Name | Duration | Loop | Viseme / Action | Status |
|---|---|---:|---|---|---|
| 51 | `Viseme_neutral` | `1f` | oneShot | Resting mouth (`V_neutral` — delegates to `EmotionMouthSolo`!) | Rig QA-Verified (`#33`) |
| 52 | `Viseme_mbp` | `1f` | oneShot | Closed pressed bilabial lips (`M`, `B`, `P`) | Rig QA-Verified (`#33`) |
| 53 | `Viseme_aa` | `1f` | oneShot | Wide open vowel (`A`, `AH`) w/ maroon cavity, upper teeth & pink tongue | Rig QA-Verified (`#33`) |
| 54 | `Viseme_ee` | `1f` | oneShot | Wide horizontal grin showing upper teeth (`E`, `EE`, `I`) | Rig QA-Verified (`#33`) |
| 55 | `Viseme_oo` | `1f` | oneShot | Tall rounded open oval (`O`, `OH`) | Rig QA-Verified (`#33`) |
| 56 | `Viseme_uu` | `1f` | oneShot | Tight pursed small circle (`U`, `OO`, `W`) | Rig QA-Verified (`#33`) |
| 57 | `Viseme_fv` | `1f` | oneShot | Upper teeth resting lightly on lower lip (`F`, `V`) | Rig QA-Verified (`#33`) |
| 58 | `Viseme_l` | `1f` | oneShot | Medium open mouth w/ raised tongue tip (`L`) | Rig QA-Verified (`#33`) |
| 59 | `Viseme_th` | `1f` | oneShot | Tongue tip gently protruding between teeth (`TH`) | Rig QA-Verified (`#33`) |
| 60 | `Viseme_sz` | `1f` | oneShot | Closed horizontal teeth bar (`S`, `Z`, `SH`, `CH`) | Rig QA-Verified (`#33`) |
| 61 | `Viseme_smile` | `1f` | oneShot | Wide curved warm Newton smile (`V_smile`) | Rig QA-Verified (`#33`) |
| 62 | `Viseme_speak_slight` | `1f` | oneShot | Soft slightly parted conversational mouth (`V_speak_slight`) | Rig QA-Verified (`#33`) |
| 63 | `Speaking_AutoCycle` | `60f` (`1.00s`) | loop | Autonomous multi-viseme speaking cadence + jaw bounce when `speaking = true` | Rig QA-Verified (`#33`) |
| 64 | `MouthOpen_0` | `1f` | oneShot | Zero aperture scaling (`mouthOpen = 0`) | Rig QA-Verified (`#33`) |
| 65 | `MouthOpen_100` | `1f` | oneShot | Full jaw-drop vertical aperture stretch (`mouthOpen = 1`) | Rig QA-Verified (`#33`) |

### L. Hand & Arm Gestures (`L13 GestureLayer` — 15 animations)
Owns `Left/RightArmModeSolo`, `Left/RightHandSolo`, `Left/RightShoulder/Elbow/WristPivot`, `Left/RightGestShoulder/Elbow/Wrist`, `ApplePropPivot`.

| # | Animation Name | Duration | Loop | Arm Mode, Hand Pose & Apple State | Status |
|---|---|---:|---|---|---|
| 66 | `Gest_none` | `1f` | oneShot | `HoldApple` both arms, `AppleProp` visible (exact Round 3 neutral lock) | QA-Verified Neutral + Rig QA (`#22`/`#33`) |
| 67 | `Gest_relaxed` | `1f` | oneShot | `GestureArm` both arms lowered comfortably at sides (`Relaxed`), apple hidden | Rig QA-Verified (`#33`) |
| 68 | `Gest_wave` | `36f` (`0.60s`) | loop | Animated waving wrist/forearm (`Wave`), opposite hand relaxed, apple hidden | Rig QA-Verified (`#33`) |
| 69 | `Gest_point_left` | `1f` | oneShot | Viewer-left arm extended outward pointing left (`Point`) | Rig QA-Verified (`#33`) |
| 70 | `Gest_point_right` | `1f` | oneShot | Viewer-right arm extended clearly past `RightLowerRinglets` pointing right (`Point`) | Rig QA-Verified (`#33`) |
| 71 | `Gest_point_up` | `1f` | oneShot | Raised forearm with index finger pointing up ("Aha / Look up") | Rig QA-Verified (`#33`) |
| 72 | `Gest_point_down` | `1f` | oneShot | Forearm angled downward pointing down | Rig QA-Verified (`#33`) |
| 73 | `Gest_open_palm` | `1f` | oneShot | Inviting open presenting palm (`OpenPalm`) | Rig QA-Verified (`#33`) |
| 74 | `Gest_thumbs_up` | `1f` | oneShot | Approving raised thumbs-up (`ThumbsUp`) | Rig QA-Verified (`#33`) |
| 75 | `Gest_hand_on_chin` | `1f` | oneShot | Right forearm folded up with `RH_ChinRest` resting against plump chin pouch | Rig QA-Verified (`#33`) |
| 76 | `Gest_shrug` | `1f` | oneShot | Both open palms raised symmetrically outward (`OpenPalm` × 2) | Rig QA-Verified (`#33`) |
| 77 | `Gest_fist_pump` | `32f` (`0.53s`) | loop | Rhythmic triumphant fist-pump bounce (`Fist`) | Rig QA-Verified (`#33`) |
| 78 | `Gest_present_object` | `1f` | oneShot | `HoldApple` lifted proudly forward presenting the bitten green apple | Rig QA-Verified (`#33`) |
| 79 | `Gest_demonstrate_idea` | `1f` | oneShot | Expressive teaching pose with raised pointing hand clearing right wig curls | Rig QA-Verified (`#33`) |
| 80 | `Gest_encourage` | `1f` | oneShot | Warm welcoming open-palm posture (`OpenPalm`) | Rig QA-Verified (`#33`) |

### M. Visual Effects Accents (`L14 EffectsLayer` — 3 animations)
Owns `RealizationFX`, `CelebrationFX` (both suppressed when `reducedMotion = true`).

| # | Animation Name | Duration | Loop | Visual Effect | Status |
|---|---|---:|---|---|---|
| 81 | `FX_Off` | `1f` | oneShot | Both `RealizationFX` & `CelebrationFX` opacity `0` | Rig QA-Verified (`#33`) |
| 82 | `FX_Realization` | `60f` (`1.00s`) | loop | Subtle restrained floating lightbulb/spark pulse above head-left | Rig QA-Verified (`#33`) |
| 83 | `FX_Celebration` | `48f` (`0.80s`) | loop | Restrained golden sparkle burst synced with `activity=celebrating` | Rig QA-Verified (`#33`) |
