# VidyaSpark 2.5D Interactive Character — Known Limitations, Trade-offs & Roadmap (Draft)

**Last Updated:** 2026-12-23  
**Scope:** Honest engineering record of current technical boundaries, QA status, and intentional trade-offs across the Rive 2.5D rig (`rive-project/`), exported runtime assets (`exports/`), and browser playground (`playground/`).

---

## 1. Current Verification Status (As of 2026-12-23)

| Deliverable | Build / CLI Status | Visual / Live QA Status |
|---|---|---|
| **Checkpoint 1 Neutral Character** (`vidyaspark_newton_neutral.riv/.rev`) | `0 errors, 0 warnings` (`122.2 KB` `.riv`) | **QA-Verified (`PASS` 13/13, `#22`)** |
| **Full Interactive 2.5D Rig** (`vidyaspark_newton.riv/.rev`) | `0 errors, 0 warnings`, `problems: []` (`188.5 KB` `.riv`) | **Rig QA Certified (`PASS` 7/7 contact sheets, `#33`, MAE `0.28%` vs Round 3)** |
| **Interactive Web Playground** (`playground/`) | `npm run test` (`18/18`) & `npm run build` clean; `app-engineer` live Chrome self-check `19/19` bound, `60 FPS` (`1×` & `3×`, `#34`) | **Pending Independent `visual-verifier` Playground QA** |

---

## 2. Rendering & Platform Constraints

1. **WebGL2 Mandatory (`@rive-app/webgl2` Only):**
   - The character relies on **66 native Rive `<Feather>` fills** with `fillRule="clockwise"` for its signature 2.5D soft cheek volume, wig depth shadows, and coat shading.
   - Rive's `@rive-app/canvas` (Canvas2D) renderer **does not support Vector Feathering** and degrades `clockwise` fill rules to `nonZero`. Host web apps MUST embed `@rive-app/webgl2` (or native Rive Renderer on iOS/Android/Flutter) and provide a graceful fallback message if a legacy browser lacks WebGL2.
2. **Vector Complexity vs Multi-Instance Scaling:**
   - The pure-vector Baroque powdered wig + 12 visemes + 14 hand poses totals `512` `Shape`/`PointsPath` nodes (`3,644` cubic vertices, `66` Feathers). At `188.5 KB` compressed `.riv`, `app-engineer`'s headless Chrome WebGL2 telemetry (`#34`) measured **`60 FPS` (`16.7 ms/frame`)** on both `1×` desktop and `3×` synchronized multi-character stress mode (`loadTimeMs: ~394–558 ms`), though very low-end mobile GPUs should still be profiled when spawning >3 simultaneous feathered instances.
   - **Rive Free-Plan Intro Splash:** Because `vidyaspark_newton.riv` was exported under a free-tier Rive CLI account, the Rive WebGL2 runtime displays a built-in `~2.5s` intro watermark splash on initial canvas load (`#34`) before revealing the live character; upgrading to a paid Rive plan removes this splash on re-export.
3. **2.5D Head Perspective Range (`±28°` Yaw, `-20°..+22°` Pitch):**
   - `HeadPerspectiveJoystick` delivers convincing 2.5D depth parallax across all 9 target directions (Center, L, R, U, D, UL, UR, DL, DR), including near/far eye foreshortening, nose crossing, and counter-shifting back wig curls.
   - It is **not a full 360° 3D turn** (full side profile `±90°` and rear back view from turnaround sheet `12_27_51` are intentionally out of scope for a front-facing 2.5D tutor).

---

## 3. Rig & State Machine Behavioral Caveats

4. **`speaking=true` vs Explicit External Viseme Timeline (`L11 SpeechVisemeLayer`):**
   - Inside `CharacterController`, `SpeechVisemeLayer` prioritizes `speaking == true` → `Speaking_AutoCycle` (a looping 60-frame autonomous mouth animation inside Rive), while explicit 12-viseme switching (`mouthShape == "aa" | "ee" | ...`) activates when `speaking == false`.
   - **Implication for Real TTS Lip-Sync:** When an external audio-clock-synced viseme engine (or `SpeechVisemeScheduler`) wants frame-exact discrete viseme playback, the adapter must either keep Rive's internal `speaking` boolean `false` while updating `mouthShape` + `mouthOpen`, OR `SpeechVisemeLayer` can be updated in a future pass to add an explicit `visemeDriven` / `autoSpeak` boolean distinguishing autonomous babble from timestamped viseme playback.
5. **Simulated Speech Approximation vs Real Audio Lip-Sync:**
   - The Playground includes a clearly labeled **Simulated Speech Approximation** (`createSimulatedSpeechTimeline`) built from English grapheme heuristics for offline testing. It is **NOT true audio-synchronized lip-sync**—production VidyaSpark deployment must feed real TTS audio (`HTMLAudioElement` / `AudioContext`) + phoneme-aligned `VisemeKeyframe[]` timestamps into `SpeechVisemeScheduler.start(timeline, audioClock)`.
6. **`reset` Trigger Granularity:**
   - `reset` is exported on `CharacterViewModel` and fired by `RiveCharacterAdapter`, which simultaneously writes all 16 stateful properties back to `DEFAULT_CHARACTER_STATE` (smoothly returning every enum and 1D blend layer to neutral within `45–200ms`).
   - Inside RML, `L02 CelebrateTriggerLayer` (`733ms`) and `L08 EyelidBlinkLayer` (`167ms`) always self-recover automatically via `exitTime="100"`, so `reset` does not hard-cut an in-flight `167ms` blink or `733ms` hop mid-air.
7. **Dual-Mode Arm Switching (`HoldApple` vs `GestureArm`):**
   - To guarantee **100% pixel lock** on Approved Round 3's hand-on-apple silhouette (`Gest_none` & `Gest_present_object`), arms switch via `LeftArmModeSolo`/`RightArmModeSolo` between untouched Round 3 apple-hold artwork and articulated 2-segment gesture sleeves (`200ms` state transition crossfade; `<Solo>` `activeComponentId` switches cleanly on frame 0 via `hold` keyframe).
   - The `Demonstrating` gravity apple-drop prop physics from `Six-pose powdered-wig character sheet.png` is not yet wired as a separate physics-falling apple animation (currently `present_object` showcases the bitten apple and `demonstrate_idea` uses a free-hand teaching pose).
8. **No Source Motion-Reference Videos:**
   - Zero MP4/MOV/GIF motion references existed in Google Drive (`references/motion-references/` is empty). All animation timing curves (breathing `3.0s`, blink `167ms` every `4.0s`, celebration hop `733ms`, enter/exit `670–700ms`) were engineered from 2D animation principles and the static keyframe sheets (`12_28_46`, `12_28_51`, `12_28_54`).

---

## 4. Legal & Commercial Launch Prerequisite

9. **VectorStock Reference IP Clearance (`VectorStock.com/22653990`):**
   - Although 100% of `rive-project/scene.rml` is freshly authored native vector geometry (zero copied pixels, watermark excluded) and the user reviewed this notice on 2026-12-23, **commercial/public VidyaSpark launch** still requires confirming an appropriate VectorStock Extended/Commercial License (covering interactive rigged character animation for `#22653990`), illustrator assignment, or an original brand-redesign pass.
