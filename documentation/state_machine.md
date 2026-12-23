# VidyaSpark 2.5D Interactive Character — State Machine Architecture

**State Machine Name:** `CharacterController` (set as `defaultStateMachineId` on `Artboard`)  
**Bound ViewModel:** `CharacterViewModel` (default instance `Default`, `exports="true"`, 19 flat properties)  
**Architecture:** **14 strictly non-colliding `StateMachineLayer`s** + **2 bound 2D `<Joystick>`s** running simultaneously every frame at `60 fps`.  
**Verification Status:** **Rig QA Certified (`PASS` 7/7 contact sheets, `#33`, `validation/test-results/rig_qa_report.md`)** — `rive rive-project --verify` (`0 errors`, `0 warnings`, `problems: []`, zero infinite-iteration warnings); all 19 `CharacterViewModel` properties & 51 enum values verified via `--data-dump=-` and live WebGL2 (`#34`).

---

## 1. Non-Colliding Layer & Property Ownership Matrix

Because all Rive `<StateMachineLayer>`s execute simultaneously every frame, **zero `(Node, Property)` channels are shared across layers**. This guarantees arbitrary combinations (e.g., `speaking + pointing_right + looking_up + smiling + blinking + breathing`) compose with zero overwrites or fighting:

| Layer # | `StateMachineLayer` Name | Inputs Read | Owned Scene Nodes & Channels (Exclusive) |
|---|---|---|---|
| **L01** | `BaseBodyLayer` | `activity` | `BodyActivityPivot` (`x,y,rot,sx,sy,op`), `LeftHipPivot` (`rot,y`), `RightHipPivot` (`rot,y`), `GroundShadow` (`sx,sy,op`) |
| **L02** | `CelebrateTriggerLayer` | `celebrate`, `reducedMotion` | `BodyCelebratePivot` (`y,rot,sx,sy`), `CelebrateBurstFX` (`op,y,sx,sy,rot`) |
| **L03** | `IdleBreathLayer` | `energy`, `reducedMotion` | `BodyBreathPivot` (`y,sx,sy`), `HeadBreathPivot` (`y,rot`), `WigSwayLeftPivot` (`rot`), `WigSwayRightPivot` (`rot`) |
| **L04** | `HeadTiltBlendLayer` | `headTilt` | `HeadTiltPivot` (`rot,x`) |
| **L05** | `BodyLeanBlendLayer` | `bodyLean` | `BodyLeanPivot` (`rot,x`) |
| **L06** | `HeadGestureLayer` | `activity`, `reducedMotion` | `HeadGesturePivot` (`rot,y`) |
| **L07** | `EyeOpenBlendLayer` | `eyeOpen` | `Left/RightUpperEyelidOpen` (`y`), `Left/RightLowerEyelidOpen` (`y`) |
| **L08** | `EyelidBlinkLayer` | `blink`, `reducedMotion` | `Left/RightUpperEyelidBlink` (`y`) |
| **L09** | `EmotionLayer` | `emotion` | `Left/RightEyebrowPivot` (`x,y,rot`), `ForeheadWrinklePivot` (`y,sy,op`), `Left/RightUpperEyelidEmotion` (`y,rot`), `Left/RightLowerEyelidEmotion` (`y`), `Left/RightHappyEyeArc` (`op`), `Left/RightPupilEmotionPivot` (`x,y,sx,sy`), `MouthEmotionPivot` (`x,y,rot,sx,sy`), `EmotionMouthSolo` (`activeComponentId`), `CheekBlushFX` (`op`) |
| **L10** | `SmileIntensityLayer` | `smileIntensity` | `MouthSmilePivot` (`y,sx,sy`), `SmileCornerLift` (`op`) |
| **L11** | `SpeechVisemeLayer` | `speaking`, `mouthShape` | `MouthVisemeSolo` (`activeComponentId`), `MouthSpeakBouncePivot` (`y,sy`) |
| **L12** | `MouthOpenBlendLayer` | `mouthOpen` | `MouthOpenPivot` (`y,sy`) |
| **L13** | `GestureLayer` | `gesture` | `Left/RightArmModeSolo` (`activeComponentId`), `Left/RightHandSolo` (`activeComponentId`), `Left/RightShoulder/Elbow/WristPivot`, `Left/RightGestShoulder/Elbow/Wrist`, `ApplePropPivot` (`x,y,rot,sx,sy,op`) |
| **L14** | `EffectsLayer` | `reducedMotion`, `activity`, `emotion` | `RealizationFX` (`op,y,sx,sy`), `CelebrationFX` (`op,y,sx,sy,rot`) |
| **J01** | `HeadPerspectiveJoystick` *(Artboard)* | `headTurnX`, `headTurnY` | All 12 `*Parallax` / `*Perspective` head, eye, nose, mouth, and wig nodes |
| **J02** | `EyeGazeJoystick` *(Artboard)* | `lookX`, `lookY` | `LeftPupilGazePivot` (`x,y`), `RightPupilGazePivot` (`x,y`) |

