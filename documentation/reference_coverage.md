# VidyaSpark 2.5D Interactive Character — Reference Coverage Matrix (Final)

**Last Updated:** 2026-12-23 (Post-Final QA Certification)  
**Source Inventory:** [`documentation/reference_manifest.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/reference_manifest.md) (21 reference images; 0 videos; 0 PSD/SVG files)  
**QA Evidence Basis:**
- **Checkpoint 1 Neutral Identity (`#22`):** [`validation/test-results/checkpoint1_qa_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/test-results/checkpoint1_qa_report.md) (`PASS` 13/13)
- **Full 2.5D Rig Round 2 (`#33`):** [`validation/test-results/rig_qa_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/test-results/rig_qa_report.md) (`PASS` 7/7 contact sheets; Neutral Lock MAE `0.28%`)
- **Final System & Live Chrome WebGL2 Playground QA (`#36`):** [`validation/test-results/final_system_qa_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/test-results/final_system_qa_report.md) (`19/19` ViewModel bound, `18/18` Vitest, `60.2 FPS`)
- **Spec §33 Reference-vs-Rive Plates (`#39`):** `validation/comparisons/reference_vs_rive_{expressions,gestures,head_perspective,visemes,educational}.png`

**Honest Status Legend:**
- `Verified (Match)` — Implemented in `vidyaspark_newton.riv` / `playground/` and visually certified against reference.
- `Verified (Partial)` — Implemented & functional, with documented partial visual delta (e.g., 2.5D parallax range limits or 3/4 arm overlap avoidance).
- `Verified (Intentional Override)` — Implemented, intentionally adapted to enforce **Tier 1 `#1 Original` Identity Lock** (or pedagogical clarity).
- `Deferred / Reference-only` — Explicitly out of scope for the 2.5D front-biased tutor rig (documented in `documentation/limitations.md`).

---

## 1. Subsystem Coverage Summary

| Subsystem / Phase | Mapped Reference Files | Implemented Control / Animation | QA Evidence & Honest Grade |
|---|---|---|---|
| **Checkpoint 1 — Neutral 2.5D Hero Identity** | `#1 Original`, `12_27_40`, `12_28_38`, `12_28_42` | `Act_idle`, `Expr_neutral`, `Gest_none`, `Viseme_neutral` (`vidyaspark_newton_neutral.riv` + locked default in `vidyaspark_newton.riv`) | **Verified (Match)** — `#22` 13/13 PASS, `#33` Neutral Lock MAE `0.28%` |
| **Phase 5 — 2.5D Head Perspective (3×3)** | `12_27_57`, `12_28_01`, `12_27_51` | `HeadPerspectiveJoystick` (`headTurnX`, `headTurnY` → `HeadTurnX_Sweep`, `HeadTurnY_Sweep`) + `HeadTiltBlendLayer` / `BodyLeanBlendLayer` | **Verified (4 Match / 5 Partial)** — `#39` `reference_vs_rive_head_perspective.png` *(2.5D parallax anchored to `#1 Original` 3/4-left base)* |
| **Phase 6 — Idle Micro-Life (Breath, Blink, Sway)** | `Four-pose...`, `12_28_46` | `L03 IdleBreathLayer` (`energy`, `reducedMotion`), `L08 EyelidBlinkLayer` (`Blink_AutoLoop` + `blink`) | **Verified (Match)** — `#33` `rig_gaze_eyelids_tilt.png`, `#36` |
| **Phase 7 — Eyes, Eyelids, Gaze & Brows** | `12_28_30`, `Four gaze poses...` | `EyeGazeJoystick` (`lookX`, `lookY`), `L07 EyeOpenBlendLayer` (`eyeOpen`), `L08 EyelidBlinkLayer`, `L09 EmotionLayer` brows | **Verified (Match)** — `#33` `rig_gaze_eyelids_tilt.png` |
| **Phase 8 — Lip-Sync & 12 Visemes** | `12_28_25` | `L11 SpeechVisemeLayer` (`mouthShape` 12 visemes + `speaking` `Speaking_AutoCycle`), `L12 MouthOpenBlendLayer` (`mouthOpen`), `SpeechVisemeScheduler` | **Verified (12/12 Match)** — `#39` `reference_vs_rive_visemes.png` *(Playground uses Simulated Speech Approximation; real audio clock ready)* |
| **Phase 9 — 15 Facial Expressions** | `12_28_06`, `Powdered Wig Emotion Sheet` | `L09 EmotionLayer` (`emotion` 15 states + `EmotionMouthSolo` + `^ ^` `proud` arcs), `L10 SmileIntensityLayer` (`smileIntensity`) | **Verified (15/15 Match)** — `#39` `reference_vs_rive_expressions.png` |
| **Phase 10 — Hand & Arm Gestures (15 States)** | `12_28_11`, `12_28_46`, `12_28_51` | `L13 GestureLayer` (`gesture` 15 states, `Left/RightArmModeSolo`, `Left/RightHandSolo`, `ApplePropPivot`) | **Verified (10 Match, 1 Partial, 1 Intentional Override + 3 bonus)** — `#39` `reference_vs_rive_gestures.png` |
| **Phase 11 — 11 Educational Events & 5 Combos** | `Giant-face...`, `Six-pose...`, `12_28_15` | `educationalMappings.ts` (`11` pedagogical presets + `5` simultaneous multi-layer combos) + `L01`/`L06`/`L14` | **Verified (9 Match, 2 Intentional Adaptations; 3 single-use AI poses omitted)** — `#39` `reference_vs_rive_educational.png` |
| **Phase 12 — Celebrations, Enter/Exit & Gravity Demo** | `Six poses of a tiny aristocrat`, `12_28_51`, `12_28_54`, `Six-pose` *Demonstrating* | `Act_celebrating`, `Act_celebrate_oneshot` (`celebrate` + `CelebrateBurstFX`), `Act_entering`, `Act_exiting`, `FX_Celebration`/`FX_Realization` | **Verified (Match)** for Celebrate/Enter/Exit (`#33`); **Deferred** for standalone falling-apple physics drop |
| **Phase 13–15 — State Machine, Protocol, Playground & Perf** | All 21 references unified | `CharacterController` (14 layers), `CharacterViewModel` (19 props), `playground/` (`@rive-app/webgl2`) | **Verified (Match)** — `#36`, `#39` (`60.2 FPS`, `18/18` Vitest, `19/19` bound) |

---

## 2. File-by-File & Panel-by-Panel Traceability Matrix

### 2.1 Tier 1 — Ultimate Identity Authority (`references/original/`)

| File | Panel / Content | Implemented Control / Animation | Status | Evidence & Notes |
|---|---|---|---|---|
| `fbc58034a3871f099f91b4a0f9d313b1.jpg` | Full-body 3/4-left Sir Isaac Newton holding bitten green apple *(art `700×1000`)* | Hero neutral pose (`Act_idle` + `Expr_neutral` + `Gest_none` + `Viseme_neutral`), 7-cluster Baroque wig, balloon cheeks, ~21% pensive upper-lid droop, `1+2+2` gold buttons, sampled hex palette | **Verified (Match)** | `#22` (`13/13` PASS, 50% overlay lock) & `#33` (`rig_neutral_identity_lock.png`, MAE `0.28%`) |

---

### 2.2 Tier 2 — High-Fidelity 3/4 Pose & Behavioral Sheets (`references/character-sheets/`)

| File | Panel | Implemented Control / Animation | Status | Evidence / Notes |
|---|---|---|---|---|
| `Four gaze poses with a green apple.png` | 1–4. Look left / right / up / down | `EyeGazeJoystick` (`lookX`, `lookY` ∈ `[-1, 1]`) | **Verified (Match)** | `#33` `rig_gaze_eyelids_tilt.png` (pupils cleanly clipped inside sclera) |
| `Four-pose powdered-wig apple caricature sheet.png` | 1. Idle | `Act_idle` + default ViewModel | **Verified (Match)** | `#22`, `#33` |
| `Four-pose powdered-wig apple caricature sheet.png` | 2. Breathing | `L03 IdleBreathLayer` (`Breath_calm` ↔ `Breath_lively` via `energy`) | **Verified (Match)** | `#33`, `#36` |
| `Four-pose powdered-wig apple caricature sheet.png` | 3. Blinking | `L08 EyelidBlinkLayer` (`Blink_AutoLoop` + `blink` trigger) | **Verified (Match)** | `#33` `rig_gaze_eyelids_tilt.png` |
| `Four-pose powdered-wig apple caricature sheet.png` | 4. Subtle movement | `L03` `HeadBreathPivot` + `WigSwayLeftPivot`/`WigSwayRightPivot` | **Verified (Match)** | `#33`, `#36` |
| `Giant-face character pose sheet.png` | 1. Speaking | `activity="speaking"`, `speaking=true` (`Speaking_AutoCycle`), `gesture="open_palm"` | **Verified (Match)** | `#33`, `#39` |
| `Giant-face character pose sheet.png` | 2. Listening | `activity="listening"`, `emotion="listening"`, `HeadGest_nod` | **Verified (Intentional Override)** | Uses attentive open-palm/nod posture rather than hand-behind-wig cup-ear pose (`#39`) |
| `Giant-face character pose sheet.png` | 3. Nodding | `HeadGest_nod` + `listening_nodding` composition demo | **Verified (Match)** | `#33`, `#36` |
| `Giant-face character pose sheet.png` | 4. Thinking | `activity="thinking"`, `emotion="thinking"`, `gesture="hand_on_chin"` | **Verified (Partial)** | Right hand cups chin pouch cleanly; left arm stays relaxed to avoid 3/4 torso/wig pinch (`#39`) |
| `Giant-face character pose sheet.png` | 5. Curiosity | `emotion="curious"`, `gesture="present_object"` / `question_asked` | **Verified (Match)** | `#39` `reference_vs_rive_expressions.png` |
| `Giant-face character pose sheet.png` | 6. Realization | `emotion="realization"`, `gesture="point_up"`/`"demonstrate_idea"`, `FX_Realization` lightbulb | **Verified (Match)** | `#33`, `#36`, `#39` |
| `Powdered Wig Character Emotion Sheet.png` | 1–4. Happy, Surprised, Concerned, Excited | `L09 EmotionLayer` (`Expr_happy`, `Expr_surprised`, `Expr_concerned`, `Expr_excited`) | **Verified (Match)** | `#39` `reference_vs_rive_expressions.png` |
| `Six poses of a tiny aristocrat.png` | 1. Celebrating | `Act_celebrating` + `Act_celebrate_oneshot` (`celebrate=1`) + `FX_Celebration`/`CelebrateBurstFX` | **Verified (Match)** | `#33` `rig_activities_combos.png` (hop + golden sparkles, auto-returns to rest) |
| `Six poses of a tiny aristocrat.png` | 2. Waving | `Gest_wave` (`36f` looping wave) | **Verified (Match)** | `#39` `reference_vs_rive_gestures.png` |
| `Six poses of a tiny aristocrat.png` | 3. Fist pump | `Gest_fist_pump` (`32f` looping triumph pump) | **Verified (Match)** | `#39` `reference_vs_rive_gestures.png` |
| `Six poses of a tiny aristocrat.png` | 4–6. Enter, Exit, Return to idle | `Act_entering` (`42f`), `Act_exiting` (`40f`), `Act_idle` | **Verified (Match)** | `#33` `rig_activities_combos.png` |
| `Six-pose powdered-wig character sheet.png` | 1. Explaining | `ai_explaining` preset (`explaining` + `demonstrate_idea` + `speaking`) | **Verified (Match)** | `#39` `reference_vs_rive_educational.png` |
| `Six-pose powdered-wig character sheet.png` | 2. Pointing | `Gest_point_left` / `Gest_point_right` | **Verified (Match)** | `#39` `reference_vs_rive_gestures.png` |
| `Six-pose powdered-wig character sheet.png` | 3. Demonstrating *(dropping apple)* | `Gest_demonstrate_idea` (teaching hand) + `Gest_present_object` (apple) | **Deferred (Partial)** | Standalone falling-apple gravity physics animation deferred (see `limitations.md`) |
| `Six-pose powdered-wig character sheet.png` | 4–6. Encouraging, Approving, Gentle correction | `Expr_encouraging`/`Gest_encourage`, `Expr_proud`/`Gest_thumbs_up`, `Expr_gentle_correction`/`incorrect_answer` | **Verified (Match)** | `#39` `reference_vs_rive_expressions.png` & `_educational.png` |

---

### 2.3 Tier 3 — Technical Construction, Turnaround, Viseme, Eye, Rig & Keyframe Sheets (`references/character-sheets/`)

| File | Panels / Scope | Implemented Control / Animation | Status | Evidence & Tier-1 Override Notes |
|---|---|---|---|---|
| `ChatGPT Image Dec 21, 2026 at 12_27_40 AM.png` | 6 panels: Front, 3/4 Left, Face/Torso/Wig/Apple callouts | Checkpoint 1 modular vector anatomy + occluded backing layers | **Verified (Intentional Override)** | `#22` — Preserved `#1 Original` ~70/30 proportions & ~21% relaxed lids over AI front-view stretch |
| `ChatGPT Image Dec 21, 2026 at 12_27_51 AM.png` | 6-View Turnaround (Front, 3/4 L/R, Profiles, Back) | Informed `HeadTurnX_Sweep` parallax depth & Enter/Exit body lean | **Deferred / Reference-only** *(Profiles & Back)* | Full `±90°` profile & `180°` back turn out of scope for 2.5D tutor (`limitations.md`) |
| `ChatGPT Image Dec 21, 2026 at 12_27_57 AM.png` | 3×3 Head Perspective Grid (Pass A) | `HeadPerspectiveJoystick` (`HeadTurnX_Sweep`, `HeadTurnY_Sweep`) | **Verified (4 Match / 5 Partial)** | `#39` `reference_vs_rive_head_perspective.png`: Center/L/UL/DL Match; Up/Down/R/UR/DR Partial due to 2.5D parallax limits anchored on `#1 Original`'s `-22°` 3/4-left base; AI collar buttons omitted |
| `ChatGPT Image Dec 21, 2026 at 12_28_01 AM.png` | 3×3 Head Perspective Grid (Pass B) | Cross-check reference for `HeadPerspectiveJoystick` | **Reference-only** | Alternate regen pass of `12_27_57` |
| `ChatGPT Image Dec 21, 2026 at 12_28_06 AM.png` | 15 labeled facial expressions | `L09 EmotionLayer` (`Expr_neutral`..`Expr_gentle_correction` + `EmotionMouthSolo` + `^ ^` `proud` arcs) | **Verified (15/15 Match)** | `#39` `reference_vs_rive_expressions.png` — Preserves Tier-1 silhouette, balloon cheeks & decoupled gaze |
| `ChatGPT Image Dec 21, 2026 at 12_28_11 AM.png` | 12 front hand/arm gestures | `L13 GestureLayer` (`Gest_relaxed`, `wave`, `point_left/right/up/down`, `open_palm`, `thumbs_up`, `hand_on_chin`, `shrug`, `fist_pump`, `present_object`) + 3 bonus (`none`, `demonstrate_idea`, `encourage`) | **Verified (10 Match, 1 Partial, 1 Intentional Override)** | `#39` `reference_vs_rive_gestures.png` — `hand_on_chin` partial (non-gesturing arm relaxed); `present_object` intentionally presents `#1 Original` apple vs empty clasped hands; exact `1+2+2` buttons kept |
| `ChatGPT Image Dec 21, 2026 at 12_28_15 AM.png` | 15 educational behavior poses | 11 presets in `educationalMappings.ts` + 5 composition demos | **Verified (9 Match, 2 Adaptations; 3 omitted)** | `#39` `reference_vs_rive_educational.png` — `Concept Understood` & `Lesson Completed` adapted cleanly; 3 single-use poses (cup-ear, 2-hand stop, unilateral wink) intentionally omitted |
| `ChatGPT Image Dec 21, 2026 at 12_28_25 AM.png` | 12 labeled lip-sync visemes | `L11 SpeechVisemeLayer` (`MouthVisemeSolo`: `V_neutral`..`V_speak_slight`) + `L12 MouthOpenBlendLayer` | **Verified (12/12 Match)** | `#39` `reference_vs_rive_visemes.png` — All 12 shapes matched & scaled cleanly to `#1 Original` lower face |
| `ChatGPT Image Dec 21, 2026 at 12_28_30 AM.png` | 22 labeled eye/lid/gaze/brow states | `EyeGazeJoystick`, `L07 EyeOpenBlendLayer`, `L08 EyelidBlinkLayer`, `L09 EmotionLayer` brows | **Verified (Match)** | `#33` `rig_gaze_eyelids_tilt.png` — Default `eyeOpen=1` locked to `#1 Original` ~21% relaxed lids |
| `ChatGPT Image Dec 21, 2026 at 12_28_38 AM.png` | Modular part explosion & skeleton | 169-node non-colliding pivot hierarchy + 6 `<Solo>` switchers | **Verified (Intentional Override)** | `#22`, `#33` — Rejected AI skeleton's stretched 53.5% neck Y, omitted invented ears, kept 1 front button |
| `ChatGPT Image Dec 21, 2026 at 12_28_42 AM.png` | Lighting, shading, materials & swatch strip | 66 `fillRule="clockwise"` `<Feather>` fills + 137 gradients (`45°` Top-Left key light) | **Verified (Intentional Override)** | `#22` — Used `#1 Original`'s cooler silver-taupe wig & deep crimson coat over `12_28_42` beige/scarlet swatches |
| `ChatGPT Image Dec 21, 2026 at 12_28_46 AM.png` | 16 keyframe beats (Breath, Blink/Nod, Tilt/Think, Wave/Point) | `Breath_calm/lively`, `Blink_OneShot`, `HeadGest_nod/think_tilt`, `HeadTilt_*`, `Gest_wave/point_left` | **Verified (Match)** | `#33` `rig_gaze_eyelids_tilt.png`, `rig_gestures_15.png`, `rig_activities_combos.png` |
| `ChatGPT Image Dec 21, 2026 at 12_28_51 AM.png` | 12 keyframe beats (Point/Wave transitions, Enter/Exit walk) | `Gest_point_left`, `Gest_wave`, `Act_entering`, `Act_exiting` | **Verified (Match)** | `#33` `rig_activities_combos.png` |
| `ChatGPT Image Dec 21, 2026 at 12_28_54 AM.png` | 16 keyframe beats (Realize/Jump/Approve/Fist-pump) | `Expr_realization` + `FX_Realization`, `Act_celebrating`/`Act_celebrate_oneshot`, `Gest_thumbs_up`, `Gest_fist_pump` | **Verified (Match)** | `#33`, `#39` |
