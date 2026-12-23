# Environment & Rive Tooling Capabilities

> **Prepared by:** `env-rive` (Environment & Rive Tooling Specialist)  
> **Workspace:** `/Users/apple/Downloads/VidyaSpark-Character`  
> **Verification Status:** Updated 2026-12-23 — Empirically verified via local environment inspection, `rive 1.16.0` (signed in) CLI docs/schema, live ViewModel/StateMachine/Joystick/BlendState/Solo sandbox tests, and `@rive-app/webgl2@2.61.0` runtime verification.

---

## 1. Local Environment Inventory

### Operating System & Hardware
| Component | Version / Details |
|---|---|
| OS | macOS 26.6.2 (Build `25G83`) |
| Architecture | Apple Silicon (`arm64`) |
| Shell | `zsh` |

### Rive Toolchain
| Tool | Path | Version | Status |
|---|---|---|---|
| **Rive CLI** | `/Users/apple/.rive/bin/rive` | **`1.16.0`** (updated from `1.8.0` → `1.15.0` → `1.16.0`) | Up to date (`rive doctor`: `ok`) |
| **Rive Local Docs** | `/Users/apple/.rive/versions/1.16.0/docs` | Bundled with CLI `1.16.0` | Accessible offline via `rive docs` |
| **Rive Local Samples** | `/Users/apple/.rive/versions/1.16.0/samples` | Bundled with CLI `1.16.0` (27 projects) | Accessible offline via `rive samples` |
| **Rive Desktop App** | `/Applications/Rive.app` | `0.9.1224` | Installed |
| **Rive CLI Auth** | `rive whoami` / `rive doctor` | **`Signed in as vipulp-QP39W`** | **Active (`ok`)**: `--publish` (`.riv`), `--rev` (`.rev`), `push`, and `illustrate` are all unlocked! |
| **Web Runtime** | `@rive-app/webgl2` (npm) | **`2.61.0`** (latest) | **Required** for Rive Vector Feathering (`<Feather>`) & `fillRule="clockwise"`; supports `autoBind: true` Data Binding |
| **Live-Link Port** | `9640` | Available | `ok` |

### Creative, Imaging, Media & Runtime Tools
| Tool | Path | Version | Notes |
|---|---|---|---|
| **ImageMagick** | `/opt/homebrew/bin/magick` (and `convert`) | `7.1.2-27 Q16-HDRI aarch64` | Full raster compositing, resizing, diffing, format conversion, PNG inspection |
| **FFmpeg** | `/opt/homebrew/bin/ffmpeg` | `8.1.2` | Video/GIF/frame-sequence encoding & media processing |
| **Inkscape** | `/Applications/Inkscape.app/Contents/MacOS/inkscape` | `1.4.4 (dcaf3e7)` | CLI SVG-to-PNG rendering, path simplification, vector export |
| **Google Chrome** | `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome` | `159.0.8154.108` | Web runtime testing & headless browser screenshots (Checkpoint 3+ playground) |
| **Blender** | `/Applications/Blender.app/Contents/MacOS/Blender` | `5.2.2 LTS` | Optional 3D reference / `.glb` export if ever needed |
| **Node.js / npm / npx** | `/opt/homebrew/opt/node@22/bin/{node,npm,npx}` | Node `v22.23.5`, npm `10.9.9` (global npm `11.19.1`) | Ready for web playground & Rive web runtime integration |
| **Git / curl / jq** | `/opt/homebrew/bin/git`, `/usr/bin/curl`, `/opt/homebrew/bin/jq` | Git `2.55.0`, jq `1.8.2` | `jq` ready for querying `rive inspect --json` |

