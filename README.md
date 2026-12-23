# VidyaSpark 2.5D Interactive Character — Sir Isaac Newton

A production-ready, **100% native Rive vector 2.5D interactive AI tutor character** (Sir Isaac Newton) with a **19-property `CharacterViewModel` Data Binding contract**, **14 non-colliding `StateMachineLayer`s**, **83 animations**, a **technology-independent TypeScript Character Behavior Protocol**, and a **live React + `@rive-app/webgl2` Interactive Playground**.

- **Runtime Asset:** [`exports/runtime/vidyaspark_newton.riv`](file:///Users/apple/Downloads/VidyaSpark-Character/exports/runtime/vidyaspark_newton.riv) (`193,029 B` / `188.5 KB` raw, `86.6 KB` gzip, `0` raster assets, `66` Rive `<Feather>` 2.5D shading fills)
- **Editable Rive Editor Backup:** [`exports/editable/vidyaspark_newton.rev`](file:///Users/apple/Downloads/VidyaSpark-Character/exports/editable/vidyaspark_newton.rev) (`365,744 B` / `357.2 KB`)
- **Verified WebGL2 Telemetry:** `19/19` ViewModel properties bound, `192.4 ms` cold load, **`60.2 FPS`** (`16.61 ms` avg) on Desktop `1×`/`3×` and Mobile `390×844` `4×`/`6×` CPU throttle, `18/18` Vitest passing, `0` console errors (see [`documentation/performance_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/performance_report.md)).

---

## 1. Quick Start — Interactive Playground

```bash
cd playground
npm install
npm run dev
```

Open the local Vite URL printed in your terminal (default `http://localhost:5173`) in a WebGL2-capable browser.

### Playground Scripts (`playground/package.json`)
| Command | Purpose |
|---|---|
| `npm run dev` | Start live interactive playground with hot reload |
| `npm run test` | Run all Vitest unit/protocol/adapter tests (`5` suites, `18/18` tests) |
| `npm run typecheck` | Strict TypeScript type-check (`tsc --noEmit`) |
| `npm run build` | Production build (`tsc -b && vite build` → `playground/dist/`) |
| `npm run preview` | Serve production `dist/` locally for WebGL2 QA |
| `npm run sync:riv` | Copy `../exports/runtime/vidyaspark_newton.riv` → `public/assets/vidyaspark_newton.riv` |

> **Important:** `@rive-app/webgl2` is mandatory because the character uses native Rive `<Feather>` vector feathering (`@rive-app/canvas` does not support `<Feather>`). If exported under a Rive Free-tier account, web runtime instances display a built-in `~2.5s` Rive logo splash on first load; re-exporting under a paid **Cadet+** Rive plan removes it automatically with zero code changes.

---

## 2. Regenerating, Verifying & Exporting the Rive Rig

All vector geometry, visemes, hand poses, 2.5D joysticks, `CharacterViewModel`, and the 14-layer `CharacterController` state machine are authored modularly under `artwork/vector/` and compiled into `rive-project/scene.rml`.

```bash
export PATH="/Users/apple/.rive/bin:$PATH"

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

> **Preserved Neutral Backups:** Do **not** overwrite `exports/runtime/vidyaspark_newton_neutral.riv` or `exports/editable/vidyaspark_newton_neutral.rev` — these lock the approved Checkpoint 1 Round 3 visual baseline.

---

## 3. Opening the Editable `.rev` in Rive Editor

1. Open **Rive Desktop App** (`Rive.app`) or [editor.rive.app](https://editor.rive.app).
2. Drag and drop [`exports/editable/vidyaspark_newton.rev`](file:///Users/apple/Downloads/VidyaSpark-Character/exports/editable/vidyaspark_newton.rev) into the workspace (or choose **Import `.rev`**).
3. Inspect `Artboard` (`1000×1000`), `CharacterController` (`14` layers), `CharacterViewModel` (`19` properties), `HeadPerspectiveJoystick`, `EyeGazeJoystick`, and all `83` animations.
4. *(Optional)* If you transition to editing directly in Rive Editor, pull changes back into `rive-project/` via `rive pull` or `rive create --from-rev` and retire `artwork/vector/build_newton.py` so automated regeneration never overwrites Editor edits.

---

## 4. Driving the Character via the Behavior Protocol

Host tutoring apps interact with the character strictly through validated, renderer-agnostic JSON commands (`CharacterCommand`), decoupled from Rive internals:

```ts
import { RiveCharacterAdapter } from './playground/src/character-controller/RiveCharacterAdapter';
import { createEducationalMapper } from './playground/src/character-controller/educationalMappings';

const adapter = new RiveCharacterAdapter({
  canvas: canvasEl,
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
```

See [`documentation/character_protocol.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/character_protocol.md) for the complete JSON schema, all 5 enums (`9` activities, `15` emotions, `15` gestures, `12` visemes, `9` gaze targets), validation/fallback rules, and real audio-clock vs simulated lip-sync architecture.

---

## 5. Workspace Folder Map

```text
VidyaSpark-Character/
├── README.md                                 # Project guide (this file)
├── AGENTS.md                                 # AI/contributor conventions, identity lock & verification rules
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

## 6. Documentation & QA Index

### Core Architecture & Specifications
- [`documentation/reference_manifest.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/reference_manifest.md) — 21-file reference inventory, authority tiers, panel breakdowns & AI drift audit
- [`documentation/character_specification.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/character_specification.md) — Coordinates, normalized proportions, landmarks, joint pivots, Z-order & sampled hex palette
- [`documentation/reconstruction_strategy.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/reconstruction_strategy.md) — Vector vs Raster vs Hybrid evaluation & VectorStock commercial licensing notice
- [`documentation/environment_and_rive_capabilities.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/environment_and_rive_capabilities.md) — Local toolchain inventory & verified Rive `1.16.0` CLI capabilities
- [`documentation/rive_rig_architecture_spec.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/rive_rig_architecture_spec.md) — Live-verified Rive `1.16.0` RML tags, ViewModel contract & `@rive-app/webgl2` API

### Rig, Animation, State Machine & Protocol
- [`documentation/rig_documentation.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/rig_documentation.md) — 169-node non-colliding pivot hierarchy, 2 Joysticks, 6 Solos & continuous ranges
- [`documentation/animation_library.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/animation_library.md) — Complete 83-animation catalog across 13 categories with QA status
- [`documentation/state_machine.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/state_machine.md) — 14 non-colliding `StateMachineLayer`s, property ownership matrix, guards & recovery
- [`documentation/character_protocol.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/character_protocol.md) — Technology-independent JSON protocol, 11 educational mappings & speech sync
- [`documentation/reference_coverage.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/reference_coverage.md) — Final file-by-file & panel-by-panel traceability matrix backed by QA plates
- [`documentation/performance_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/performance_report.md) — Measured asset/bundle sizes, load times, `1×`/`3×` & CPU-throttled FPS, lifecycle & splash audit
- [`documentation/limitations.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/limitations.md) — Known technical boundaries, unverified Android hardware note, splash & licensing prerequisites

### Verification & QA Reports
- [`validation/test-results/checkpoint1_qa_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/test-results/checkpoint1_qa_report.md) — Checkpoint 1 Round 3 visual identity lock audit
- [`validation/test-results/rig_qa_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/test-results/rig_qa_report.md) — Full 2.5D rig Round 2 QA across 7 contact sheets
- [`validation/test-results/final_system_qa_report.md`](file:///Users/apple/Downloads/VidyaSpark-Character/validation/test-results/final_system_qa_report.md) — End-to-end Rive + live Chrome WebGL2 Playground QA certification