---

## 2. Layer-by-Layer Transitions, Blend Times & Guard Priorities

### L01 — `BaseBodyLayer` (Enum Switch, 9 States)
- **Entry:** `Act_idle` (`0ms`).
- **AnyState Transitions:** 9 mutually-exclusive `activity == <value>` guards (`180ms` blend, `enableEarlyExit="true"`).
- **Lifecycle Note:** `Act_entering` (`42f`) and `Act_exiting` (`40f`) are one-shot curves that hold cleanly on their final frame until the host sets `activity="idle"` (or another activity). `Act_celebrating` (`48f`) loops continuously while `activity == "celebrating"`.

### L02 — `CelebrateTriggerLayer` (One-Shot Trigger Recovery)
- **Entry:** `Celebrate_Still` (`0ms`).
- **Trigger Guard:** `AnyState → Act_celebrate_oneshot` (`40ms`, `enableEarlyExit="true"`, `reset="true"`) when `celebrate` triggers **AND** `reducedMotion == false`.
- **Auto-Recovery:** `Act_celebrate_oneshot → Celebrate_Still` (`60ms`, `enableExitTime="true"`, `exitTimeIsPercetange="true"`, `exitTime="100"`). Guarantees the one-shot hop + golden sparkle burst (`CelebrateBurstFX`) always returns cleanly to rest without leaving the character stuck airborne or sparkling.

### L03 — `IdleBreathLayer` (Energy 1D Blend + Reduced Motion Gate)
- **Entry:** `BlendState1DViewModel` (`energy` mapped `0..1 → 0..100` via `Map0To1_0To100`, blending `Breath_calm` @ `0` ↔ `Breath_lively` @ `100`).
- **Reduced Motion Gate:**
  - `BlendState1D → Breath_still` (`160ms`, `enableEarlyExit="true"`) when `reducedMotion == true`.
  - `Breath_still → BlendState1D` (`160ms`, `enableEarlyExit="true"`) when `reducedMotion == false`.

### L04 (`HeadTiltBlendLayer`), L05 (`BodyLeanBlendLayer`), L07 (`EyeOpenBlendLayer`), L10 (`SmileIntensityLayer`), L12 (`MouthOpenBlendLayer`)
- **Entry:** Single always-active `BlendState1DViewModel` (`0ms`).
- **Mapping:**
  - `L04`: `headTilt ∈ [-1,1]` → `MapNeg1To1_0To100` → `HeadTilt_Left (0)`, `HeadTilt_Zero (50)`, `HeadTilt_Right (100)`.
  - `L05`: `bodyLean ∈ [-1,1]` → `MapNeg1To1_0To100` → `BodyLean_Left (0)`, `BodyLean_Zero (50)`, `BodyLean_Right (100)`.
  - `L07`: `eyeOpen ∈ [0,1]` → `Map0To1_0To100` → `EyeOpen_Closed (0)`, `EyeOpen_Full (100)`.
  - `L10`: `smileIntensity ∈ [0,1]` → `Map0To1_0To100` → `Smile_0 (0)`, `Smile_100 (100)`.
  - `L12`: `mouthOpen ∈ [0,1]` → `Map0To1_0To100` → `MouthOpen_0 (0)`, `MouthOpen_100 (100)`.

### L06 — `HeadGestureLayer` (Activity-Coupled Secondary Head Motion)
- **Entry:** `HeadGest_still`.
- **Priority / Mutually Exclusive AnyState Guards** (zero transition loops):
  1. `reducedMotion == true` → `HeadGest_still` (`180ms`)
  2. `reducedMotion == false` & `activity ∈ {listening, encouraging}` → `HeadGest_nod` (`200ms`)
  3. `reducedMotion == false` & `activity == thinking` → `HeadGest_think_tilt` (`220ms`)
  4. `reducedMotion == false` & `activity ∈ {speaking, explaining}` → `HeadGest_speak_bob` (`200ms`)
  5. `reducedMotion == false` & `activity ∈ {idle, celebrating, entering, exiting}` → `HeadGest_still` (`180ms`)