### Python Environment
| Interpreter | Version | Installed Relevant Packages |
|---|---|---|
| `/opt/homebrew/bin/python3` *(default)* | `3.15.2` | `numpy 2.5.4` |
| `/opt/homebrew/bin/python3.14` | `3.14.8` | `numpy 2.5.4` |
| `/opt/homebrew/bin/python3.13` | `3.13.14` | *(stdlib only)* |
| `/usr/bin/python3` | `3.9.6` | `lxml 6.1.3`, `requests 2.32.5` |
| Package managers | `/opt/homebrew/bin/uv`, `/opt/homebrew/bin/pip3`, `/opt/homebrew/bin/pipx` | Available if isolated environments (e.g., Pillow/OpenCV/scipy via `uv run --with pillow ...`) are needed |

> **Not installed globally:** `PIL`/`Pillow`, `cv2` (OpenCV), `svgwrite`, `cairosvg`, `skimage`, `matplotlib`, `scipy`, `playwright`, `rsvg-convert`. For raster/SVG utilities we already have native **ImageMagick 7**, **Inkscape 1.4.4**, **Rive CLI `--screenshot` / `--compare` / `--probe`**, and **`uv`** for ephemeral Python dependencies if needed (e.g., mesh alpha-outline tracing & Delaunay triangulation).

---

## 2. Workspace Directory Structure & `rive-project/` Setup

The following directories have been initialized in `/Users/apple/Downloads/VidyaSpark-Character` (leaving `references/` untouched for `ref-curator`):

```text
VidyaSpark-Character/
├── artwork/
│   ├── intermediate/         # Work-in-progress sketches, masks, alpha cutouts
│   ├── layered/              # Multi-layer assets (PSD / separated part PNGs)
│   ├── raster/               # Final raster PNG/WebP assets
│   └── vector/               # Clean SVG source artwork
├── documentation/            # Specs, manifests, and capability docs
├── exports/
│   ├── editable/             # Final .rev editor exports (requires `rive login`)
│   └── runtime/              # Final signed .riv runtime exports (requires `rive login`)
├── references/               # Owned by ref-curator
├── rive-project/             # Official Rive CLI project (`rive create rive-project`)
│   ├── .gitignore            # Ignores `build/`
│   ├── AGENTS.md             # Official Rive CLI coding-agent rules
│   ├── CLAUDE.md             # Imports `@AGENTS.md`
│   ├── rive.yaml             # Project config (`name: vidyaspark-character`)
│   └── scene.rml             # Root RML scene (Artboard, LayoutComponentStyle, StateMachine, LinearAnimation)
└── validation/
    ├── comparisons/          # Side-by-side reference vs rendered comparisons
    ├── expression-sheets/    # Multi-expression contact sheets
    ├── screenshots/          # Headless Rive runtime PNG captures
    └── test-results/         # `--verify`, `inspect`, `--data-dump`, `--compare` logs
```

### Key Rules from Generated `rive-project/AGENTS.md` & `rive docs workflow`
1. **Always consult `rive schema <Type>` and `rive docs <topic>`** rather than guessing element or attribute names.
2. **Edit `.rml` files directly — do not write generator scripts that overwrite whole `.rml` files.** (Scripts *may* compute numeric mesh vertices/triangles/weights and patch a single `<Mesh>` element, or convert images/SVGs.)
3. **Use `--screenshot` or `--commands` for visual checks**, never open the live preview window (`rive rive-project`) unless the user explicitly asks to watch.
4. **Never write PNG screenshots inside `rive-project/`** — the project scanner inspects every `.png` inside the project directory and emits unreferenced-asset notices. Always output screenshots to `../validation/screenshots/` (or scratch paths).

---

## 3. Verified Rive CLI Commands (`rive 1.15.0`)

Always ensure `/Users/apple/.rive/bin` is on `PATH` (or invoke `/Users/apple/.rive/bin/rive`).

