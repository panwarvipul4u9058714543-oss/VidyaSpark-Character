# Rive 1.16.0 Rig, ViewModel & WebGL2 Data Binding Architecture Specification

> **Author:** `env-rive` (Environment & Rive Tooling Specialist)  
> **Verified Against:** `rive 1.16.0` (signed in, live sandbox compile + `--verify` + `inspect` + `--data-dump` + `--commands` GPU pixel tests) and `@rive-app/webgl2@2.61.0` official Rive Web Runtime documentation.  
> **Consumers:** `@character-artist` (Phases 5–11 RML authoring) and `@app-engineer` (Phases 12–14 `RiveCharacterAdapter.ts` & Playground).

---

## 1. Top-Level Contract Identifiers

| Asset / Symbol | Exact Name | Notes |
|---|---|---|
| Runtime `.riv` export | `exports/runtime/vidyaspark_newton.riv` | Synced to `playground/public/assets/vidyaspark_newton.riv` |
| Editable `.rev` backup | `exports/editable/vidyaspark_newton.rev` | Exported via `rive rive-project --rev=...` |
| Artboard | `Artboard` (`1000×1000`, transparent background) | Set `defaultStateMachineId`, `viewModelId`, `viewModelInstanceId`, and `styleId` |
| State Machine | `CharacterController` | Declared **before** `<LinearAnimation>`s inside `<Artboard>` |
| ViewModel | `CharacterViewModel` | Root child of `<Rive>` with `defaultInstanceId` pointing to `Default` |
| Default Instance | `Default` (`exports="true"`) | Automatically bound via `autoBind: true` in `@rive-app/webgl2` |

