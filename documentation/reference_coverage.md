# VidyaSpark 2.5D Interactive Character — Reference Coverage Matrix

**Last Updated:** 2026-12-23 (Checkpoint 1 — Round 3 Balloon-Cheek & Full-Original-Match Refinement)  
**Source Inventory:** [`documentation/reference_manifest.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/reference_manifest.md) (21 reference images, 0 videos, 0 PSD/SVG files)  
**Status Legend:** `Not started` | `In progress` | `Implemented (pending QA)` | `Verified` | `Reference-only (non-runtime)`

> **Checkpoint 1 Gate Policy:** Per project plan, ONLY the **Neutral 2.5D Character Reconstruction** (`#1 Original` identity, modular artwork hierarchy, lighting/shading baseline) is `In progress` right now. All rigging, 2.5D head turns, eye gaze/blink, expressions, lip-sync visemes, gestures, educational behaviors, entrance/exit cycles, and State Machine integration (Phases 5–15) are honestly marked **`Not started`** pending Checkpoint 1 visual sign-off.

---

## 1. Phase-Level Coverage Summary

| Target Phase / Subsystem | Mapped Reference Files | Total Reference Panels | Status |
|---|---|---:|---|
| **Checkpoint 1 — Neutral 2.5D Character & Shading Baseline** | `#1 Original`, `12_27_40`, `12_28_38` *(part list)*, `12_28_42` *(shading)* | 1 hero + 3 baseline sheets | **In progress** *(Round 3 balloon-cheek volume refinement + `.riv`/`.rev` disk export)* |
| **Phase 5 — Skeleton, IK/FK Limbs & 2.5D Head Turn (Yaw/Pitch)** | `12_27_51`, `12_27_57`, `12_28_01`, `12_28_38` *(skeleton/bend)* | 24 turnaround/perspective panels | **Not started** |
| **Phase 6 — Idle Micro-Life (Breathing, Blink, Subtle Sway)** | `Four-pose powdered-wig...`, `12_28_46` *(Rows 1–2)* | 12 panels | **Not started** |
| **Phase 7 — Eyes, Eyelids, 9-Way Gaze & Eyebrow Controls** | `12_28_30`, `Four gaze poses...` | 26 panels | **Not started** |
| **Phase 8 — Lip-Sync & 12 Phoneme Visemes** | `12_28_25` | 12 panels | **Not started** |
| **Phase 9 — Core & Extended Facial Expressions (15 Moods)** | `12_28_06`, `Powdered Wig Character Emotion Sheet` | 19 panels | **Not started** |
| **Phase 10 — Hand Swaps, Arm Gestures & Apple Prop States** | `12_28_11`, `12_28_46` *(Rows 3–4)*, `12_28_51` *(Rows 1–2)* | 26 panels | **Not started** |
| **Phase 11 — Conversational & Pedagogical Tutor Behaviors** | `Giant-face...`, `Six-pose...`, `12_28_15` | 27 panels | **Not started** |
| **Phase 12 — Celebrations, Reactions, Gravity Demo & Enter/Exit** | `Six poses of a tiny aristocrat`, `12_28_51` *(Rows 3–4)*, `12_28_54` | 28 panels | **Not started** |
| **Phase 13–15 — State Machine, ViewModel Binding, Exports & Web QA** | All 21 references unified | Full rig | **Not started** |

---

## 2. File-by-File & Panel-by-Panel Traceability Matrix

### 2.1 Tier 1 — Ultimate Identity Authority (`references/original/`)

| File | Panel / Content | Target Rive Behavior / Component | Target Phase | Status | Notes |
|---|---|---|---|---|---|
| `fbc58034a3871f099f91b4a0f9d313b1.jpg` | Full-body 3/4-left Sir Isaac Newton holding bitten green apple *(art `700×1000`, excl. VectorStock footer)* | Master neutral pose, silhouette, ~70/30 proportions, 7-cluster Baroque wig, balloon-volume cheeks & jowl/chin contour, relaxed ~22% eyelids, mauve orbital rings, coral bulbous nose, 1 front + 2 cuff gold buttons, sampled hex palette, bitten green apple | **Checkpoint 1** | **In progress (Round 3)** | Round 2 passed 13/13 QA; Round 3 balloon-cheek volume polish, full-original overlay check & `rive 1.16.0` `.riv`/`.rev` disk export underway (`character-artist` → `visual-verifier`) |

---

### 2.2 Tier 2 — High-Fidelity 3/4 Pose & Behavioral Sheets (`references/character-sheets/`)

| File | Panel | Target Rive Behavior / Input | Target Phase | Status |
|---|---|---|---|---|
| `Four gaze poses with a green apple.png` | 1. Look left | `lookX = -1.0` gaze tracking (with relaxed lids + apple held) | Phase 7 | **Not started** |
| `Four gaze poses with a green apple.png` | 2. Look right | `lookX = +1.0` gaze tracking | Phase 7 | **Not started** |
| `Four gaze poses with a green apple.png` | 3. Look up | `lookY = +1.0` gaze tracking | Phase 7 | **Not started** |
| `Four gaze poses with a green apple.png` | 4. Look down | `lookY = -1.0` gaze tracking | Phase 7 | **Not started** |
| `Four-pose powdered-wig apple caricature sheet.png` | 1. Idle | Base neutral idle pose (`Idle` state) | Checkpoint 1 / Phase 6 | **In progress** *(static pose in CP1; loop in Phase 6)* |
| `Four-pose powdered-wig apple caricature sheet.png` | 2. Breathing | Looping chest/shoulder breathing timeline + subtle lid relax | Phase 6 | **Not started** |
| `Four-pose powdered-wig apple caricature sheet.png` | 3. Blinking | Auto-blink timeline (skin-filled closed lids inside mauve rings) | Phase 6 / Phase 7 | **Not started** |
| `Four-pose powdered-wig apple caricature sheet.png` | 4. Subtle movement | Idle micro-sway + wig curl spring follow-through | Phase 6 | **Not started** |
| `Giant-face character pose sheet.png` | 1. Speaking | `Speaking` state (open gesturing right palm, apple in left hand, active visemes) | Phase 8 / Phase 11 | **Not started** |
| `Giant-face character pose sheet.png` | 2. Listening | `Listening` state (head tilt + left hand cupped near ear, apple in right hand) | Phase 11 | **Not started** |
| `Giant-face character pose sheet.png` | 3. Nodding | `Nod` trigger (closed lids, downward head pitch arc, wig lag) | Phase 11 | **Not started** |
| `Giant-face character pose sheet.png` | 4. Thinking | `Thinking` state (right finger on chin, gaze up-right, apple in left hand) | Phase 11 | **Not started** |
| `Giant-face character pose sheet.png` | 5. Curiosity | `Curiosity` state (lean forward inspecting bitten apple closely in right hand) | Phase 11 | **Not started** |
| `Giant-face character pose sheet.png` | 6. Realization | `Realization` ("Aha!") trigger (raised index finger, wide smile, 3 orange burst rays, apple in left hand) | Phase 11 | **Not started** |
| `Powdered Wig Character Emotion Sheet.png` | 1. Happy | `mood = Happy` (warm closed smile, soft brows, holding apple) | Phase 9 | **Not started** |
| `Powdered Wig Character Emotion Sheet.png` | 2. Surprised | `mood = Surprised` (wide eyes, small `O` mouth, both hands up, apple hidden) | Phase 9 | **Not started** |
| `Powdered Wig Character Emotion Sheet.png` | 3. Concerned | `mood = Concerned` (inner-raised sad brows, droopy lids, hands clasped, apple hidden) | Phase 9 | **Not started** |
| `Powdered Wig Character Emotion Sheet.png` | 4. Excited | `mood = Excited` (wide open happy mouth w/ tongue, both fists raised + gold burst rays, apple hidden) | Phase 9 | **Not started** |
| `Six poses of a tiny aristocrat.png` | 1. Celebrating | `Celebrate` trigger (airborne jump, happy `^ ^` closed eyes, open mouth, fists up, confetti VFX) | Phase 12 | **Not started** |
| `Six poses of a tiny aristocrat.png` | 2. Waving | `Wave` trigger (smiling right-hand open palm wave, apple hidden) | Phase 10 / Phase 12 | **Not started** |
| `Six poses of a tiny aristocrat.png` | 3. Fist pump | `FistPump` trigger (determined grin, raised right fist + motion ticks) | Phase 12 | **Not started** |
| `Six poses of a tiny aristocrat.png` | 4. Enter | `Enter` transition (brisk walk-in stride holding apple) | Phase 12 | **Not started** |
| `Six poses of a tiny aristocrat.png` | 5. Exit | `Exit` transition (walk-out stride w/ coat hem flare holding apple) | Phase 12 | **Not started** |
| `Six poses of a tiny aristocrat.png` | 6. Return to idle | Settle transition back into hero neutral idle stance | Phase 12 | **Not started** |
| `Six-pose powdered-wig character sheet.png` | 1. Explaining | `Explaining` state (right open palm presenting, mouth speaking, apple in left hand) | Phase 11 | **Not started** |
| `Six-pose powdered-wig character sheet.png` | 2. Pointing | `PointLeft` trigger (extended right arm pointing left, left fist on hip) | Phase 10 / Phase 11 | **Not started** |
| `Six-pose powdered-wig character sheet.png` | 3. Demonstrating | `DropApple` gravity demonstration trigger (right hand releasing apple w/ vertical drop lines; keep bitten apple per Tier 1!) | Phase 12 | **Not started** |
| `Six-pose powdered-wig character sheet.png` | 4. Encouraging | `Encouraging` state (warm smile, open inviting right palm) | Phase 11 | **Not started** |
| `Six-pose powdered-wig character sheet.png` | 5. Approving | `Approving` trigger (happy closed-arc eyes, right thumbs up) | Phase 11 | **Not started** |
| `Six-pose powdered-wig character sheet.png` | 6. Gentle correction | `GentleCorrection` state (empathetic inner-raised brows, gentle index finger wag w/ motion ticks, left hand on chest) | Phase 11 | **Not started** |

---

### 2.3 Tier 3 — Technical Construction, Turnaround, Viseme, Eye, Rig & Keyframe Sheets (`references/character-sheets/`)

| File | Panels / Scope | Target Rive Behavior / Component | Target Phase | Status | Tier 1 Override Notes |
|---|---|---|---|---|---|
| `ChatGPT Image Dec 21, 2026 at 12_27_40 AM.png` | 6 panels: Front, 3/4 Left, Face zoom, Torso/Apple zoom, Wig roll detail, Hand+Apple detail | Feature anatomy & occluded front-torso/wig roll reference | **Checkpoint 1** *(ref)* / Phase 5 *(front view)* | **In progress** *(baseline ref)* | Override wide eyes & 34% body stretch with `#1 Original` |
| `ChatGPT Image Dec 21, 2026 at 12_27_51 AM.png` | 6 panels: Front, 3/4 Left, Left Profile, Back, 3/4 Right, Right Profile | 2.5D head-turn depth/nose projection reference (`±28°`); Left/Right Profile for walk Enter/Exit | Phase 5 & Phase 12 | **Not started** | Back view is `Reference-only` unless full 360° turn requested |
| `ChatGPT Image Dec 21, 2026 at 12_27_57 AM.png` | 9 panels (3×3 Pass A): Up-L, Up-C, Up-R; Mid-L, Mid-C, Mid-R; Down-L, Down-C, Down-R | 2.5D `Joystick` Head Yaw × Pitch (`headYaw`, `headPitch`) parallax & foreshortening targets | Phase 5 | **Not started** | Omit AI-invented gold collar lapel buttons |
| `ChatGPT Image Dec 21, 2026 at 12_28_01 AM.png` | 9 panels (3×3 Pass B — alternate regen pass of `12_27_57`) | Secondary cross-check for 3×3 head yaw/pitch contours | Phase 5 | **Not started** | Same 9 poses as `12_27_57`; omit collar buttons |
| `ChatGPT Image Dec 21, 2026 at 12_28_06 AM.png` | 15 labeled expressions: Neutral, Happy, Curious, Thinking, Confused, Surprised, Concerned, Excited, Realization, Encouraging, Proud, Focused, Listening, Skeptical, Gentle correction | `mood` ViewModel enum / BlendState & expression layer presets | Phase 9 | **Not started** | Keep `#1 Original` relaxed lids on Neutral; keep long drooping nose; omit collar buttons |
| `ChatGPT Image Dec 21, 2026 at 12_28_11 AM.png` | 12 front hand/arm poses: Arms down, Wave, Point L, Point R, Index up, Point down, Present palm L, Thumbs up, Chin tap, Both palms open, Fist raised, Hands clasped | `LeftHand`/`RightHand` `Solo` pose library + IK/FK arm targets (`appleState = Hidden`) | Phase 10 | **Not started** | Keep ~70/30 proportions & 1 front coat button |
| `ChatGPT Image Dec 21, 2026 at 12_28_15 AM.png` | 15 educational acting poses: Explaining, Attentive wait, Listening, Thinking, Encouraging, Pointing R, Counting/Demonstrating, Hinting, Gentle stop, Surprised, Aha!, Concerned, Wink+ThumbsUp, Celebrating, Welcoming | Coordinated full-body tutor presets combining head roll, gaze, mood & arm gestures | Phase 11 | **Not started** | Pair with toggleable `AppleProp` |
| `ChatGPT Image Dec 21, 2026 at 12_28_25 AM.png` | 12 labeled lip-sync visemes: Neutral, M B P, A, E EE, O, U OO, F V, L, TH, S Z, Smile, Speaking | `Mouth` `Solo` / vector-morph lip-sync system driven by `visemeId` (`0..11`) | Phase 8 | **Not started** | Match `#3B0B10` interior, `#F78A84` tongue, `#FFFFFF` teeth |
| `ChatGPT Image Dec 21, 2026 at 12_28_30 AM.png` | 22 labeled eye/brow panels: 5 Eyelid states (Fully open, Slightly relaxed, Half closed, Fully closed, Squinting), 9 Gaze directions (Center + 8 compass), 8 Eyebrow states (Neutral, Both raised, Both lowered, L raised, R raised, Curious asymmetry, Concerned, Focused) | Complete `LeftEye`/`RightEye` clipping rig, blink/squint aperture, `lookX`/`lookY` Joystick, independent L/R brow height & tilt | Phase 7 | **Not started** | Default idle = *Slightly relaxed* (~22% droop) matching `#1 Original` |
| `ChatGPT Image Dec 21, 2026 at 12_28_38 AM.png` | Modular part explosion (Back Wig, Front Wig, Head, Eye Rings, Pupils, Lids, Brows, Nose, Mouth, Neck, Coat, Cravat, Cuffs, Apple, Arms, Hands, Legs, Shoes) + 14-joint skeleton + 2 elbow bend guides | Modular Rive hierarchy (`Checkpoint 1` — **In progress**) + Bone/IK skeleton & elbow crease rigging (`Phase 5` — **Not started**) | **Checkpoint 1** & Phase 5 | **In progress** *(hierarchy)* / **Not started** *(bones)* | **CRITICAL:** Do NOT copy skeleton's stretched 53.5% neck Y; omit invented ears; keep 1 front coat button |
| `ChatGPT Image Dec 21, 2026 at 12_28_42 AM.png` | Shaded vs flat front compare, 45° Top-Left lighting arrow, 6 surface studies (Face/Nose, Cravat/Coat, Wig curl roll, Glossy nose, Bitten apple, Shoes) + 8×3 swatch strip | 2.5D lighting direction, specular pill highlights, and material shading reference | **Checkpoint 1** | **In progress** | **Use `#1 Original` sampled hexes**, NOT `12_28_42`'s warmer beige wig / scarlet red swatches |
| `ChatGPT Image Dec 21, 2026 at 12_28_46 AM.png` | 16 keyframe beats (4×4): Row 1 Breathing, Row 2 Blink+Nod, Row 3 Head tilts+Think, Row 4 Wave+Invite+Point | Keyframe timing & anticipation curves for Idle, Nod, Tilt, Think, Wave | Phase 6 & Phase 10 | **Not started** | Apply to `#1 Original` proportions |
| `ChatGPT Image Dec 21, 2026 at 12_28_51 AM.png` | 12 keyframe beats (3×4): Row 1 Point transition, Row 2 Wave transition, Row 3 Walk-in (profile→3/4→front), Row 4 Walk-out (front→3/4→profile) | Transition curves for Point/Wave and Enter/Exit walk cycles | Phase 10 & Phase 12 | **Not started** | Sync coat hem & wig lag to walk stride |
| `ChatGPT Image Dec 21, 2026 at 12_28_54 AM.png` | 16 keyframe beats (4×4): Row 1 Realize/Surprise, Row 2 Celebrate jump (anticipation→airborne→land→settle), Row 3 Approve/Present, Row 4 Confident fist-pump | Keyframe timing & squash/stretch arcs for Celebration jump, Approval, and Fist-pump | Phase 11 & Phase 12 | **Not started** | Ground shadow scales down during airborne jump frame |

---

## 3. Uncovered / Missing Reference Gaps (Engineered During Phases 5–15)
- **Motion Timing Videos (`references/motion-references/` = 0 files):** No video/GIF timing curves exist; blink speed (`~140 ms`), breathing cadence (`~3.6 s`), wig spring damping, and anticipation/overshoot easing will be authored from standard 2D animation principles and validated visually via `rive --commands` frame captures.
- **Audio Lip-Sync Triggers:** No sample audio files provided; Phase 8 will wire the 12 visemes cleanly to a `ViewModel` `visemeId` numeric input (`0..11`) plus a synthetic demo speech timeline for QA verification.