### Offline Commands (No Login Required — Verified Working)
| Command | Purpose |
|---|---|
| `rive create <dir>` | Scaffold a new Rive CLI project (`rive.yaml`, `scene.rml`, `AGENTS.md`, `CLAUDE.md`, `.gitignore`) |
| `rive <dir> --verify [--format=json]` | Full compile + in-memory `.riv` re-import validation (catches load-time runtime rejections). Writes nothing to disk. |
| `rive inspect <dir> [--summary \| --json]` | Print resolved scene tree, object counts, decoded mesh triangles/skin weights, and structural `problems` warnings. |
| `rive schema <Type> [--animatable \| --bindable \| --all]` | Authoritative property names, types, defaults, enum names, and numeric `propertyKey`s. Use `--search <term>` to find types. |
| `rive docs [--list \| <topic> \| --search <text>]` | Read bundled offline Rive 1.15.0 documentation. |
| `rive svg <file.svg> [flags]` | Convert SVG directly into editable RML (`Shape`, `PointsPath`, `Rectangle`, `Ellipse`, `Fill`, `Stroke`, `LinearGradient`, `RadialGradient`, `DashPath`, `ClippingShape`). Supports `--out`, `--artboard`, `--size=WxH`, `--no-fit`, `--no-center`, `--fragment`, `--force`. |
| `rive <dir> --screenshot[=<path>]` | Build `.riv` in memory and render a real frame headless via the native Rive GPU renderer to PNG. Combines with `--advance`, `--pointer`, `--touch`, `--key`, `--gamepad`, `--data`, `--viewport=WxH`, `--scale=f`, `--probe=x,y`, `--compare=prev.png`, `--artboard=name`, `--fit=mode`. |
| `rive <dir> --commands[=<path>]` | Persistent headless GPU session accepting line-delimited commands (`advance`, `screenshot`, `data`, `pointer`, `viewport`, `artboard`, `reload`, `quit`) over stdin with `ok`/`err` handshake on stdout. Ideal for expression sheets & multi-frame sweeps. |
| `rive <dir> --data-dump[=<path>]` | Dump bound ViewModel properties as JSON (supports `--data-dump-every=N`). |
| `rive <dir> --test [--format=json]` | Run Luau / AnimaScript unit tests (`Tests` protocol). |
| `rive <dir>` | Open interactive live desktop preview window (only when user requests). |

### Account / Signed-In Commands (`rive login` Active — Verified Working)
| Command | Purpose | Current Status |
|---|---|---|
| `rive <dir> --publish[=local] [--output-dir=<dir>]` | Compile, sign (if scripted), and write `.riv` to disk (`build/<name>.riv` or `--output-dir`). | **Verified working** (`exports/runtime/vidyaspark_newton_neutral.riv`: `125,104 B`) |
| `rive <dir> --rev=<path>` | Export editable `.rev` file for Rive Editor. | **Verified working** (`exports/editable/vidyaspark_newton_neutral.rev`: `209,140 B`) |
| `rive push [dir]` / `rive pull` | Round-trip sync `.rev` with a cloud Rive file (also writes canonical IDs back into `.rml`). | **Unlocked** (authenticated) |
| `rive illustrate <prompt \| --image=file>` | Generate/vectorize art via QuiverAI directly into layered `.rml` + `.svg`. Spends workspace agent credits. | **Unlocked** (depends on workspace credits) |
| `rive <dir> --publish=web` | Build, sign, and host an interactive web preview page. | **Unlocked** (authenticated) |

> **Important Version Note (`1.8.0` → `1.15.0`):** The legacy `--once` flag (which previously wrote an unsigned `.riv` locally in `1.8.0`) was **removed** in newer CLI releases, and `1.8.0` itself is blocked by the minimum-version gate (`rive 1.9.2 is required`, exit code `8`). In `rive 1.15.0`, `--verify` and `--screenshot`/`--commands` build the `.riv` in memory and render it through the real native runtime without login, while persisting `.riv` or `.rev` files to disk requires `rive login`.

---

## 4. Verified RML Authoring Capabilities for 2.5D Character Work

