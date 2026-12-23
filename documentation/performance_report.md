# VidyaSpark 2.5D Interactive Character — Performance, Lifecycle & Runtime Report

**Project:** VidyaSpark 2.5D Interactive Character (Sir Isaac Newton)  
**Measured Build:** `exports/runtime/vidyaspark_newton.riv` (`193,029 B`) running in `playground/` (`@rive-app/webgl2@2.61.0` + Vite `6.4.6` production `dist/` served via `vite preview`)  
**Test Host:** macOS (`Apple Silicon`, Google Chrome Headless WebGL2 `--use-gl=angle --enable-webgl --ignore-gpu-blocklist`) via Chrome DevTools Protocol  
**Important Hardware Disclosure:** **Physical Android (and physical iOS) devices were NOT tested.** All mobile performance figures below were collected on macOS Chrome using `390 × 844 px` (`DPR = 2`) mobile viewport emulation with Chrome DevTools `Emulation.setCPUThrottlingRate` (`4×` and `6×`), which approximates slower mobile CPUs but does **not** measure real mobile GPU fragment throughput, thermal throttling, or mobile WebGL2 driver quirks.

---

## 1. Measured Asset, WASM & Production Bundle Sizes

All sizes below were measured directly on disk (`os.path.getsize` + `gzip` level 9) on the certified production build:

