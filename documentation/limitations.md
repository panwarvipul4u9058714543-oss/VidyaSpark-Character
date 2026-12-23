# VidyaSpark 2.5D Interactive Character — Known Limitations, Trade-offs & Production Notes

**Last Updated:** 2026-12-23 (Final QA Sign-Off)  
**Scope:** Complete, honest engineering record of verified technical boundaries, reference deviations, performance caveats, and pre-launch prerequisites across the Rive 2.5D rig (`rive-project/`), exported runtime assets (`exports/`), and interactive web playground (`playground/`).

---

## 1. Certified QA Status Summary

| Deliverable | Automated / Technical Verification | Visual / Live QA Status |
|---|---|---|
| **Checkpoint 1 Neutral Character** (`vidyaspark_newton_neutral.riv/.rev`) | `0 errors, 0 warnings` (`122.2 KB` `.riv`, `204.2 KB` `.rev`) | **Certified (`PASS` 13/13, `#22`)** |
| **Full Interactive 2.5D Rig** (`vidyaspark_newton.riv/.rev`) | `0 errors, 0 warnings`, `problems: []`, `1,417`-cmd GPU sweep `0` errors (`188.5 KB` `.riv` / `86.6 KB` gzip) | **Certified (`PASS` 7/7 rig sheets + 5 Spec §33 Reference-vs-Rive plates, `#33`/`#39`, Neutral MAE `0.28%`)** |
| **Interactive Web Playground** (`playground/`) | `npm run test`: `18/18` Vitest PASS; `npm run build`: `0` errors; byte-identical `.riv` sync (`sha256: 5690a017...`) | **Certified Live in Headless Chrome WebGL2 (`#36`/`#39`):** `19/19` bound, `192.4 ms` cold load, `60.2 FPS` (`1×` & `3×`), `0` console/page errors, `0px` mobile overflow |

---

## 2. Web Runtime, Splash & Mobile Hardware Boundaries

1. **Rive Free-Plan `~2.5s` Web Intro Splash (`#39` Empirical Investigation):**
   - **What it is:** A full black canvas overlay showing the animated **"R I V E"** logo for `~2.5 s` whenever a new web runtime instance initializes a Free-plan signed `.riv` (verified in `validation/screenshots/playground/splash_web_0500ms.png` vs cleared `splash_web_3600ms.png`). Note that `CharacterViewModel` loads and binds cleanly underneath at `~192 ms` while the splash plays.
   - **Web Only (Not in CLI):** Appears **only** in the web runtime (`@rive-app/webgl2`); **NOT present** in Rive CLI GPU renders (verified at `t=0 ms` and `t=500 ms` in `validation/screenshots/rig_edu/cli_t500ms.png`).
   - **How to Remove:** Per official Rive documentation (`rive.app`), re-exporting (`--publish`) `vidyaspark_newton.riv` from a paid Rive tier starting at **Cadet** (or Voyager/Enterprise) removes the splash automatically with **zero code or RML changes**.