### 4.1 Vector Geometry, Paint, Gradients & SVG Import
- **Parametric shapes:** `Rectangle` (per-corner `cornerRadiusTL/TR/BL/BR`), `Ellipse`, `Triangle`, `Polygon` (`points`, `cornerRadius`), `Star` (`points`, `innerRadius`, `cornerRadius`). Always set `originX="0.5" originY="0.5"` for centered pivots.
- **Custom cubic Bezier paths:** `PointsPath` (`isClosed="true"`, `isClockwise="true|false"`) containing `StraightVertex` (optional clamped `radius`), `CubicMirroredVertex` (`rotation`, `distance`), `CubicAsymmetricVertex`, or `CubicDetachedVertex` (`inRotation`, `inDistance`, `outRotation`, `outDistance`).
  - **Rule:** Do NOT write `pathFlags` (ignored; computed from `isClockwise`). Winding (`isClockwise`) MUST match vertex order (Rive Y grows downward), especially when using `fillRule="clockwise"`.
- **Colors & Gradients:**
  - `SolidColor`: bare 8-digit ARGB hex (`colorValue="FFFF6B35"`) or 6-digit RGB (`"FF6B35"`). No `#` or `0x`.
  - `LinearGradient` & `RadialGradient`: `startX/Y`, `endX/Y` in shape-local coordinates with `GradientStop` children (`position="0"`..`"1"`). *(Radial gradients are always circular; elliptical SVG radials are approximated by `rive svg` with a warning.)*
- **Strokes & Effects:** `Stroke` (`thickness`, `cap="butt|round|square"`, `join="miter|round|bevel"`, `transformAffectsStroke="false"` for uniform outline width under squash/stretch), `DashPath`/`Dash`, `TrimPath`, shared `GroupEffect`/`TargetEffect`.
- **Blend Modes:** Set `blendModeValue` by name on drawables (`srcOver`, `multiply`, `screen`, `overlay`, `darken`, `lighten`, `colorDodge`, `colorBurn`, `hardLight`, `softLight`, `difference`, `exclusion`, `hue`, `saturation`, `color`, `luminosity`). *(On `Fill`/`Stroke`, `blendModeValue` only accepts raw integers; `127` = inherit from shape.)*
- **SVG Conversion (`rive svg`):** Converts `rect`, `circle`, `ellipse`, `path`, `line`, `polyline`, `polygon`, `g`, `use`/`symbol`, fills, strokes, linear/radial gradients, dashes, `<style>`/`class`, and `clipPath` into editable RML shapes and **automatically flips draw order** (SVG back-to-front → Rive front-to-back). Drops `text`, `image`, `filter`, and `mix-blend-mode` with explicit stderr warnings. (`SVGAsset` and `LottieAsset` are editor-only and stripped on export — always convert SVGs via `rive svg`.)

### 4.2 Vector Feathering (Soft 2.5D Shading, Rim Lighting & Shadows)
Verified via `rive schema Feather` (typeKey `533`) and rendered in our sanity test:
- Properties: `strength` (double, default `12`, animatable+bindable), `offsetX` / `offsetY` (double, A+B), `inner` (bool, default `false`, A+B), `spaceValue` (`world` / `local`).
- **Outer drop shadow / soft glow:** Nest `<Feather strength="18" offsetY="14"/>` inside a `<Fill fillRule="clockwise">`.
- **Inner shading / 2.5D volumetric rim light:** Set `inner="true"` with `offsetX`/`offsetY` pointing toward the light source to shade the opposite edge (or vice versa for warm rim glow).
- **Mandatory Gotcha:** A feathered `<Fill>` **MUST have `fillRule="clockwise"`**! Under default `nonZero` or `evenOdd`, the feathered fill **vanishes silently** with zero build warnings. (A feathered `<Stroke>` has no fill rule and always renders.)
- **Paint Order Rule:** Inside a single `<Shape>`, paints draw **last-declared-on-top** (opposite of sibling `<Shape>` order, which is **first-declared-on-top**!). Place drop-shadow feathered fill first, base gradient fill second, and inner-rim feathered fill third.

