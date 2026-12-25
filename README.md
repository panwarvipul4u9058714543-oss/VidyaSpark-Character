# VidyaSpark 2.5D Interactive Character — Sir Isaac Newton

A production-ready, **100% native Rive vector 2.5D interactive AI tutor character** (Sir Isaac Newton) built for **VidyaSpark**, an AI-powered personalized Learning Operating System for teenage and young-adult students (including JEE preparation).

Instead of prerecorded videos or GIFs, Newton is engineered as a **programmable digital actor**: create the rig once, expose 19 clean ViewModel properties across 14 non-colliding animation layers, and let the AI learning engine compose thousands of real-time performances on-device with zero ongoing AI generation cost.

![Original Reference vs Native Rive 2.5D Vector Render (Round 3 Balloon Cheeks)](validation/comparisons/checkpoint1_side_by_side.png)

| Key Metric | Verified Result |
|---|---|
| **Runtime Asset** | [`exports/runtime/vidyaspark_newton.riv`](exports/runtime/vidyaspark_newton.riv) — **`188.5 KB`** raw (`86.6 KB` gzip), `0` raster assets |
| **Editable Rive Source** | [`exports/editable/vidyaspark_newton.rev`](exports/editable/vidyaspark_newton.rev) — **`357.2 KB`** (opens in Rive Editor) |
| **Scene Architecture** | `169` Nodes · `6` Solos · `512` Shapes/Paths · `66` `<Feather>` 2.5D shading fills · `2` Joysticks · `14` `StateMachineLayer`s · `83` animations |
| **Data Binding Contract** | `CharacterViewModel` — **`19/19` properties bound** (`4` custom enums / `51` values, `0` missing) |
| **WebGL2 Performance** | **`192.4 ms`** cold load · **`60.2 FPS`** (`16.61 ms` avg) Desktop `1×`/`3×` & Mobile `390×844` `4×`/`6×` CPU throttle |
| **Tests & Verification** | Rive CLI `1.16.0` `--verify`: **0 errors, 0 warnings** · Vitest: **5/5 suites (18/18 tests)** · `vite build`: **0 errors** |

---

## New Here? Understand This Repository in 2 Minutes

This repository contains the **entire end-to-end character production pipeline** — not just runtime code:

1. **Reference Analysis (`references/`, `documentation/`)** — Original approved Newton illustration (Tier-1 authority) plus 20 character/expression/viseme/gesture/turnaround/keyframe reference sheets, cataloged with measured proportions, exact hex colors, and an explicit AI-sheet drift audit.
2. **Modular 100% Native Vector Artwork & Rig (`artwork/vector/`, `rive-project/`)** — Reproducible Python builders generate the editable SVG (`newton_neutral.svg`) and the full Rive `1.16.0` RML scene (`scene.rml`) with zero auto-tracing and zero raster shortcuts.
3. **Compiled Rive Deliverables (`exports/`)** — Signed runtime `.riv` and editable `.rev` files (plus immutable `*_neutral.{riv,rev}` backups locking the approved Checkpoint 1 Round 3 look).
4. **Technology-Independent Controller & Interactive Playground (`playground/`)** — A React + TypeScript + `@rive-app/webgl2` studio UI wired to the genuine `.riv` asset through a renderer-agnostic `CharacterCommand` JSON protocol, 11 VidyaSpark pedagogical event presets, and an extensible lip-sync `SpeechVisemeScheduler`.
5. **Visual Audits & QA Certification (`validation/`)** — Every stage is backed by genuine Rive GPU renders, Reference-vs-Rive comparison plates, live headless Chrome WebGL2 captures, and measured QA reports.

### Core Architecture: AI Intention vs. Rive Performance

```mermaid
flowchart LR
    AI["AI Learning Engine / Lesson State"] -->|"Validated CharacterCommand JSON"| P["protocol.ts & educationalMappings.ts\n(100% Renderer-Agnostic)"]
    TTS["Future TTS Audio + Viseme Timestamps"] --> S["speechSync.ts\n(SpeechVisemeScheduler)"]
    P --> A["RiveCharacterAdapter.ts\n(@rive-app/webgl2)"]
    S --> A
    A -->|"19 ViewModel Properties"| R["vidyaspark_newton.riv\n(14 Non-Colliding Layers)"]
```