### L08 — `EyelidBlinkLayer` (Auto-Blink + One-Shot Trigger Recovery)
- **Entry:** `Blink_AutoLoop` (`240f` periodic blink every `4.0s`).
- **Reduced Motion Toggle:** `Blink_AutoLoop ↔ Blink_Still` (`60ms`) based on `reducedMotion`.
- **Instant One-Shot Trigger:** `AnyState → Blink_OneShot` (`0ms`, `reset="true"`) on `blink` trigger *(works even in `reducedMotion=true` if explicitly requested)*.
- **Auto-Recovery:** On `exitTime="100"` (`exitTimeIsPercetange="true"`, `0ms`):
  - If `reducedMotion == true` → `Blink_Still`
  - If `reducedMotion == false` → `Blink_AutoLoop`

### L09 — `EmotionLayer` (15 Expressions)
- **Entry:** `Expr_neutral`.
- **AnyState Transitions:** 15 mutually-exclusive `emotion == <value>` guards (`170ms` blend, `enableEarlyExit="true"`).
- **Non-Colliding Expressive Mouth Interaction:** `EmotionLayer` switches `EmotionMouthSolo`, which lives **inside `V_neutral`** of `MouthVisemeSolo`. Therefore:
  - When `speaking == false` AND `mouthShape == "neutral"`, the emotion's signature mouth (`EM_smile_warm`, `EM_smile_grin`, `EM_open_aha`, `EM_surprised_o`, etc.) is cleanly visible.
  - The instant `speaking == true` OR `mouthShape != "neutral"`, `MouthVisemeSolo` switches away from `V_neutral` so lip-sync visemes take 100% clean precedence without any layer conflict!

### L11 — `SpeechVisemeLayer` (Autonomous Speaking vs Discrete 12 Visemes)
- **Entry:** `Viseme_neutral`.
- **Mutually Exclusive Priority Rules:**
  1. **Autonomous Speaking Mode:** `AnyState → Speaking_AutoCycle` (`40ms`, `enableEarlyExit="true"`) when `speaking == true`.
  2. **Explicit Viseme Mode (Audio-Synced / Simulated Timeline / Manual):** `AnyState → Viseme_<shape>` (`45ms`, `enableEarlyExit="true"`) when `speaking == false` **AND** `mouthShape == <shape>` (12 transitions).
  - *Important Integration Note:* Because `speaking == true` enters Rive's internal `Speaking_AutoCycle` loop (which overrides `mouthShape`), external timeline-driven viseme engines (like audio-synced TTS visemes or `SpeechVisemeScheduler`) should set `mouthShape` + `mouthOpen` while keeping Rive's internal `speaking` boolean `false` when they want frame-exact per-viseme control, OR set `speaking=true` when delegating mouth motion to Rive's built-in speaking cycle! (See `documentation/character_protocol.md` & `documentation/limitations.md`.)

### L13 — `GestureLayer` (15 Gestures)
- **Entry:** `Gest_none` (`HoldApple` + visible `AppleProp`, locked to Approved Round 3).
- **AnyState Transitions:** 15 mutually-exclusive `gesture == <value>` guards (`200ms` blend, `enableEarlyExit="true"`).
- **Dual-Mode Arms:** `Gest_none` and `Gest_present_object` activate `LA_HoldApple`/`RA_HoldApple` + visible `AppleProp`; all 13 free-hand gestures switch seamlessly to `LA_GestureArm`/`RA_GestureArm` + `LeftHandSolo`/`RightHandSolo` and hide `AppleProp` cleanly against the intact occluded cravat/coat.

### L14 — `EffectsLayer` (Restrained Realization & Celebration Accents)
- **Entry:** `FX_Off`.
- **Priority Hierarchy (100% mutually exclusive, zero loops):**
  1. `reducedMotion == true` → `FX_Off` (`120ms`)
  2. `reducedMotion == false` & `activity == celebrating` → `FX_Celebration` (`120ms`)
  3. `reducedMotion == false` & `activity != celebrating` & `emotion == realization` → `FX_Realization` (`160ms`)
  4. `reducedMotion == false` & `activity != celebrating` & `emotion != realization` → `FX_Off` (`140ms`)

---

## 3. Reset Trigger & Recovery Behavior

- **`reset` ViewModel Trigger (`0:796`):** Declared and exported on `CharacterViewModel` per contract.
- **Host-Coordinated Reset:** When `applyCommand({ reset: true })` is called through `RiveCharacterAdapter`, the adapter fires `vmi.trigger("reset").trigger()` **and** resets all 16 stateful properties (`activity="idle"`, `emotion="neutral"`, `gesture="none"`, `mouthShape="neutral"`, all continuous numbers to defaults, `speaking=false`, preserving `reducedMotion`), which immediately transitions every enum and 1D blend layer cleanly back to neutral within `45–200ms`. Meanwhile, both one-shot trigger layers (`L02 CelebrateTriggerLayer` `733ms` and `L08 EyelidBlinkLayer` `167ms`) always self-recover automatically via `exitTime="100"` (`exitTimeIsPercetange="true"`).