### 4.3 Clipping & Layer Ordering
- **`ClippingShape`** (typeKey `42`): Place inside a `<Shape>` or `<Node>` (clips all descendants) with `sourceId="<clipperId>"`, `fillRule="nonZero|evenOdd|clockwise"`, `isVisible="true"`.
  - **Gotcha:** Keep the clipper shape **visible** (never `hidden="true"` — hidden clippers produce empty masks at runtime). Omit `<Fill>` and `<Stroke>` so the clipper masks without drawing itself.
- **Draw Order:** Sibling elements in RML draw **first-declared-on-top** (like a design tool layers panel, opposite of SVG/HTML). Dynamic reordering during animation uses `<DrawRules>` + nested `<DrawTarget drawableId="..." placementValue="before|after"/>`.

### 4.4 Raster Images, Layered PSDs & Hybrid 2.5D Workflows
- **`ImageAsset`** (root child of `<Rive>`): `<ImageAsset file="path/to/part.png" name="part" id="0:60"/>` supports `.png`, `.jpg`, `.jpeg`, `.webp` (bytes embedded at build time by default; optional `exportTypeValue="referenced|hosted"`, `samplerFilter` `0`=bilinear / `1`=nearest).
  - Note: `file=` is an RML authoring attribute not shown in `rive schema`, valid on all file assets.
- **`Image` drawable**: `<Image x="..." y="..." originX="0.5" originY="0.5" assetId="0:60"/>` (no `width`/`height`; uses native asset dimensions unless scaled or sized by layout).
- **`LayeredAsset` (PSD):** Rive CLI natively decodes 8-bit RGB PSD layers (raw/RLE) via `<LayeredAsset>` + `<LayerImageAsset>` children and bakes them into the `.riv`.
- **Recommended 2.5D Architecture (Hybrid Vector + Raster):**
  - Pure vector RML with `LinearGradient`/`RadialGradient` + `Feather` (`inner="true"` and outer) + `ClippingShape` delivers crisp, lightweight, infinitely scalable 2.5D soft-shaded character parts (head, eyes, expressions, hair highlights, jewelry, clothes).
  - Where painterly textures or complex organic surfaces are desired, combine raster PNG `<Image>` layers deformed by `<Mesh>` + `<Skin>` + bones, or vector overlays on top of raster textures.

### 4.5 Rigging: Bones, Skinning, Meshes, Constraints, Solo & 2.5D Head-Turn
- **Bones:** `<RootBone x="..." y="..." length="..." rotation="...">` with nested `<Bone length="..." rotation="...">` (rotations in **radians**).
- **Constraints:** `TranslationConstraint`, `RotationConstraint`, `ScaleConstraint`, `TransformConstraint`, `DistanceConstraint` (`modeValue`: `0`=closer/circular gate, `1`=further, `2`=exact), `IKConstraint` (`parentBoneCount="1"` for 2-bone elbow/knee, `parentBoneCount="0"` for 1-bone look-at; must sit on a `Bone`), `FollowPathConstraint`.
- **Skinning (Vector Paths & Raster Meshes):**
  - Nest `<Skin xx="..." xy="..." yx="..." yy="..." tx="..." ty="...">` inside `<PointsPath>` or `<Mesh>` with `<Tendon boneId="..." .../>` children in the **same coordinate space** (artboard world space).
  - Attach `<Weight indices="..." values="..."/>` (or `<CubicWeight>` for cubic path vertices) to vertices: 1-based tendon indices packed 1 byte per slot (up to 4 bones), weights must sum to **exact `255`**.
  - Raster `<Mesh triangleIndexBytes="<base64-varuints>">` holds leading `<ContourMeshVertex x y u v/>` silhouette vertices followed by interior `<MeshVertex x y u v/>` vertices, plus optional `<ForcedEdge fromId toId/>` (preserved for Rive Editor re-triangulation).