- **The AI never touches bones, paths, or frames.** It emits lightweight intentions (e.g., `activity: "explaining"`, `emotion: "curious"`, `gesture: "point_right"`).
- **Rive performs autonomously on-device.** Idle breathing, periodic blinking, 2.5D head parallax, eyelid droop, emotion-mouth coordination, and gesture recovery all run natively without extra LLM calls.
- **Compatible layers never collide.** Speaking while pointing right, thinking while blinking, listening while nodding, and explaining while looking up at a simulation all blend simultaneously.

---

## Visual Showcase (Genuine Native Rive 2.5D Renders)

### Live Interactive Playground (Headless Chrome WebGL2 QA)
![Live Headless Chrome WebGL2 Playground QA — 1x Neutral, Educational Event, Debug/Invalid JSON Clamping, 3x Multi-Character Dark Mode at 60 FPS](validation/comparisons/playground_live_qa.png)

### Reference Sheets vs. Implemented Rive 2.5D Output

<details open>
<summary><b>15 Facial Expressions</b> (<code>EmotionLayer</code> — 15/15 Match under Tier-1 identity lock)</summary>

![Reference vs Rive: 15 Facial Expressions](validation/comparisons/reference_vs_rive_expressions.png)
</details>

<details>
<summary><b>15 Hand & Arm Gestures</b> (<code>GestureLayer</code> — 10 Match, 1 Partial, 1 Intentional Override + 3 bonus)</summary>

![Reference vs Rive: 15 Hand and Arm Gestures](validation/comparisons/reference_vs_rive_gestures.png)
</details>

<details>
<summary><b>3×3 2.5D Head Perspective</b> (<code>HeadPerspectiveJoystick</code> — 4 Match, 5 Partial anchored to 3/4-left neutral)</summary>

![Reference vs Rive: 3x3 2.5D Head Perspective](validation/comparisons/reference_vs_rive_head_perspective.png)
</details>

<details>
<summary><b>12 Lip-Sync Visemes</b> (<code>MouthVisemeSolo</code> — 12/12 Match)</summary>

![Reference vs Rive: 12 Lip-Sync Visemes](validation/comparisons/reference_vs_rive_visemes.png)
</details>

<details>
<summary><b>11 VidyaSpark Educational Event Poses</b> (9 Match, 2 Intentional Adaptations)</summary>

![Reference vs Rive: 11 Educational Event Poses](validation/comparisons/reference_vs_rive_educational.png)
</details>

<details>
<summary><b>Checkpoint 1 Balloon-Cheek Alignment & Detail Audit</b> (Round 3 Locked Neutral)</summary>

![Round 3 Balloon Cheeks, Jowl & Lower-Face 1:1 Close-Up Comparison](validation/comparisons/checkpoint1_cheeks_comparison.png)
![Round 3 Full-Character 50% Blended Alignment Overlay](validation/comparisons/checkpoint1_overlay_alignment.png)
</details>

---

## 1. Quick Start — Interactive Playground

```bash
cd playground
npm install
npm run dev
```

Open `http://127.0.0.1:5173/` in a WebGL2-capable browser.

### Playground Features
- **Stage:** Transparent WebGL2 rendering over `Light` / `Neutral` / `Dark` backdrops, `Desktop` / `Tablet` / `256px` viewports, interactive click/drag Gaze Target steering, `1×`/`2×`/`3×` multi-character stress toggle, and live `FPS · ms/frame · Load ms` telemetry.
- **Controls:** 15 Emotions, 9 Activities, 15 Gestures, 12 Visemes, Eye Gaze X/Y, 2.5D Head Turn X/Y + 3×3 presets, Head Tilt, Body Lean, Energy, Eye Openness, Mouth Openness, Smile Intensity, Blink, Celebrate, Reset, and Simulated Speech Approximation toggle.
- **Educational & Debug Tabs:** All 11 pedagogical events, 5 simultaneous composition demos, live state-transition log, JSON preview + custom JSON tester (validates clamping & safe fallbacks), bound ViewModel property table, and `Reduced Motion` accessibility toggle.

### Playground Scripts (`playground/package.json`)
| Command | Purpose |
|---|---|
| `npm run dev` | Start live interactive playground with hot reload (`http://127.0.0.1:5173`) |
| `npm run test` | Run all Vitest unit/protocol/adapter tests (`5` suites, `18/18` tests) |
| `npm run typecheck` | Strict TypeScript type-check (`tsc --noEmit`) |
| `npm run build` | Production build (`tsc -b && vite build` → `playground/dist/`) |
| `npm run preview` | Serve production `dist/` locally for WebGL2 QA (`http://127.0.0.1:4173`) |
| `npm run sync:riv` | Copy `../exports/runtime/vidyaspark_newton.riv` → `public/assets/vidyaspark_newton.riv` |