2. **Physical Android & iOS Devices NOT Tested (`#39` Explicit Disclosure):**
   - Performance numbers in [`documentation/performance_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/performance_report.md) (`60.2 FPS` Desktop `1×`/`3×`, `60.2–60.6 FPS` Mobile `390×844 @2×` under `4×` CPU throttle, `60.3 FPS` under `6×` CPU throttle) were measured in **desktop Headless Chrome WebGL2 with DevTools CPU throttling**.
   - **Physical Android (and iOS) phones were NOT tested.** Chrome DevTools CPU throttling simulates slower CPUs only and does not replicate real mobile GPU fragment throughput, thermal throttling, or vendor-specific Android WebGL2 drivers. On-device Android/iOS validation is recommended prior to mobile app release.
3. **WebGL2 Mandatory (`@rive-app/webgl2` Only):**
   - Because the character uses **66 native Rive `<Feather>` fills** with `fillRule="clockwise"` for 2.5D volumetric shading, Rive's `@rive-app/canvas` (Canvas2D) renderer is incompatible (drops feathering and degrades `clockwise` fill rules). Production web integrations MUST use `@rive-app/webgl2` (total first-load gzip transfer `1,438.6 KB` including cached `1,157.4 KB` `rive.wasm`; `281.2 KB` gzip excluding cached WASM).

---

## 3. 2.5D Turn Range & Reference Deviations (From `#39` Audit Plates)

4. **2.5D Head Perspective Range & Neutral Base Offset (`reference_vs_rive_head_perspective.png`):**
   - Because Neutral `(0, 0)` is locked to **Tier 1 `#1 Original`'s iconic `~-22°` 3/4-left portrait** rather than a symmetric `0°` front base, `HeadPerspectiveJoystick` sweeps smoothly from deep 3/4-left (`-1`) through near-front (`+0.5`) to slight 3/4-right (`+1`), and vertically across `±20°` without a 3D mesh exposing the bottom-up nostril underside seen in AI sheet `12_27_57`.
   - Accordingly, 4 of 9 directions graded **Match** (Center, Left, UL, DL) and 5 graded **Partial** (Up, Down, Right, UR, DR). Full `±90°` side profiles and `180°` back turnaround views (`12_27_51`) are intentionally out of scope for a 2.5D interactive tutor.
5. **Intentional Gesture & Educational Pose Adaptations (`reference_vs_rive_gestures.png`, `_educational.png`):**
   - `hand_on_chin` (**Partial**): Keeps Newton's non-gesturing viewer-left arm relaxed at his side instead of folded under his right elbow to avoid 3/4 torso/wig overlap.
   - `present_object` (**Intentional Tier-1 Override**): Proudly lifts Newton's `#1 Original` bitten green apple rather than empty clasped hands (`12_28_11`), and all gestures strictly preserve `#1 Original`'s `1 front + 2 per cuff` gold buttons.
   - `Concept Understood` & `Lesson Completed` (**Intentional Adaptations**): Combine apple presentation + realization lightbulb and farewell wave + celebration burst respectively. Three single-use AI sheet poses from `12_28_15` (cup-ear listening, two-hand stop, unilateral wink) and the standalone falling-apple gravity drop from `Six-pose` *Demonstrating* are omitted/deferred.
6. **Dual-Mode Arm Switching (`HoldApple` ↔ `GestureArm`):**
   - To guarantee pixel-accurate lock on `#1 Original`'s apple-holding hands (`Gest_none` / `Gest_present_object`), `LeftArmModeSolo`/`RightArmModeSolo` swaps between the locked apple-hold artwork and articulated 2-segment gesture sleeves (`200ms` state transition with instant frame-0 `<Solo>` hold switch).

---

## 4. Speech, State Machine & Source Asset Caveats

7. **Simulated Speech Approximation vs Real Audio-Clock-Synchronized Lip-Sync:**
   - The Playground includes a clearly labeled **Simulated Speech Approximation** (`createSimulatedSpeechTimeline`) driven by English grapheme heuristics for offline testing. It is **NOT true audio-synchronized lip-sync**.
   - Production VidyaSpark integration must attach real TTS audio (`createHtmlAudioClock` / `createAudioContextClock`) plus phoneme-aligned `VisemeKeyframe[]` timestamps into `SpeechVisemeScheduler.start(timeline, audioClock)`.
8. **`speaking=true` Auto-Cycle vs Explicit External Visemes (`L11 SpeechVisemeLayer`):**
   - When `speaking=true` is written to Rive's `CharacterViewModel`, `L11 SpeechVisemeLayer` runs Rive's built-in looping `Speaking_AutoCycle` (which overrides discrete `mouthShape` transitions).
   - For frame-exact external TTS viseme timelines driving all 12 `MouthVisemeSolo` shapes, drive `mouthShape` + `mouthOpen` with Rive's internal `speaking` boolean kept `false` (or add a dedicated `autoSpeak` boolean in a future rig revision).
9. **`reset` Trigger & No Source Video References:**
   - `RiveCharacterAdapter` fires `vmi.trigger("reset").trigger()` and resets all 16 stateful ViewModel properties to defaults (smoothly returning every enum/blend layer in `45–200ms`), while `Blink_OneShot` (`167ms`) and `Act_celebrate_oneshot` (`733ms`) self-recover cleanly via `exitTime="100"`.
   - Zero motion-reference videos existed in Google Drive (`references/motion-references/` is empty); all timing curves were authored from static keyframe sheets and 2D animation principles.

---

## 5. Pre-Launch Commercial Licensing Prerequisite

10. **VectorStock Reference IP Clearance (`VectorStock.com/22653990`):**
    - While 100% of `rive-project/scene.rml` is freshly authored native vector geometry (zero pixels copied from `references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg`, watermark banner excluded) and the user reviewed this notice on 2026-12-23, **commercial/public VidyaSpark launch** still requires confirming an appropriate VectorStock Extended/Commercial License (covering interactive rigged character animation for `#22653990`), illustrator assignment, or an original brand-redesign pass.