- **2.5D Head Turn Pattern (from `rive docs rigging`):** Front-facing character art turns cleanly up to ±20° in 2D using a depth-weighted mesh (`Face Turn` bone sliding front features proportionally to Z-depth), an edge-lock ring (`Head Base` at depth 0), counter-sliding back parts (ears/back hair), and `cos(yaw)` narrowing node (`Narrow`). Achieves ~93% geometric fidelity to a true 3D turn!
- **Variant Switching (`Solo`):** `<Solo activeComponentId="0:61">` renders only one child at a time; key `activeComponentId` (propertyKey `296`) with `KeyFrameId` (`interpolationType="hold"`) or bind via ViewModel for crisp mouth/eye/hand swaps.
- **2D Pose Scrubbing (`Joystick`):** `<Joystick posX posY width height xId yId [handleSourceId]/>` maps `x`/`y` (`-1`..`1`) across two `LinearAnimation` pose ranges (e.g., head/eye look X & Y).
- **State Machines & Data Binding:**
  - Always set `defaultStateMachineId` on `<Artboard>` (otherwise binds and pointer input are inert in captures/preview!) and declare `<StateMachine>` before `<LinearAnimation>`s.
  - Prefer **ViewModels (`ViewModel` + `DataBindContext` + `TransitionViewModelCondition` + `ListenerViewModelChange`)** over deprecated `StateMachineBool/Number/Trigger`.
  - Give `<Artboard>` a linked `<LayoutComponentStyle>` via `styleId` to avoid `artboard-without-style` warnings in `rive inspect`.
  - Give every state and artboard distinct `x`/`y` coordinates so the Editor graph doesn't stack them at `(0,0)`.
  - Keyframe types must match property types (`KeyFrameDouble`, `KeyFrameColor`, `KeyFrameBool`, `KeyFrameUint`, `KeyFrameId`, `KeyFrameString`, `KeyFrameCallback`); mismatches fail silently!
  - `LinearAnimation.duration` is in **frames** (`fps` default `60`); `StateTransition.duration` is in **milliseconds**; `exitTimeIsPercetange` uses the format's literal misspelling.

---

## 5. Verified Export & Genuine Rive Rendering Pipeline

### 5.1 Genuine Headless Rive Rendering Pipeline (Ready Now — No Login Needed)
Every visual validation frame is compiled and rendered by Rive's actual native GPU runtime (not a mocked SVG/HTML approximation):

1. **Structural compile & runtime re-import check:**
   ```bash
   export PATH="/Users/apple/.rive/bin:$PATH"
   rive rive-project --verify --format=json
   rive inspect rive-project --summary
   ```
2. **Single-frame genuine Rive PNG capture (with pixel probe & diff check):**
   ```bash
   rive rive-project \
     --screenshot=validation/screenshots/neutral_frame0.png \
     --advance=1 \
     --probe=250,250
   ```
3. **Multi-frame / multi-expression batch rendering in one GPU context (`--commands`):**
   ```bash
   cat << 'EOF' | rive rive-project --commands
   screenshot validation/screenshots/pose_idle_f0.png
   advance 30
   screenshot validation/screenshots/pose_idle_f30.png
   data mood=1
   advance 15
   screenshot validation/screenshots/pose_happy.png
   quit
   EOF
   ```
4. **Automated pixel comparison (`--compare` or ImageMagick):**
   ```bash
   rive rive-project --screenshot=validation/screenshots/check.png --advance=30 \
     --compare=validation/screenshots/pose_idle_f0.png
   # Or side-by-side contact sheet via ImageMagick:
   magick montage ref.png render.png -tile 2x1 -geometry +10+10 validation/comparisons/side_by_side.png
   ```

### 5.2 Sanity Round-Trip Verification Results
Tested two projects during Checkpoint 1 setup:
1. **Workspace scaffold (`rive-project/`):**
   - `rive rive-project --verify --format=json` → `success: true`, `0 errors`, `0 warnings`, `3.9ms`.
   - `rive inspect rive-project --summary` → `problems: []`, `12` artboard objects.
   - `rive rive-project --screenshot=... --advance=1 --probe=250,250` → built `205 bytes` in `1ms`, rendered `500x500` 8-bit sRGB PNG, probed exact background color `FF282828`.