> **Note:** `@rive-app/webgl2` is **mandatory** because the character uses native Rive `<Feather>` vector feathering (`@rive-app/canvas` does not render `<Feather>`). In Vite dev mode, `optimizeDeps.include: ['@rive-app/webgl2']` is configured in [`playground/vite.config.ts`](playground/vite.config.ts) because `@rive-app/webgl2` ships as a UMD/CommonJS bundle.

---

## 2. Drop-In Integration Guide (Use Newton in Your EdTech App)

You do **not** need the Playground UI in production. Copy:
1. `exports/runtime/vidyaspark_newton.riv` → `public/assets/vidyaspark_newton.riv` (`188.5 KB`)
2. `playground/public/wasm/rive.wasm` → `public/wasm/rive.wasm` (local/CDN-cached WebGL2 runtime)
3. `playground/src/character-controller/` (`protocol.ts`, `educationalMappings.ts`, `speechSync.ts`, `RiveCharacterAdapter.ts`)

Install `@rive-app/webgl2`, then drive Newton purely through validated JSON commands:

```ts
import { RiveCharacterAdapter } from './character-controller/RiveCharacterAdapter';
import { createEducationalMapper } from './character-controller/educationalMappings';

const adapter = new RiveCharacterAdapter({
  canvas: canvasEl,
  container: wrapperEl, // enables off-screen auto-pause via IntersectionObserver
  assetUrl: '/assets/vidyaspark_newton.riv',
  wasmUrl: '/wasm/rive.wasm',
});
await adapter.initialize();

// Direct declarative JSON command (all enums normalized, numbers clamped safely)
adapter.applyCommand({
  activity: 'explaining',
  emotion: 'curious',
  gesture: 'point_right',
  gaze: { target: 'simulation', x: 0.55, y: 0.45 },
  headTurnX: 0.45,
  headTurnY: 0.2,
  smileIntensity: 0.55,
  speaking: true,
});

// Or trigger one of the 11 configurable VidyaSpark pedagogical events
const mapper = createEducationalMapper();
adapter.applyCommand(mapper.getCommand('correct_answer'), 'tutor-engine');

// Fire one-shot triggers without overriding active emotion/gesture
adapter.applyCommand({ blink: true });
adapter.applyCommand({ celebrate: true });

// Clean up WebGL2 resources on unmount
adapter.dispose();
```

To add future VidyaSpark characters (e.g., Marie Curie, Einstein), build them against the exact same 19-property `CharacterViewModel` contract in [`documentation/rive_rig_architecture_spec.md`](documentation/rive_rig_architecture_spec.md) and swap `assetUrl` — zero AI engine or app code changes required.

---

## 3. How This Project Was Built (Production Timeline)

| Stage | Outcome | Evidence |
|---|---|---|
| **Phases 1–3** | Upgraded Rive CLI (`1.16.0`), cataloged all 21 Drive references, measured exact `#1 Original` proportions (~70/30 head-to-body) & hex palette, audited AI sheet drift, selected **100% Native Rive Vector + `<Feather>` 2.5D shading** | [`reference_manifest.md`](documentation/reference_manifest.md), [`character_specification.md`](documentation/character_specification.md), [`reconstruction_strategy.md`](documentation/reconstruction_strategy.md) |
| **Phase 4 (Checkpoint 1, Rounds 1–3)** | Reconstructed modular 7-cluster Baroque wig + clipped eyes + exact `1+2+2` buttons + bitten lime apple; refined balloon cheeks, right jowl, chin pouch, boomerang gloss & 50% overlay alignment; exported locked `vidyaspark_newton_neutral.{riv,rev}` | [`checkpoint1_qa_report.md`](validation/test-results/checkpoint1_qa_report.md) (`13/13` PASS) |
| **Phases 5–11 (Rig QA, Rounds 1–2)** | Built 169-node non-colliding pivot hierarchy, 2.5D `HeadPerspectiveJoystick`, `EyeGazeJoystick`, 15 emotions (incl. `^ ^` `proud` & expressive mouths), 12 visemes, 15 gestures, 14 `StateMachineLayer`s, 83 animations, `CharacterViewModel` (19 properties), `celebrate=1` sparkle burst & `reducedMotion` support | [`rig_qa_report.md`](validation/test-results/rig_qa_report.md) (`7/7` sheets, `0.28%` Neutral MAE) |
| **Phases 12–15 (Playground & QA)** | Built renderer-agnostic TypeScript Behavior Protocol, 11 educational mappings, `SpeechVisemeScheduler`, `@rive-app/webgl2` studio Playground, multi-character `3×` mode, Reference-vs-Rive comparison plates, CPU-throttled performance & lifecycle tests | [`final_system_qa_report.md`](validation/test-results/final_system_qa_report.md), [`performance_report.md`](documentation/performance_report.md) |