> **Transparent Canvas Tip:** Remove `<Fill name="Background">` from `<Artboard>` (keep `<GroundShadow>` under Newton's feet) so the Playground's Light / Neutral / Dark backdrop switcher shows cleanly behind the character.

---

## 2. `CharacterViewModel` — Exact 19-Property Data Binding Contract

All 19 properties live flat on `CharacterViewModel` (camelCase names; no nested ViewModels needed, so CLI `--data=<name>=<val>` and Web `vmi.<type>("<name>")` use identical bare property names).

### 2.1 Property Table

| # | Property Name | RML Property Element | RML Instance Element | Type | Range / Enum | Default | Sign / Semantic Convention |
|---|---|---|---|---|---|---|---|
| 1 | `activity` | `ViewModelPropertyEnumCustom` | `ViewModelInstanceEnum` | Enum | `Activity` (9) | `"idle"` | High-level posture / lifecycle mode |
| 2 | `emotion` | `ViewModelPropertyEnumCustom` | `ViewModelInstanceEnum` | Enum | `Emotion` (15) | `"neutral"` | Facial expression preset |
| 3 | `gesture` | `ViewModelPropertyEnumCustom` | `ViewModelInstanceEnum` | Enum | `Gesture` (15) | `"none"` | Hand/arm gesture (`"none"` = neutral apple-holding pose) |
| 4 | `mouthShape` | `ViewModelPropertyEnumCustom` | `ViewModelInstanceEnum` | Enum | `MouthShape` (12) | `"neutral"` | Active lip-sync viseme (`Solo` target) |
| 5 | `lookX` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[-1, 1]` | `0` | `-1` = viewer's left, `0` = neutral, `+1` = viewer's right |
| 6 | `lookY` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[-1, 1]` | `0` | **`-1` = look down, `0` = neutral, `+1` = look up** |
| 7 | `headTurnX` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[-1, 1]` | `0` | `-1` = turn viewer's left, `0` = approved neutral, `+1` = turn viewer's right |
| 8 | `headTurnY` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[-1, 1]` | `0` | **`-1` = pitch down, `0` = neutral, `+1` = pitch up** |
| 9 | `headTilt` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[-1, 1]` | `0` | `-1` = tilt CCW (left), `0` = level, `+1` = tilt CW (right) |
| 10 | `bodyLean` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[-1, 1]` | `0` | `-1` = lean left, `0` = upright, `+1` = lean right |
| 11 | `energy` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[0, 1]` | `0.5` | `0` = calm/minimal motion, `0.5` = natural, `1` = lively/energetic |
| 12 | `eyeOpen` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[0, 1]` | `1` | `0` = fully closed, **`1` = neutral ~21% pensive droop** (wide-open driven by Surprised/Excited emotion layer) |
| 13 | `mouthOpen` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[0, 1]` | `0` | `0` = closed/rest, `1` = max jaw/mouth opening scale |
| 14 | `smileIntensity` | `ViewModelPropertyNumber` | `ViewModelInstanceNumber` | Number | `[0, 1]` | `0` | `0` = neutral pout, `1` = full warm smile lift |
| 15 | `speaking` | `ViewModelPropertyBoolean` | `ViewModelInstanceBoolean` | Boolean | `false \| true` | `false` | Enables autonomous speaking mouth animation when `true` |
| 16 | `reducedMotion` | `ViewModelPropertyBoolean` | `ViewModelInstanceBoolean` | Boolean | `false \| true` | `false` | Damps/pauses idle sway, secondary wig bounce, and particle effects |
| 17 | `celebrate` | `ViewModelPropertyTrigger` | `ViewModelInstanceTrigger` | Trigger | one-shot | — | Fires celebratory one-shot jump/sparkle and auto-returns to resting state |
| 18 | `blink` | `ViewModelPropertyTrigger` | `ViewModelInstanceTrigger` | Trigger | one-shot | — | Fires instant natural blink cycle and auto-returns to open/idle |
| 19 | `reset` | `ViewModelPropertyTrigger` | `ViewModelInstanceTrigger` | Trigger | one-shot | — | Immediately returns transient one-shot layers to neutral/resting state |

> **IMPORTANT Coordinate Convention for `lookY` & `headTurnY` (`+1 = UP`, `-1 = DOWN`):**  
> In Rive `<Joystick>`, `y = -1` maps to **frame 0** and `y = +1` maps to **last frame** (because artboard Y grows downward). To make **`+1 = UP` and `-1 = DOWN`** seamlessly for both UI sliders and gaze coordinates, **either**:
> - Set `invertY="true"` on `<Joystick>` and author `yId` frame `0` = UP pose, frame `duration` = DOWN pose; **OR**
> - Leave `invertY` unset and author `yId` frame `0` = DOWN pose, frame `duration` = UP pose!  
> *(Recommendation: author `yId` frame 0 = DOWN, frame 30 = Neutral, frame 60 = UP with NO `invertY` — then `-1` → frame 0 (DOWN), `0` → frame 30 (Neutral), `+1` → frame 60 (UP)!)*

### 2.2 Custom Enums (Exact `key` & `value` Strings)

> **Verified Rule:** Always set `key` **and** `value` identically to the exact lowercase protocol string (`<DataEnumValue key="neutral" value="neutral" id="..."/>`). In `rive 1.16.0`, CLI `--data` / `--data-dump` and `@rive-app/webgl2` `enum().value` operate on the enum's string key; matching `key` and `value` guarantees 100% parity across CLI, WebGL2, and Rive Editor.

1. **`Activity` (9 values):**
   `idle`, `listening`, `thinking`, `speaking`, `explaining`, `encouraging`, `celebrating`, `entering`, `exiting`
2. **`Emotion` (15 values):**
   `neutral`, `happy`, `curious`, `thinking`, `confused`, `surprised`, `concerned`, `excited`, `realization`, `encouraging`, `proud`, `focused`, `listening`, `skeptical`, `gentle_correction`
3. **`Gesture` (15 values):**
   `none`, `relaxed`, `wave`, `point_left`, `point_right`, `point_up`, `point_down`, `open_palm`, `thumbs_up`, `hand_on_chin`, `shrug`, `fist_pump`, `present_object`, `demonstrate_idea`, `encourage`
4. **`MouthShape` (12 values):**
   `neutral`, `mbp`, `aa`, `ee`, `oo`, `uu`, `fv`, `l`, `th`, `sz`, `smile`, `speak_slight`

---

## 3. Verified `rive 1.16.0` RML Syntax Reference (Tested Live)

Every snippet below was compiled with `rive --verify`, checked with `rive inspect --summary` (`problems: []`), inspected with `--data-dump`, and pixel-verified via `--commands` GPU renders.

### 3.1 Artboard, ViewModel, Custom Enums & Default Instance

```xml
<Rive version="1" kind="fragment">
    <Artboard defaultStateMachineId="0:100"
              viewModelId="0:500"
              viewModelInstanceId="0:501"
              styleId="0:5"
              width="1000" height="1000"
              name="Artboard" id="0:2">
        <LayoutComponentStyle name="Artboard Style" id="0:5"/>
        <!-- Scene hierarchy, Joysticks, StateMachine, then LinearAnimations -->
    </Artboard>

    <!-- Root-level Custom Enums (must be referenced by a ViewModelPropertyEnumCustom to export) -->
    <DataEnumCustom name="MouthShape" id="0:600">
        <DataEnumValue key="neutral" value="neutral" id="0:601"/>
        <DataEnumValue key="mbp"     value="mbp"     id="0:602"/>
        <DataEnumValue key="aa"      value="aa"      id="0:603"/>
        <!-- ...all 12 values... -->
    </DataEnumCustom>

    <!-- Root-level ViewModel & Default Instance -->
    <ViewModel defaultInstanceId="0:501" name="CharacterViewModel" id="0:500">
        <ViewModelPropertyEnumCustom enumId="0:600" name="mouthShape" id="0:512"/>
        <ViewModelPropertyNumber name="lookX" id="0:510"/>
        <ViewModelPropertyBoolean name="speaking" id="0:515"/>
        <ViewModelPropertyTrigger name="blink" id="0:514"/>

        <!-- exports="true" is REQUIRED so runtime exports the default instance -->
        <ViewModelInstance exports="true" name="Default" id="0:501">
            <!-- ViewModelInstanceEnum.propertyValue MUST be the DataEnumValue's id -->
            <ViewModelInstanceEnum propertyValue="0:601" viewModelPropertyId="0:512"/>
            <ViewModelInstanceNumber propertyValue="0" viewModelPropertyId="0:510"/>
            <ViewModelInstanceBoolean propertyValue="false" viewModelPropertyId="0:515"/>
            <ViewModelInstanceTrigger viewModelPropertyId="0:514"/>
        </ViewModelInstance>
    </ViewModel>
</Rive>
```

### 3.2 Multi-Layer `StateMachine` & `TransitionViewModelCondition`s

> **Exact Layer Tag:** `<StateMachineLayer>` (NOT `<AnimationLayer>`!).  
> **Layer Execution:** All `<StateMachineLayer>`s run simultaneously every frame. Never let two layers key the same property on the same node — use nested non-colliding pivot nodes!  
> **Mandatory States per Layer:** `<AnyState>`, `<ExitState>`, `<EntryState>` (with a `<StateTransition stateToId="..."/>`), plus distinct `x`/`y` coordinates on every state (`states-overlap` check). States take **NO `name` attribute** (a `name` on any state is a build error!).

#### Exact `BindableProperty*` → `propertyKey` → `TransitionValue*Comparator` Table
| ViewModel Property Type | Bindable Element | `DataBindContext.propertyKey` | Right-Hand Comparator |
|---|---|---|---|
| `ViewModelPropertyNumber` | `BindablePropertyNumber` | **`636`** | `<TransitionValueNumberComparator value="0.5"/>` |
| `ViewModelPropertyEnumCustom` | `BindablePropertyEnum` | **`637`** | `<TransitionValueEnumComparator value="<DataEnumValue id>"/>` |
| `ViewModelPropertyBoolean` | `BindablePropertyBoolean` | **`634`** | `<TransitionValueBooleanComparator value="true\|false"/>` |
| `ViewModelPropertyTrigger` | `BindablePropertyTrigger` (`propertyValue="1"`) | **`686`** | `<TransitionValueTriggerComparator/>` |

> **Operators (`opValue`):** `equal` *(default)*, `notEqual`, `lessThan`, `lessThanOrEqual`, `greaterThan`, `greaterThanOrEqual`.  
> **Units:** `StateTransition.duration` is **milliseconds** (e.g. `duration="180"`). `LinearAnimation.duration` is **frames** (`fps="60"`).  
> **Exit Time Spelling:** `enableExitTime="true" exitTimeIsPercetange="true" exitTime="100"` (**literal typo `Percetange` is required by the format!**).  
> **Interruptible Blends:** Add `enableEarlyExit="true"` on transitions so rapid enum/state changes reverse smoothly mid-blend instead of waiting.

```xml
<StateMachine name="CharacterController" id="0:100">
    <!-- Example: Enum-driven layer via AnyState transitions -->
    <StateMachineLayer name="SpeechVisemeLayer" id="0:110">
        <AnyState x="200" y="-120" id="0:111">
            <StateTransition stateToId="0:115" duration="60" enableEarlyExit="true">
                <TransitionViewModelCondition opValue="equal">
                    <TransitionPropertyViewModelComparator>
                        <BindablePropertyEnum>
                            <DataBindContext sourcePathIds="0:500-0:512" propertyKey="637"/>
                        </BindablePropertyEnum>
                    </TransitionPropertyViewModelComparator>
                    <TransitionValueEnumComparator value="0:603"/> <!-- DataEnumValue id for "aa" -->
                </TransitionViewModelCondition>
            </StateTransition>
        </AnyState>
        <ExitState x="420" y="-120" id="0:112"/>
        <EntryState x="0" y="0" id="0:113">
            <StateTransition stateToId="0:114"/>
        </EntryState>
        <AnimationState x="160" y="0" animationId="0:220" id="0:114"/>
        <AnimationState x="320" y="0" animationId="0:221" id="0:115"/>
    </StateMachineLayer>

    <!-- Example: Trigger one-shot with auto-return via exitTime -->
    <StateMachineLayer name="EyelidBlinkLayer" id="0:130">
        <AnyState x="200" y="-120" id="0:131"/>
        <ExitState x="420" y="-120" id="0:132"/>
        <EntryState x="0" y="0" id="0:133">
            <StateTransition stateToId="0:134"/>
        </EntryState>
        <AnimationState x="160" y="0" animationId="0:240" id="0:134">
            <StateTransition stateToId="0:135" duration="0">
                <TransitionViewModelCondition opValue="equal">
                    <TransitionPropertyViewModelComparator>
                        <BindablePropertyTrigger propertyValue="1">
                            <DataBindContext sourcePathIds="0:500-0:514" propertyKey="686"/>
                        </BindablePropertyTrigger>
                    </TransitionPropertyViewModelComparator>
                    <TransitionValueTriggerComparator/>
                </TransitionViewModelCondition>
            </StateTransition>
        </AnimationState>
        <AnimationState x="340" y="0" animationId="0:241" reset="true" id="0:135">
            <StateTransition stateToId="0:134" duration="0"
                             enableExitTime="true" exitTimeIsPercetange="true" exitTime="100"/>
        </AnimationState>
    </StateMachineLayer>
</StateMachine>
```

### 3.3 Continuous 2D & 1D Controls (`Joystick`, `BlendState1DViewModel`, `BlendStateDirect`)

#### A. `<Joystick>` Driven Directly by ViewModel `[-1, 1]` Numbers (Recommended for `lookX`/`lookY` & `headTurnX`/`headTurnY`!)
A `<Joystick>` with NO `handleSourceId` takes `x` (`propertyKey="299"`) and `y` (`propertyKey="300"`) directly in `[-1, 1]` and scrubs `xId` and `yId` `LinearAnimation`s (`-1` = frame `0`, `0` = middle frame, `+1` = last frame)!
```xml
<!-- Direct 2D scrub: zero converter needed for [-1, 1] inputs! -->
<Joystick x="0" y="0" posX="500" posY="500" width="100" height="100"
          xId="0:210" yId="0:211" name="EyeGazeJoystick" id="0:15">
    <DataBindContext sourcePathIds="0:500-0:510" propertyKey="299"/> <!-- lookX -->
    <DataBindContext sourcePathIds="0:500-0:511" propertyKey="300"/> <!-- lookY -->
</Joystick>
```
> **Optional Smoothing:** Attach a `<DataConverterInterpolator interpolationType="linear" duration="0.08" name="SmoothFast" id="0:710"/>` via `converterId="0:710"` on `<DataBindContext>` for buttery-smooth continuous gaze/head-turn easing without host-side interpolation!

#### B. `<BlendState1DViewModel>` (Recommended for `headTilt`, `bodyLean`, `eyeOpen`, `mouthOpen`, `smileIntensity`!)
> **Critical Rule:** `BlendState1D` weights run **`0..100`**, and `<BlendAnimation1D>` children MUST be in **strictly ascending `value` order** (`0`, `50`, `100`). Use a root `<DataConverterRangeMapper>` to map `[-1, 1]` or `[0, 1]` to `[0, 100]` with clamping!

```xml
<!-- Root-level Range Mappers -->
<DataConverterRangeMapper minInput="-1" maxInput="1" minOutput="0" maxOutput="100"
                          clampLower="true" clampUpper="true" name="MapNeg1To1_0To100" id="0:700"/>
<DataConverterRangeMapper minInput="0" maxInput="1" minOutput="0" maxOutput="100"
                          clampLower="true" clampUpper="true" name="Map0To1_0To100" id="0:701"/>

<!-- Inside a StateMachineLayer -->
<BlendState1DViewModel x="200" y="0" id="0:124">
    <BindablePropertyNumber>
        <DataBindContext sourcePathIds="0:500-0:513" propertyKey="636" converterId="0:700"/>
    </BindablePropertyNumber>
    <BlendAnimation1D animationId="0:230" value="0"/>
    <BlendAnimation1D animationId="0:231" value="50"/>
    <BlendAnimation1D animationId="0:232" value="100"/>
</BlendState1DViewModel>
```

#### C. `<BlendStateDirect>` (Additive / Multi-Channel Direct Weighting, e.g. `energy`, `smileIntensity`, `mouthOpen`)
> **Critical Rule:** `blendSource="2"` is **mandatory** on `<BlendAnimationDirect>` so it reads the nested `<BindablePropertyNumber>` instead of a deprecated input (`0`) or static `mixValue` (`1`). Output range is `0..100`!

```xml
<BlendStateDirect x="200" y="0" id="0:125">
    <BlendAnimationDirect animationId="0:250" blendSource="2">
        <BindablePropertyNumber>
            <DataBindContext sourcePathIds="0:500-0:520" propertyKey="636" converterId="0:701"/>
        </BindablePropertyNumber>
    </BlendAnimationDirect>
</BlendStateDirect>
```

### 3.4 `<Solo>` Swapping & Keyable Property Keys

Use `<Solo activeComponentId="...">` for crisp mouth viseme swaps (12 children) and hand pose swaps:
```xml
<Solo x="0" y="0" activeComponentId="0:31" name="MouthVisemeSolo" id="0:30">
    <Node name="V_neutral" id="0:31">...</Node>
    <Node name="V_aa" id="0:32">...</Node>
</Solo>

<!-- Switching Solo inside a LinearAnimation -->
<LinearAnimation fps="60" duration="1" name="Viseme_aa" id="0:221">
    <KeyedObject objectId="0:30">
        <KeyedProperty property="activeComponentId"> <!-- or propertyKey="296" -->
            <KeyFrameId value="0:32" frame="0" interpolationType="hold"/>
        </KeyedProperty>
    </KeyedObject>
</LinearAnimation>
```

#### Verified `property` Names & Numeric `propertyKey`s
| Target Type | Property Name | `propertyKey` | Keyframe Element | Notes |
|---|---|---|---|---|
| `Node` / `Shape` / `Solo` | `x` | `13` | `KeyFrameDouble` | Parent-space X |
| `Node` / `Shape` / `Solo` | `y` | `14` | `KeyFrameDouble` | Parent-space Y |
| `Node` / `Shape` / `Solo` | `rotation` | `15` | `KeyFrameDouble` | **Radians** (`2π = 6.2831855`) |
| `Node` / `Shape` / `Solo` | `scaleX` | `16` | `KeyFrameDouble` | Horizontal scale (`1.0` default) |
| `Node` / `Shape` / `Solo` | `scaleY` | `17` | `KeyFrameDouble` | Vertical scale (`1.0` default) |
| `Node` / `Shape` / `Solo` | `opacity` | `18` | `KeyFrameDouble` | Multiplies into descendants (`0`–`1`) |
| `SolidColor` | `colorValue` | `37` | `KeyFrameColor` | Bare 8-digit ARGB hex |
| `Solo` | `activeComponentId` | `296` | `KeyFrameId` | Always `interpolationType="hold"` |
| `Joystick` | `x` | `299` | `KeyFrameDouble` | Range `[-1, 1]`, bindable directly |
| `Joystick` | `y` | `300` | `KeyFrameDouble` | Range `[-1, 1]`, bindable directly |
| `Feather` | `strength` / `offsetX` / `offsetY` | `749` / `750` / `751` | `KeyFrameDouble` | Animatable & bindable |

> **Easing Note:** For smooth motion in `<LinearAnimation>`, set `interpolationType="cubic"` on the **starting** keyframe and nest `<CubicEaseInterpolator x1="0.42" y1="0" x2="0.58" y2="1"/>` inside it (`CubicEaseInterpolator`, NOT `CubicInterpolator`!). For looping animations, explicitly set `loopValue="loop"` or `loopValue="pingPong"` (default is `oneShot`).

---

## 4. Headless CLI Verification & Batch Rendering (`rive 1.16.0`)

Verified live in `rive 1.16.0`: `--data` and `--commands` (`data <prop>=<val>`) directly set numbers, enums (by string key), booleans (`true`/`false`), and fire triggers (any value, e.g. `blink=1`)!

```bash
export PATH="/Users/apple/.rive/bin:$PATH"

# 1. Compile + re-import verification (must be 0 errors, 0 warnings)
rive rive-project --verify --format=json
rive inspect rive-project --summary | jq '.problems'

# 2. Verify all 19 ViewModel properties & enum values
rive rive-project --data-dump=- --advance=1

# 3. Fast single-GPU-context batch pose/expression/viseme render sweep
cat << 'EOF' | rive rive-project --commands
advance 1
screenshot validation/screenshots/pose_neutral.png
data emotion=happy
data smileIntensity=0.8
advance 15
screenshot validation/screenshots/expr_happy.png
data headTurnX=1
data headTurnY=0.8
data lookX=1
data lookY=0.5
advance 10
screenshot validation/screenshots/head_ur_gaze.png
data blink=1
advance 6
screenshot validation/screenshots/blink_closed.png
quit
EOF

# 4. Export signed runtime .riv and editable .rev
rive rive-project --publish=local --output-dir=../exports/runtime
rive rive-project --rev=exports/editable/vidyaspark_newton.rev
```
*(Note: `--publish=local` writes `exports/runtime/<rive.yaml name>.riv`. Rename/copy or set `name: vidyaspark_newton` in `rive-project/rive.yaml` so it emits `vidyaspark_newton.riv` directly!)*

---

## 5. `@rive-app/webgl2` Web Runtime & Data Binding Contract (`@app-engineer`)

### 5.1 Mandatory Package Choice: `@rive-app/webgl2` (`v2.61.0` latest)
- **MUST use `@rive-app/webgl2`** — our character uses **61 Rive `<Feather>` fills** with `fillRule="clockwise"` for 2.5D volumetric shading and soft shadows.
- Official Rive docs confirm **`@rive-app/canvas` (Canvas2D) does NOT support Vector Feathering** and falls back `clockwise` to `nonZero`. Only `@rive-app/webgl2` runs the Rive Renderer on WebGL2 and renders our character with 100% Editor/CLI fidelity!

### 5.2 Verified TypeScript Initialization & Data Binding API

```typescript
import { Rive, Layout, Fit, Alignment } from "@rive-app/webgl2";

const rive = new Rive({
  src: "/assets/vidyaspark_newton.riv",
  canvas: canvasElement,
  artboard: "Artboard",              // optional; matches default artboard
  stateMachine: "CharacterController", // exact single-string param (stateMachines is deprecated)
  autoplay: true,
  autoBind: true,                    // auto-binds CharacterViewModel's Default instance!
  layout: new Layout({
    fit: Fit.Contain,
    alignment: Alignment.Center,
  }),
  // Optional if rendering multiple Rive canvases simultaneously:
  // useOffscreenRenderer: true,
  onLoad: () => {
    rive.resizeDrawingSurfaceToCanvas();

    const vmi = rive.viewModelInstance;
    if (!vmi) {
      throw new Error("No auto-bound ViewModelInstance found on Artboard");
    }

    // 1. Enums (pass exact lowercase protocol key string!)
    const activityProp = vmi.enum("activity");
    if (activityProp) activityProp.value = "explaining";
    // Inspect valid enum options: activityProp.values (string[]) or rive.enums()

    const emotionProp = vmi.enum("emotion");
    if (emotionProp) emotionProp.value = "curious";

    const gestureProp = vmi.enum("gesture");
    if (gestureProp) gestureProp.value = "point_right";

    const mouthShapeProp = vmi.enum("mouthShape");
    if (mouthShapeProp) mouthShapeProp.value = "aa";

    // 2. Numbers (clamped in protocol layer before writing)
    const lookXProp = vmi.number("lookX");
    if (lookXProp) lookXProp.value = 0.6;

    const lookYProp = vmi.number("lookY");
    if (lookYProp) lookYProp.value = 0.4; // +1 = UP, -1 = DOWN

    // 3. Booleans
    const speakingProp = vmi.boolean("speaking");
    if (speakingProp) speakingProp.value = true;

    const reducedMotionProp = vmi.boolean("reducedMotion");
    if (reducedMotionProp) reducedMotionProp.value = false;

    // 4. Triggers (call .trigger() — NOT .value = true!)
    const blinkProp = vmi.trigger("blink");
    blinkProp?.trigger();

    // 5. Optional observability
    // emotionProp?.on((evt) => console.log("Emotion changed:", evt.data));
  },
  onLoadError: (err) => {
    console.error("Failed to load Rive asset:", err);
  },
});
```

### 5.3 Lifecycle, High-DPI & Mobile Performance Rules
1. **High-DPI sharpness:** Call `rive.resizeDrawingSurfaceToCanvas()` inside `onLoad` and inside a `ResizeObserver` callback whenever the stage container resizes.
2. **Visibility & off-screen pausing:** Pause rendering (`rive.pause()`) when `document.hidden === true` or when the canvas leaves the viewport via `IntersectionObserver`, and resume (`rive.play()`) when visible again.
3. **Disposal:** Always remove property observers (`prop.off()`) and call `rive.cleanup()` on component unmount so WebGL2 contexts are never leaked.
4. **Property application timing:** Writing to `vmi.*` updates the bound elements on the **next** state machine advance frame (automatic while playing; if paused, changes appear on resume).
5. **Defensive null checks:** Always guard `vmi.number(name)` / `.enum(name)` / `.boolean(name)` / `.trigger(name)` for `null` and log a structured diagnostic warning if a property is absent in an older `.riv` build.

---

## 6. Critical Silent-Failure Checklist (Avoid These Traps!)

1. **`defaultStateMachineId` required:** Without it on `<Artboard>`, all ViewModel binds are silently inert in CLI captures!
2. **`exports="true"` on `<ViewModelInstance>`:** Without it, the runtime ignores the authored defaults!
3. **`<StateMachineLayer>` not `<AnimationLayer>`**, and **no `name` attribute** on states (`AnimationState`, `BlendState1DViewModel`, `BlendStateDirect`, `AnyState`, `EntryState`, `ExitState`).
4. **Exact `BindableProperty*` `propertyKey`:** Number=`636`, Enum=`637`, Boolean=`634`, Trigger=`686` (with `propertyValue="1"`). Mismatches compile cleanly and do nothing!
5. **`BlendState1D` range is `0..100`** (map `[-1,1]` / `[0,1]` via `DataConverterRangeMapper`) and children MUST be sorted in ascending `value` order.
6. **`BlendAnimationDirect` requires `blendSource="2"`** to read its nested `<BindablePropertyNumber>`.
7. **Key every blended property in every pose** of a blend state, and use `CubicEaseInterpolator` (not `CubicInterpolator`) inside `interpolationType="cubic"` keyframes.
8. **`exitTimeIsPercetange="true"`** (exact typo required by Rive format).
9. **`Feather` inside `<Fill>` requires `fillRule="clockwise"`** (otherwise vanishes silently) and requires `@rive-app/webgl2` on the web.
10. **Non-colliding pivot nodes across all 9 layers:** If two layers animate the same property on the same node, the later layer overwrites the earlier layer — always give each layer its own dedicated parent pivot `<Node>`!