| Artifact | Path | Raw Size (Bytes) | Raw Size (KB) | Gzip Size (KB) | Notes |
|---|---|---:|---:|---:|---|
| **Production Runtime `.riv`** | [`exports/runtime/vidyaspark_newton.riv`](file:///Users/apple/Downloads/VidyaSpark-Character/exports/runtime/vidyaspark_newton.riv) | `193,029 B` | `188.5 KB` | `86.6 KB` | Byte-identical copy in `playground/public/assets/vidyaspark_newton.riv` (`≤ 500 KB` budget) |
| **Neutral Lock `.riv` Backup** | [`exports/runtime/vidyaspark_newton_neutral.riv`](file:///Users/apple/Downloads/VidyaSpark-Character/exports/runtime/vidyaspark_newton_neutral.riv) | `125,104 B` | `122.2 KB` | `66.5 KB` | Approved Checkpoint 1 neutral snapshot |
| **Editable Production `.rev`** | [`exports/editable/vidyaspark_newton.rev`](file:///Users/apple/Downloads/VidyaSpark-Character/exports/editable/vidyaspark_newton.rev) | `365,744 B` | `357.2 KB` | `166.1 KB` | Authoring backup (not shipped to clients) |
| **Editable Neutral `.rev`** | [`exports/editable/vidyaspark_newton_neutral.rev`](file:///Users/apple/Downloads/VidyaSpark-Character/exports/editable/vidyaspark_newton_neutral.rev) | `209,140 B` | `204.2 KB` | `104.4 KB` | Authoring backup (not shipped to clients) |
| **Rive WebGL2 WASM** | `playground/public/wasm/rive.wasm` | `2,866,296 B` | `2,799.1 KB` | `1,157.4 KB` | Loaded locally via `RuntimeLoader.setWasmUrl('/wasm/rive.wasm')`; cached across sessions |
| **Rive Fallback WASM** | `playground/public/wasm/rive_fallback.wasm` | `2,898,132 B` | `2,830.2 KB` | `1,172.2 KB` | Fallback binary (not fetched when WebGL2 succeeds) |
| **Rive JS Runtime Chunk** | `playground/dist/assets/rive-webgl2-*.js` | `399,795 B` | `390.4 KB` | `100.5 KB` | `@rive-app/webgl2@2.61.0` JS wrapper |
| **Playground App JS Chunk** | `playground/dist/assets/index-*.js` | `290,829 B` | `284.0 KB` | `85.4 KB` | UI, protocol validator, educational mappings, speech scheduler, Lucide icons |
| **React Vendor Chunk** | `playground/dist/assets/react-*.js` | `12,352 B` | `12.1 KB` | `4.2 KB` | React runtime chunk |
| **Stylesheet CSS** | `playground/dist/assets/index-*.css` | `19,618 B` | `19.2 KB` | `4.0 KB` | Tailwind + studio styling |
| **HTML Entry** | `playground/dist/index.html` | `1,015 B` | `1.0 KB` | `0.5 KB` | Entry document |
| **Total First-Load Transfer (App + Rive JS + `.riv` + WASM)** | — | `3,782,934 B` | `3,694.3 KB` | **`1,438.6 KB`** | Excluding WASM (cached once per origin): **`281.2 KB` gzipped** |

---

## 2. Measured Runtime Load Time, FPS, Frame Time & JS Heap

Measured via Chrome DevTools Protocol (`requestAnimationFrame` delta sampling over `2,000 ms` active windows + `Performance.getMetrics` `JSHeapUsedSize` / `JSHeapTotalSize`) while driving live multi-layer animation (`activity=explaining`, `emotion=realization`, `gesture=demonstrate_idea`, `speaking=true`, `headTurnX=0.3`, `headTurnY=0.2`, `lookX=0.4`, `energy=0.9`):

### 2.1 Asset Load & Binding Latency
- **Cold Local Load (`1×` Desktop, `vite preview` localhost):** **`192.4 ms`** (across two independent QA runs: `192.4 ms` and `194.1 ms`) from `adapter.initialize()` to `status === "ready"` with **`19/19` `CharacterViewModel` properties bound** (`missingProperties: []`).
- **Console / Page Errors across all benchmark scenarios:** **`0` console errors, `0` uncaught exceptions**.

### 2.2 Frame Rate, Frame Time & JS Heap Matrix (Measured Only)

| Scenario | Viewport / DPR | Instances | CPU Throttling | Measured FPS (`rAF`) | Avg Frame Time | p95 Frame Time | Max Frame Time | JS Heap Used | JS Heap Total |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Desktop 1× Baseline** | `1440×940` @1× | `1` | `1×` (none) | **`60.2 FPS`** | `16.61 ms` | `16.70 ms` | `16.80 ms` | `4.94 MB` | `6.50 MB` |
| **Desktop 3× Multi-Char** | `1440×940` @1× | `3` | `1×` (none) | **`60.2 FPS`** | `16.62 ms` | `16.70 ms` | `16.80 ms` | `6.34 MB` | `9.50 MB` |
| **Mobile 1× (4× CPU)** | `390×844` @2× | `1` | **`4×`** | **`60.2 FPS`** | `16.61 ms` | `16.80 ms` | `16.80 ms` | `5.50 MB` | `7.50 MB` |
| **Mobile 3× (4× CPU)** | `390×844` @2× | `3` | **`4×`** | **`60.6 FPS`** | `16.51 ms` | `16.70 ms` | `16.80 ms` | `5.57 MB` | `9.25 MB` |
| **Mobile 1× (6× CPU)** | `390×844` @2× | `1` | **`6×`** | **`60.3 FPS`** | `16.57 ms` | `16.80 ms` | `16.80 ms` | `5.89 MB` | `7.50 MB` |

**Interpretation & Caveats:**
- Under `4×` and `6×` Chrome CPU throttling on a `390×844 @2×` mobile viewport, JavaScript/WASM CPU overhead remained well inside the `16.67 ms` 60 Hz frame budget (`maxFrameMs = 16.80 ms`), and JS heap stayed compact (`4.94–6.34 MB`).
- Note that `Performance.getMetrics().JSHeapUsedSize` measures the V8 JS heap only (it does not include WebGL2 GPU texture/framebuffer memory or native WASM linear memory outside JS heap), and host macOS GPU rasterization is faster than entry-level mobile GPUs. **Physical mid/low-tier Android device profiling is still required before production rollout**, especially for the `66` `<Feather>` vector feathering fills at high DPR or `3×` simultaneous canvases.

---

## 3. Lifecycle, Background Pause & Cleanup Verification

All three mobile battery/memory lifecycle safeguards in [`playground/src/character-controller/RiveCharacterAdapter.ts`](file:///Users/apple/Downloads/VidyaSpark-Character/playground/src/character-controller/RiveCharacterAdapter.ts) were verified live in headless Chrome:

| Lifecycle Safeguard | Test Performed | Measured Result | Status |
|---|---|---|---|
| **Tab Hidden Auto-Pause (`document.hidden`)** | Toggled `document.hidden` `false → true → false` and dispatched `visibilitychange` | `beforePaused: false` → `hiddenPaused: true` (`pauseReason: "tab-hidden"`, `rive.pause()` called) → `restoredPaused: false` (`pauseReason: null`, `rive.play()` called) | **PASS** |
| **Off-Screen Auto-Pause (`IntersectionObserver`)** | Prepended `2,600 px` spacer pushing stage outside viewport (`threshold: 0.05`), then removed spacer | `offscreenPaused: true` (`pauseReason: "offscreen"`) → `returnedPaused: false` (`pauseReason: null`) | **PASS** |
| **Resource Disposal (`rive.cleanup()`)** | Switched Multi-Character mode `3× → 1×` (unmounting 2 secondary `RiveCharacterAdapter` instances) | Active `<canvas>` count `3 → 1`; JS heap dropped `6.34 MB → 5.82 MB`; primary instance remained `status: "ready"` with `0` WebGL/console errors | **PASS** |

---

## 4. Investigation: "~2.5s Rive Free-Plan Intro Splash"

Triggered by observation in `#34`, we ran direct empirical captures across both the web runtime and the local Rive CLI, cross-checked against official Rive documentation (`rive.app`):

1. **What it is visually (Empirically Verified):**
   - Captured in [`validation/screenshots/playground/splash_web_0500ms.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/screenshots/playground/splash_web_0500ms.png) at `t = 500 ms` after `onLoad`: the `@rive-app/webgl2` canvas renders a full black overlay displaying the animated **"R I V E"** logo splash for roughly `~2.5 seconds` before clearing to reveal Newton cleanly ([`splash_web_3600ms.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/screenshots/playground/splash_web_3600ms.png)).
   - Underneath the splash, `onLoad` already fired (`192.4 ms`) and all `19/19` `CharacterViewModel` properties are bound and accepting updates.
2. **CLI Renders vs Web Runtime (Empirically Verified):**
   - **Web runtime (`@rive-app/webgl2` loading exported `vidyaspark_newton.riv`):** **YES — plays the ~2.5 s Rive intro splash** on every new `Rive` instance startup (including newly mounted `2×`/`3×` instances).
   - **Local Rive CLI renders (`rive rive-project --screenshot` / `--commands`):** **NO splash** — verified at `t = 0 ms` and `t = 500 ms` ([`validation/screenshots/rig_edu/cli_t500ms.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/screenshots/rig_edu/cli_t500ms.png)), which renders Newton immediately because local CLI preview/render compiles an unsigned in-memory preview rather than loading a Free-plan published `.riv` in a runtime.
3. **Why it happens & What removes it (Official Rive Docs Facts):**
   - On Rive's **Free plan**, exported `.riv` files are cryptographically signed with Free-tier status so Rive runtimes automatically display the Rive intro splash screen / watermark.
   - Per official Rive pricing/export documentation (`rive.app`), **upgrading the exporting Rive account to a paid plan — starting with the Cadet plan (or higher: Voyager / Enterprise) — and re-exporting (`rive rive-project --publish`) removes the splash screen completely.**
   - No code changes in `RiveCharacterAdapter.ts`, `scene.rml`, or `@rive-app/webgl2` (MIT-licensed open-source runtime) are required once the `.riv` is re-exported from a paid Rive tier. *(No account plan changes or purchases were made during this project.)*

---

## 5. Summary of Reference-vs-Rive Visual Fidelity Plates (Spec §33)

All 5 side-by-side plates pairing official reference sheets against genuine native Rive GPU renders were generated and visually audited:

| Plate | Reference Sheet | Grade Summary | Key Deviations / Notes |
|---|---|---|---|
| [`reference_vs_rive_expressions.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/comparisons/reference_vs_rive_expressions.png) | `12_28_06 AM.png` (15 Expressions) | **15/15 Match** *(under Tier-1 identity lock)* | Ref sheet is front-facing without apple; Rive preserves Tier-1 `#1 Original` 3/4-left silhouette, balloon cheeks & apple. Eye gaze stays decoupled in `EyeGazeLayer` so apps control gaze independently of emotion. |
| [`reference_vs_rive_gestures.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/comparisons/reference_vs_rive_gestures.png) | `12_28_11 AM.png` (12 Gestures) | **10 Match · 1 Partial · 1 Intentional Deviation** (+3 bonus) | Preserves Tier-1 `1+2+2` button count (0 lapel). `hand_on_chin` is **Partial** (chincup hand matches; non-gesturing arm stays relaxed instead of crossed under to avoid 3/4 torso/wig overlap). Panel 12 (`present_object`) is an **Intentional Deviation** presenting Newton's `#1 Original` bitten apple instead of empty clasped hands. Bonus gestures: `none`, `demonstrate_idea`, `encourage`. |
| [`reference_vs_rive_head_perspective.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/comparisons/reference_vs_rive_head_perspective.png) | `12_27_57 AM.png` (3×3 Head Turn) | **4 Match · 5 Partial** *(2.5D parallax range)* | Center/Left/Up-Left/Down-Left **Match** cleanly. Up/Down are **Partial** (smooth vertical parallax without deep bottom-up nostril/chin 3D mesh re-topology). Right/Up-Right/Down-Right are **Partial**: because Neutral `(0,0)` is locked to Tier-1's ~`-22°` 3/4-left pose, `headTurnX = +1` reaches near-front / slight-right rather than a full mirrored `+35°` 3/4-right profile. |
| [`reference_vs_rive_visemes.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/comparisons/reference_vs_rive_visemes.png) | `12_28_25 AM.png` (12 Visemes) | **12/12 Match** | All 12 shapes (`neutral`, `mbp`, `aa`, `ee`, `oo`, `uu`, `fv`, `l`, `th`, `sz`, `smile`, `speak_slight`) match reference articulation cleanly, scaled to `#1 Original`'s lower-face proportions. |
| [`reference_vs_rive_educational.png`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/comparisons/reference_vs_rive_educational.png) | `12_28_15 AM.png` (15 Ref Poses vs 11 Events) | **9 Match · 2 Intentional Adaptations** | All 11 VidyaSpark pedagogical events render cleanly with multi-layer composition (`Concept Understood` adapts joy into apple+lightbulb; `Lesson Completed` combines farewell wave+celebrate). Three bespoke AI-sheet poses (cup-ear, two-hand defensive stop, unilateral wink) were intentionally not added as separate single-use rigs. |