2. **Hybrid feature test (scratch project):**
   - Tested `rive svg` on an SVG with `LinearGradient`, `RadialGradient`, cubic Bezier `path`, rounded `rect`, and `clipPath` → cleanly generated idiomatic RML with flipped draw order.
   - Tested combined **Feathered 2.5D Orb** (outer drop shadow + radial gradient + `inner="true"` rim light with `fillRule="clockwise"`), **Skinned Raster PNG `<Image>` with `<Mesh>` + `<RootBone>`/`<Bone>` + `<Skin>`/`<Tendon>`/`<Weight>`**, **`<Solo>`**, and **60fps pingPong `<LinearAnimation>`**.
   - `rive ... --verify` → `success: true`, `4,243 B` embedded PNG, `0 errors`, `0 warnings`.
   - `rive ... --commands` → rendered `f0.png` and `f30.png` (`400x400` PNG) in ~35ms total.
   - `--compare` confirmed **`8.62%` pixel difference (13,792 / 160,000 px)** from bone-driven mesh deformation, and visual inspection confirmed smooth soft feathering, inner rim shading, radial gradient, and crisp raster mesh bending.

### 5.3 Production Disk Exports (`.riv` and `.rev`)
Once authenticated via `rive login`:
```bash
# Runtime .riv export -> exports/runtime/vidyaspark-character.riv
rive rive-project --publish=local --output-dir=../exports/runtime

# Editable .rev export -> exports/editable/vidyaspark-character.rev
rive rive-project --rev=exports/editable/vidyaspark-character.rev
```
*(Note: `--publish` and `--rev` can also be combined in a single invocation. `--output-dir` resolves relative to the project directory, while `--rev` resolves relative to the current working directory.)*

---

## 6. CLI Limitations & Manual Rive Editor / Auth Requirements

| Capability / Limitation | CLI Support (`rive 1.15.0`) | Workaround / Requirement |
|---|---|---|
| **Disk `.riv` export (`--publish`) & `.rev` export (`--rev`)** | Supported (`rive login` active as `vipulp-QP39W`) | Verified exporting `vidyaspark_newton_neutral.riv` (`122.2 KB`) and `.rev` (`204.2 KB`). Full contract documented in `documentation/rive_rig_architecture_spec.md`. |
| **QuiverAI vectorization (`rive illustrate`)** | Supported, **requires `rive login` + paid workspace agent credits** | Can author clean vector SVGs + `rive svg`, hand-author RML, or use hybrid raster+mesh until/unless user logs in with credits. |
| **Mesh Auto-Trace & Auto-Weights** | **Not built into CLI** (CLI only validates & stores authored vertices/triangles/weights) | Either generate alpha-contour meshes + Delaunay triangulation + smooth bone weights via Python (`uv run --with pillow --with scipy ...`) following `rive docs rigging#mesh-craft`, OR trace/weight inside `Rive.app` (`0.9.1224`) and export `.rev` → `rive create --from-rev`. |
| **Relative (`nameBased`) Data Binding** | **Cannot be authored in CLI** (`ManifestAsset` is only generated by Rive Editor) | Always use **absolute `sourcePathIds`** (`"vmId-propId"`) in RML; never set `nameBased="true"`. |
| **Retina `@2x`/`@3x` Script Surface Scale Check** | Headless `--screenshot` always runs at `@1x` | Only affects scripted `Canvas`/`GPUCanvas`; verify in live window or web runtime if custom GPU shaders are ever added. |
| **Audio Playback Verification** | `--screenshot` runs silently (`AudioEvent` logs trigger text); `--render-audio` exports script audio WAV | Use `rive rive-project` desktop preview for live listening if audio is added later. |
| **Web Runtime Parity (transparent additive blend, 120Hz sub-frame ramps)** | Headless preview uses opaque backdrop & whole-frame stepping | Test final exported `.riv` in local Chrome (`159.0`) with `@rive-app/webgl2` / `@rive-app/canvas` during Checkpoint 3 web playground verification. |
