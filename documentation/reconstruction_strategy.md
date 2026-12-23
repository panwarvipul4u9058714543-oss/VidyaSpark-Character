# VidyaSpark 2.5D Interactive Character — Reconstruction Strategy

**Character:** Caricature Sir Isaac Newton (VidyaSpark 2.5D Interactive AI Tutor)  
**Primary Visual Authority:** [`references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg`](file:///Users/apple/Downloads/VidyaSpark-Character/references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg)  
**Target Toolchain:** Rive CLI `1.16.0` (Authenticated via `rive login`; Native RML + GPU Headless Verification + Direct `.riv`/`.rev` Disk Exports — see [`documentation/environment_and_rive_capabilities.md`](file:///Users/apple/Downloads/VidyaSpark-Character/documentation/environment_and_rive_capabilities.md))

---

## 1. Executive Decision Summary

- **Selected Primary Strategy:** **Approach A — 100% Native Rive Vector + 2.5D Gradients & Vector Feathering**
- **Designated Fallback Rule:** **Approach C — Hybrid Raster-Vector** *(vector face, eyes, brows, nose, mouth/visemes, torso, limbs, apple + high-resolution transparent PNG mesh-deformed wig clusters ONLY if wig vector path complexity hits a rendering/authoring bottleneck)*
- **Hero Neutral Pose & 2.5D Trajectory:** Checkpoint 1 reconstructs `#1 Original`'s iconic **3/4-left neutral pose** (`~70%` head+wig / `~30%` body caricature silhouette) with full modular anatomy and occluded backing layers; Phase 5 extends this modular vector hierarchy with a **2.5D Joystick head-turn sweep** bridging 3/4-left (`#1 Original`) through centered front (`0°`) to 3/4-right (`+28°`) and pitch up/down (`-20°..+22°`).

---

## 2. Comparative Evaluation of Reconstruction Approaches

### Approach A — Pure Native Rive Vector + 2.5D Gradients & Vector Feathering (**SELECTED**)
- **Visual Fit to `#1 Original`:** **Optimal (10/10).** `#1 Original` (`fbc58034a3871f099f91b4a0f9d313b1.jpg`) is natively a **clean 2D cel-shaded vector cartoon** defined by solid flat fills, crisp dark ink outlines (`#110801`), hard-edged cel shadows, and glossy pill highlights—with zero painterly grain, brushstroke noise, or photographic texture. Native Rive `PointsPath` cubics + `LinearGradient`/`RadialGradient` + subtle `<Feather>` (`inner="true"` and drop shadow) reproduce its visual identity at near-100% fidelity while elevating it with soft 2.5D depth volume.
- **Rive CLI `1.16.0` Compatibility:** **Native & First-Class.** Verified via `rive doctor` (signed in), `rive --verify`, `rive inspect`, `rive svg`, native GPU `--screenshot`/`--commands` rendering (~15–35 ms/frame), and direct disk `.riv`/`.rev` export. Supports `ClippingShape` for clipped sclera/pupils/eyelids inside mauve orbital rings, `Solo` for crisp 12-viseme & hand-pose switching, `Joystick` for 2.5D head parallax, `RootBone`/`Bone` + `Skin` + `IKConstraint` for limb/wig secondary motion, `transformAffectsStroke="false"` for uniform outline thickness under squash/stretch, and `ViewModel` data binding.
- **Runtime & Mobile Performance:** **Best-in-class.** Tiny `.riv` binary size (typically `< 150–300 KB`), zero texture decompression overhead, infinite Retina/4K crispness at any scale (`128px` mobile badge to `1000px+` desktop stage), and smooth vertex morphing for expressions/visemes.
- **Primary Challenge & Mitigation:** The Baroque powdered wig contains 40+ dense spiral curls and hatching creases. **Mitigation:** Author the wig as **7 clean, hand-crafted modular vector depth clusters** (`BackWigMass`, `WigInnerShadow`, `CrownCurls`, `LeftUpperRolls`, `LeftLowerRinglets`, `RightUpperRolls`, `RightLowerRinglets`) with intentional Bezier spirals—never naive bitmap auto-tracing (`potrace`/`autotrace`).

### Approach B — Layered Raster (Multi-Part PNG Cutouts + Mesh Deformation) (**REJECTED**)
- **Visual Fit:** **Poor-to-Moderate.** Rasterizing a clean vector character introduces blur/aliasing on dark ink outlines under scaling, breaks crisp stroke uniformity during mesh squash/stretch, and complicates clean 12-viseme mouth swaps, independent eyelid aperture, and eyebrow asymmetry.
- **Rive CLI `1.15.0` Compatibility:** Supported (`<ImageAsset>` + `<Mesh>` + `<Skin>`), **but** `rive 1.15.0` CLI has no built-in Auto-Trace or Auto-Weights (requiring external Python Delaunay triangulation + weight painting for every single part).
- **Runtime Cost:** High `.riv` payload (multi-megabyte embedded PNGs across body parts + expression/hand/mouth variants), visible pixelation when zoomed, and seam artifacts where rotated arms/eyelids meet raster edges.
- **Verdict:** Unnecessary overhead and inferior crispness for an inherently vector-styled character.

### Approach C — Hybrid Raster-Vector (**DESIGNATED FALLBACK ONLY**)
- **Architecture:** Keep **100% Native Rive Vector** for the entire face, eyes/rings/lids/pupils, eyebrows, nose, 12 lip-sync visemes, torso/coat/cravat/buttons, arms/cuffs/hands, breeches/stockings/shoes, and bitten green apple; render **ONLY** the 7 Baroque powdered wig clusters as high-resolution (`2×`) transparent PNGs with matched `#110801` stroke weight and `#D3C4BE` silver-taupe palette, deformed via `<Mesh>` + `<Skin>` + spring bones.
- **Pros:** Eliminates high path counts in the wig while preserving 100% crisp vector animation on every facial and body feature.
- **Cons:** Adds external PNG build pipeline, increases `.riv` payload size (`+400–800 KB`), and risks subtle anti-aliasing/stroke mismatch between raster wig edges and vector face/coat outlines at extreme zoom levels.
- **Fallback Trigger Rule:** Activate Approach C **only if** (1) pure-vector wig authoring fails visual QA fidelity after 2–3 refinement passes in Checkpoint 1, OR (2) wig vector complexity exceeds mobile performance budgets (`> 350–400` total shapes/paths or frame time spikes).

### Approach D — Existing Layered Artwork Import (PSD / AI / Layered SVG) (**NOT APPLICABLE**)
- **Availability Audit:** Verified across all 21 files acquired from Google Drive folder `1kNL-69iXHw0JSgbrOVBmPyYbHEE1EhyX`: **0 PSD files, 0 AI files, 0 SVG files** exist (`references/supporting-assets/` is empty). All source materials are flattened JPEG/PNG rasters.
- **Verdict:** Not available; modular vector artwork must be cleanly authored from scratch using `#1 Original` and `documentation/character_specification.md`.

---

## 3. Selected Technical Architecture (Approach A Details)

### 3.1 Authoring & Asset Pipeline
- **Editable Source & Compilation:** Modular clean vector geometry generated/authored into editable SVG (`artwork/vector/newton_neutral.svg`) and native RML (`rive-project/scene.rml`), verified offline via:
  - `rive rive-project --verify --format=json` (`0 errors`, `0 warnings`)
  - `rive inspect rive-project --summary` (clean tree, `problems: []`)
  - `rive rive-project --screenshot=...` and `--commands` (genuine native Rive GPU PNG renders at `1000×1000`, `512×512`, `256×256`, and `128×128`)
- **Strict Prohibition:** Never embed `fbc58034a3871f099f91b4a0f9d313b1.jpg` (or any AI sheet crop) as a raster shortcut, and never use automated bitmap auto-tracing (`potrace`/`autotrace`).

### 3.2 Modular Rig-Ready Scene Hierarchy (`1000 × 1000` Artboard)
Built for direct Phase 5 rigging without re-drawing:
- **7 Modular Wig Depth Clusters:** `BackWigMass` & `WigInnerShadow` behind `FaceBase`; `CrownCurls`, `LeftUpperRolls`, `LeftLowerRinglets`, `RightUpperRolls`, `RightLowerRinglets` in `FrontWig` (enables opposite-direction back/front parallax and spring-bone curl bounce).
- **Clipped Eye Architecture:** `LeftEye` and `RightEye` each contain `OrbitalRing` (dusty mauve `#8C7D92`) + `EyeOpening` (`ClippingShape` with `isVisible="true"` and no fill/stroke) masking `Sclera`, `PupilGroup` (pupil + upper-right catchlight), `UpperEyelid` (default ~22% straight pensive droop), and `LowerEyelid`.
- **Prominent Layered Facial Parts:** Independent `ForeheadWrinkle`, `LeftEyebrow`, `RightEyebrow`, `Mouth` (ready for 12-viseme `Solo`/morph swap), and `Nose` (drawn **above** eye rings so the bulbous nose crosses cleanly over the far eye during yaw).
- **Occluded Backing Geometry:** Full cheek/temple skin behind front wig curls; solid peach neck cylinder behind cravat; complete crimson coat chest & lapels behind hands and `AppleProp`; full upper sleeves behind hanging wig ringlets; upper breeches beneath flared coat hem.
- **2.5D Volumetric Shading Rules (Rive `1.15.0`):**
  - Combine flat `#1 Original` base fills with subtle `LinearGradient`/`RadialGradient` volume and `<Feather inner="true">` rim/core shading.
  - **Mandatory RML Rule:** Every feathered `<Fill>` MUST declare `fillRule="clockwise"` (otherwise it vanishes silently in Rive `1.15.0`); sibling shapes draw first-on-top while paints inside one `<Shape>` draw last-on-top.
  - Keep dark ink outlines (`#110801`) crisp and legible down to `128×128` mobile scale.

### 3.3 Neutral Pose & Phase 5 2.5D Head-Turn Plan
- **Checkpoint 1 (Hero Neutral Pose):** Reconstruct `#1 Original`'s signature **3/4-left neutral stance** holding the bitten green apple so side-by-side visual fidelity against Tier 1 can be audited at pixel level before rigging begins.
- **Phase 5 (2.5D Turn & Control Rig):** Introduce `Joystick`-driven `HeadYaw` (`-1..+1`) and `HeadPitch` (`-1..+1`) blending smoothly between **3/4-Left** (`#1 Original`), **Front-Centered** (`12_27_40` / `12_27_57` center), and **3/4-Right** (`12_27_51` / `12_27_57` right) using differential parallax multipliers (Nose `+36px` > Mouth/Eyes/Brows `+22–24px` > Face `+10px` > Front Wig `+6px` vs Back Wig `-22px` counter-shift) and far-eye/far-wig horizontal foreshortening (`scaleX → 0.72–0.78`).

---

## 4. Commercial Licensing & Reference Rights Notice

> [!NOTE]
> **Status Update (2026-12-23):**
> - **Licensing Flag Reviewed:** The user has reviewed and acknowledged the `VectorStock.com/22653990` commercial licensing notice below prior to proceeding with Checkpoint 1 Round 3 polish and Phase 5+ rigging.
> - **Rive CLI Authenticated:** The user has completed `rive login` (`rive 1.16.0` verified signed in via `rive doctor`), unblocking direct disk `.riv` (`exports/runtime/`) and editable `.rev` (`exports/editable/`) exports.

> [!WARNING]
> **Pre-Commercial-Launch Compliance Reminder — VectorStock Reference Rights**
>
> The `#1 Original Approved Character Image` provided in the project Google Drive folder — [`references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg`](file:///Users/apple/Downloads/VidyaSpark-Character/references/original/fbc58034a3871f099f91b4a0f9d313b1.jpg) — contains a **VectorStock stock-preview watermark banner** across rows `y = 1000..1079` bearing the stock identifier **`VectorStock.com/22653990`**.
>
> - **Clean Engineering Handling:** Our reconstruction strictly excludes the watermark banner and authors 100% original Rive vector geometry (`artwork/vector/` + `rive-project/scene.rml`) without copying or embedding any pixels from the preview file.
> - **Legal / Commercial Clearance Reminder (Reviewed by User):** Because the character design closely replicates the visual identity of VectorStock asset `#22653990` (as directed for Checkpoint 1 fidelity), ensure one of the following is in place before public/commercial VidyaSpark launch:
>   1. Confirm VidyaSpark holds an appropriate **VectorStock Commercial / Extended License** covering interactive software/app character rigging & derivative animation rights for asset `#22653990`, **OR**
>   2. Obtain direct rights/assignment from the original VectorStock illustrator, **OR**
>   3. Apply a deliberate **original brand redesign pass** so the final shipping VidyaSpark mascot is legally distinct original IP.