---

## 4. Regenerating, Verifying & Exporting the Rive Rig

All vector geometry, visemes, hand poses, 2.5D joysticks, `CharacterViewModel`, and the 14-layer `CharacterController` state machine are authored modularly under `artwork/vector/` and compiled into `rive-project/scene.rml`.

```bash
export PATH="$HOME/.rive/bin:$PATH"

# 1. Regenerate editable neutral SVG & full Rive 1.16.0 RML scene
python3 artwork/vector/build_newton.py

# 2. Verify RML compile + in-memory .riv re-import (must report 0 errors, 0 warnings)
rive rive-project --verify --format=json
rive inspect rive-project --summary | jq '.problems'

# 3. Inspect all 19 bound ViewModel properties & defaults
rive rive-project --data-dump=- --advance=1

# 4. Export signed runtime .riv & editable .rev (requires `rive login`)
rive rive-project --publish=local --output-dir=../exports/runtime
mv exports/runtime/vidyaspark-character.riv exports/runtime/vidyaspark_newton.riv
rive rive-project --rev=exports/editable/vidyaspark_newton.rev

# 5. Sync runtime .riv into the Playground and verify build + tests
cd playground && npm run sync:riv && npm run test && npm run build
```

### Opening the Editable `.rev` in Rive Editor
1. Open **Rive Desktop App** (`Rive.app`) or [editor.rive.app](https://editor.rive.app).
2. Drag and drop [`exports/editable/vidyaspark_newton.rev`](exports/editable/vidyaspark_newton.rev) into the workspace (or choose **Import `.rev`**).
3. Inspect `Artboard` (`1000×1000`), `CharacterController` (`14` layers), `CharacterViewModel` (`19` properties), `HeadPerspectiveJoystick`, `EyeGazeJoystick`, and all `83` animations.
4. *(Optional)* If you switch to editing directly in Rive Editor, pull changes back into `rive-project/` via `rive pull` or `rive create --from-rev` and retire `artwork/vector/build_newton.py` so automated regeneration never overwrites Editor edits.

> **Protected Backups:** Never overwrite `exports/runtime/vidyaspark_newton_neutral.riv` or `exports/editable/vidyaspark_newton_neutral.rev` — these lock the approved Checkpoint 1 Round 3 baseline.

---

## 5. Honest Disclosures & Pre-Launch Checklist

- **Physical Android / iOS hardware not yet tested:** `60.2–60.6 FPS` telemetry was measured in headless Chrome WebGL2 with `4×`/`6×` DevTools CPU throttling (`390×844 @2×`). Verify on real budget Android phones before production rollout.
- **Rive Free-Plan Web Intro Splash (`~2.5 s`):** Free-plan `.riv` exports show a black `"R I V E"` logo overlay for `~2.5 s` on each new web runtime instance (NOT present in CLI renders). Re-exporting from a **Cadet+** paid Rive tier removes it with zero code changes.
- **Simulated Speech Approximation vs. Real Lip-Sync:** `SpeechVisemeScheduler` supports audio-clock-synced timestamped visemes for real TTS integration; the Playground's text-driven demo is explicitly labeled as a grapheme-based approximation.
- **Reference Licensing Notice:** [`references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg`](references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg) carries a `VectorStock.com/22653990` preview watermark (acknowledged by the repo owner). Confirm commercial rights or original artwork replacement before commercial launch.

See [`documentation/limitations.md`](documentation/limitations.md) for the full list of technical boundaries.

---

## 6. Repository Structure

```text
VidyaSpark-Character/
├── README.md                                 # Complete newcomer & integration guide (this file)
├── AGENTS.md                                 # Contributor/AI conventions, identity lock & verification commands
├── .gitignore                                # Excludes node_modules, dist, build, caches & secrets
├── references/                               # Immutable visual references (DO NOT MODIFY)
│   ├── original/                             # Tier-1 #1 Original approved image (fbc58034...jpg)
│   └── character-sheets/                     # 20 reference sheets (turnaround, 3x3 head, expressions, visemes, gestures, rig, keyframes)
├── artwork/
│   ├── vector/                               # Modular Python RML/SVG generators + editable newton_neutral.svg
│   └── intermediate/panels/                  # High-res cropped inspection panels from references
├── rive-project/                             # Official Rive 1.16.0 CLI project (rive.yaml, scene.rml, AGENTS.md)
├── exports/
│   ├── runtime/                              # Production vidyaspark_newton.riv + locked *_neutral.riv backup
│   └── editable/                             # Editable vidyaspark_newton.rev + locked *_neutral.rev backup
├── playground/                               # Vite + React + TypeScript + @rive-app/webgl2 Interactive Playground
│   ├── public/assets/vidyaspark_newton.riv   # Synced runtime .riv asset
│   ├── public/wasm/rive.wasm                 # Local WebGL2 WASM runtime
│   └── src/character-controller/             # Protocol, 11 educational mappings, SpeechVisemeScheduler, RiveCharacterAdapter & Vitest suites
├── validation/
│   ├── comparisons/                          # 18 visual audit & Reference-vs-Rive comparison plates
│   ├── screenshots/                          # Genuine Rive CLI & live headless Chrome WebGL2 captures
│   └── test-results/                         # Checkpoint 1, Rig QA, and Final System QA reports
└── documentation/                            # Complete 12-document technical specification suite
```

---

## 7. Full Documentation & QA Index

### Core Architecture & Specifications
- [`documentation/reference_manifest.md`](documentation/reference_manifest.md) — 21-file reference inventory, authority tiers, panel breakdowns & AI drift audit
- [`documentation/character_specification.md`](documentation/character_specification.md) — Coordinates, normalized proportions, landmarks, joint pivots, Z-order & sampled hex palette
- [`documentation/reconstruction_strategy.md`](documentation/reconstruction_strategy.md) — Vector vs Raster vs Hybrid evaluation & VectorStock commercial licensing notice
- [`documentation/environment_and_rive_capabilities.md`](documentation/environment_and_rive_capabilities.md) — Local toolchain inventory & verified Rive `1.16.0` CLI capabilities
- [`documentation/rive_rig_architecture_spec.md`](documentation/rive_rig_architecture_spec.md) — Live-verified Rive `1.16.0` RML tags, ViewModel contract & `@rive-app/webgl2` API

### Rig, Animation, State Machine & Protocol
- [`documentation/rig_documentation.md`](documentation/rig_documentation.md) — 169-node non-colliding pivot hierarchy, 2 Joysticks, 6 Solos & continuous ranges
- [`documentation/animation_library.md`](documentation/animation_library.md) — Complete 83-animation catalog across 13 categories with QA status
- [`documentation/state_machine.md`](documentation/state_machine.md) — 14 non-colliding `StateMachineLayer`s, property ownership matrix, guards & recovery
- [`documentation/character_protocol.md`](documentation/character_protocol.md) — Technology-independent JSON protocol, 11 educational mappings & speech sync
- [`documentation/reference_coverage.md`](documentation/reference_coverage.md) — Final file-by-file & panel-by-panel traceability matrix backed by QA plates
- [`documentation/performance_report.md`](documentation/performance_report.md) — Measured asset/bundle sizes, load times, `1×`/`3×` & CPU-throttled FPS, lifecycle & splash audit
- [`documentation/limitations.md`](documentation/limitations.md) — Known technical boundaries, unverified Android hardware note, splash & licensing prerequisites

### Verification & QA Reports
- [`validation/test-results/checkpoint1_qa_report.md`](validation/test-results/checkpoint1_qa_report.md) — Checkpoint 1 Round 3 visual identity lock audit
- [`validation/test-results/rig_qa_report.md`](validation/test-results/rig_qa_report.md) — Full 2.5D rig Round 2 QA across 7 contact sheets
- [`validation/test-results/final_system_qa_report.md`](validation/test-results/final_system_qa_report.md) — End-to-end Rive + live Chrome WebGL2 Playground QA certification
