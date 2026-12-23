# VidyaSpark Technology-Independent Character Behavior Protocol

**Implementation:** [`playground/src/character-controller/protocol.ts`](file:///Users/apple/Downloads/VidyaSpark-Character/playground/src/character-controller/protocol.ts), [`educationalMappings.ts`](file:///Users/apple/Downloads/VidyaSpark-Character/playground/src/character-controller/educationalMappings.ts), [`speechSync.ts`](file:///Users/apple/Downloads/VidyaSpark-Character/playground/src/character-controller/speechSync.ts), [`RiveCharacterAdapter.ts`](file:///Users/apple/Downloads/VidyaSpark-Character/playground/src/character-controller/RiveCharacterAdapter.ts)  
**Design Goal:** Decouple VidyaSpark's AI tutoring & pedagogical logic from any specific animation renderer. The host app emits declarative, validated `CharacterCommand` JSON payloads; concrete runtime adapters (`RiveCharacterAdapter`, or future Spine/Live2D/Three.js adapters implementing `ICharacterRuntimeAdapter`) translate those commands onto the underlying character engine.  
**Verification Status:** Protocol validator, educational mappings, speech scheduler, and mock-bound adapter unit tests pass (`18/18` Vitest suites + Vite TypeScript build clean, `#28`); live headless Chrome QA against the final `.riv` asset is **Pending**.

---

## 1. Canonical JSON Contract

### 1.1 High-Level JSON Representation (`CharacterProtocolJSON`)
```json
{
  "character": "newton",
  "activity": "explaining",
  "emotion": "curious",
  "gesture": "point_right",
  "gaze": {
    "target": "simulation",
    "x": 0.35,
    "y": 0.65
  },
  "headTurnX": 0.42,
  "headTurnY": 0.06,
  "headTilt": 0.08,
  "bodyLean": 0.18,
  "energy": 0.72,
  "eyeOpen": 0.98,
  "smileIntensity": 0.55,
  "reducedMotion": false,
  "speech": {
    "active": true,
    "viseme": "aa",
    "mouthOpen": 0.42
  }
}
```
Incoming `CharacterCommand` payloads accept **partial updates** in either flat form (`lookX`, `lookY`, `speaking`, `mouthShape`, `mouthOpen`, plus triggers `celebrate`, `blink`, `reset`) or nested high-level blocks (`gaze: { target?, x?, y? }`, `speech: { active?, mode?, text?, viseme?, mouthOpen? }`). If both nested and flat fields are supplied in the same command, explicit flat fields take precedence.

---

## 2. Canonical Enums, Numeric Ranges & Defaults

### 2.1 Enumerated Parameters (Strict Lowercase Keys)
| Field | Allowed Values | Default |
|---|---|---|
| `activity` (`9`) | `idle`, `listening`, `thinking`, `speaking`, `explaining`, `encouraging`, `celebrating`, `entering`, `exiting` | `"idle"` |
| `emotion` (`15`) | `neutral`, `happy`, `curious`, `thinking`, `confused`, `surprised`, `concerned`, `excited`, `realization`, `encouraging`, `proud`, `focused`, `listening`, `skeptical`, `gentle_correction` | `"neutral"` |
| `gesture` (`15`) | `none`, `relaxed`, `wave`, `point_left`, `point_right`, `point_up`, `point_down`, `open_palm`, `thumbs_up`, `hand_on_chin`, `shrug`, `fist_pump`, `present_object`, `demonstrate_idea`, `encourage` | `"none"` |
| `mouthShape` / `speech.viseme` (`12`) | `neutral`, `mbp`, `aa`, `ee`, `oo`, `uu`, `fv`, `l`, `th`, `sz`, `smile`, `speak_slight` | `"neutral"` |
| `gaze.target` (`9`) | `camera` `(0,0)`, `user` `(0,0)`, `left` `(-0.75,0)`, `right` `(0.75,0)`, `up` `(0,0.75)`, `down` `(0,-0.75)`, `simulation` `(0.35,0.65)`, `board` `(-0.45,0.35)`, `custom` | `"camera"` |

### 2.2 Continuous Numeric Ranges, Booleans & Triggers
| Parameter | Type | Valid Range | Default | Sign / Semantic Convention |
|---|---|---|---:|---|
| `lookX` | Number | `[-1, 1]` | `0` | `-1` = viewer's left, `+1` = viewer's right |
| `lookY` | Number | `[-1, 1]` | `0` | `-1` = look down, **`+1` = look up** |
| `headTurnX` | Number | `[-1, 1]` | `0` | `-1` = yaw viewer's left, `0` = approved neutral, `+1` = yaw viewer's right |
| `headTurnY` | Number | `[-1, 1]` | `0` | `-1` = pitch down, **`+1` = pitch up** |
| `headTilt` | Number | `[-1, 1]` | `0` | `-1` = tilt CCW left, `+1` = tilt CW right |
| `bodyLean` | Number | `[-1, 1]` | `0` | `-1` = lean left, `+1` = lean right |
| `energy` | Number | `[0, 1]` | `0.5` | `0` = calm breathing/sway, `1` = lively |
| `eyeOpen` | Number | `[0, 1]` | `1` | `0` = closed seal, **`1` = approved neutral ~21% pensive droop** |
| `mouthOpen` | Number | `[0, 1]` | `0` | `0` = closed/rest, `1` = max jaw aperture |
| `smileIntensity` | Number | `[0, 1]` | `0` | `0` = neutral, `1` = full warm smile lift |
| `speaking` | Boolean | `false \| true` | `false` | Active speech state |
| `reducedMotion` | Boolean | `false \| true` | `false` | Suppresses idle sway/auto-blink/FX and scales continuous head/body motion to `0.5×`, `energy ≤ 0.35`, `mouthOpen × 0.65` in `RiveCharacterAdapter` |
| `celebrate`, `blink`, `reset` | One-shot Triggers | `true` | `false` | Transient triggers (`reset: true` restores `DEFAULT_CHARACTER_STATE` while preserving `character` and `reducedMotion`) |

---

## 3. Validation, Clamping & Safe Invalid-Value Handling

`validateCharacterCommand(input, fallbackState)` guarantees that **malformed, unknown, or out-of-range AI payloads NEVER crash or leave the character in an undefined state**:

1. **Non-object root (`null`, primitive, array):** Rejected cleanly with `{ valid: false, command: {}, warnings: [...] }` — previous character state stays untouched.
2. **Enum normalization & safe fallback:** Whitespace/hyphens/case are normalized (`"Point-Right"` → `"point_right"`) with an informational `ProtocolWarning`. Unknown strings or non-strings safely fall back to `fallbackState[field]` (defaulting to neutral/idle/none) and log a structured warning (`{ field, received, fallback, reason }`).
3. **Numeric clamping & NaN/Infinity guard:** Numbers outside `[min, max]` are deterministically clamped (`clampNumber`) with a warning; `NaN`, `±Infinity`, or non-numbers fall back to `fallbackState[key]`.
4. **Boolean & nested block guards:** Non-booleans fall back to `fallbackState[field]` (or `false` for triggers); invalid `gaze` or `speech` objects are ignored with warnings while preserving valid sibling fields.
5. **Runtime Observability:** Every `applyCommand(cmd, source)` call appends a structured `TransitionLogEntry` (`id`, `timestamp`, `source`, `summary`, `command`, `warnings`) to the Playground debug panel.

---

## 4. Default Pedagogical Mappings (11 Educational Events + 5 Composition Demos)

Configurable via `createEducationalMapper(overrides)` in [`educationalMappings.ts`](file:///Users/apple/Downloads/VidyaSpark-Character/playground/src/character-controller/educationalMappings.ts):

### 4.1 The 11 Canonical VidyaSpark Educational Events
| # | Event ID | Category | Activity | Emotion | Gesture | Key Gaze / Head / Triggers |
|---|---|---|---|---|---|---|
| 1 | `student_entered_lesson` | session | `entering` | `happy` | `wave` | Camera gaze, warm tilt `+0.12`, `smile=0.78` |
| 2 | `question_asked` | instruction | `listening` | `curious` | `open_palm` | User gaze, curious tilt `+0.28`, forward lean `+0.25` |
| 3 | `student_thinking` | session | `thinking` | `thinking` | `hand_on_chin` | Gaze `(-0.25, +0.22)`, calm `energy=0.35`, `eyeOpen=0.85` |
| 4 | `correct_answer` | assessment | `encouraging` | `proud` | `thumbs_up` | Camera gaze, high `smile=0.90`, `energy=0.82` |
| 5 | `incorrect_answer` | assessment | `encouraging` | `gentle_correction` | `encourage` | Warm empathetic gaze, gentle tilt `+0.22`, `energy=0.45` |
| 6 | `hint_requested` | instruction | `explaining` | `realization` | `point_up` | Gaze `(+0.18, +0.35)`, `speaking=true`, `mouthShape="ee"` |
| 7 | `ai_explaining` | instruction | `explaining` | `focused` | `demonstrate_idea` | Camera gaze, `speaking=true`, `mouthShape="aa"`, `mouthOpen=0.45` |
| 8 | `simulation_started` | instruction | `explaining` | `excited` | `point_right` | Simulation gaze `(+0.55, +0.45)`, `headTurnX=+0.48`, `headTurnY=+0.24` |
| 9 | `concept_understood` | milestone | `encouraging` | `realization` | `present_object` | Camera gaze, proud apple presentation, `smile=0.82` |
| 10 | `difficult_problem_solved` | milestone | `celebrating` | `excited` | `fist_pump` | `celebrate: true`, `energy=0.95`, `smile=0.96` |
| 11 | `lesson_completed` | milestone | `celebrating` | `proud` | `wave` | `celebrate: true`, farewell wave, `smile=0.92` |

### 4.2 Five Simultaneous Multi-Layer Composition Demos
Designed specifically to prove zero-collision parallel execution across Rive layers:
1. **`speaking_pointing_right`**: `BaseBody` + `HeadPerspective` + `EyeGaze` + `Emotion` + `SpeechViseme` + `Gesture` (`explaining` + `encouraging` + `point_right` + `speaking`).
2. **`thinking_blinking`**: `thinking` + `hand_on_chin` + upward gaze + dual pulsed `blink: true` triggers (`0ms` & `650ms`).
3. **`listening_nodding`**: `listening` + `relaxed` + rhythmic 4-beat `headTurnY` nod pulse (`280ms / 560ms / 840ms`).
4. **`explaining_looking_up`**: `explaining` + `curious` + `point_up` + high upward pitch (`headTurnY=+0.68`) & gaze (`lookY=+0.82`) + `speaking`.
5. **`smiling_approving_gesture`**: `encouraging` + `happy` + `thumbs_up` + `smileIntensity=0.92`.

---

## 5. Speech & Viseme Synchronization Architecture (Honest Distinction)

`SpeechVisemeScheduler` in [`speechSync.ts`](file:///Users/apple/Downloads/VidyaSpark-Character/playground/src/character-controller/speechSync.ts) cleanly separates **two explicitly tagged modes** (`SpeechSyncMode`):

| Aspect | Mode 1: Real Audio-Clock-Synced Lip-Sync (`"audio-synced"`) | Mode 2: Simulated Speech Approximation (`"simulated-approximation"`) |
|---|---|---|
| **Clock Source** | External `AudioClockSource` (`createHtmlAudioClock(HTMLAudioElement)` or `createAudioContextClock(AudioContext, startSec, durSec)`) locked to real TTS audio playback time. | Internal `performance.now()` monotonic wall clock (no audio playback). |
| **Viseme Source** | Phoneme-aligned timestamped `VisemeKeyframe[]` (`{ timeMs, viseme, mouthOpen }`) produced by a real TTS/ASR service (AWS Polly Speech Marks, Azure Viseme IDs, ElevenLabs alignment, WhisperX). | `createSimulatedSpeechTimeline(text)` — deterministic English grapheme heuristic mapping letter digraphs (`th`, `oo`, `ee`, `sh`, `m/b/p`, `f/v`, vowels) to approximate durations (`65–120ms`). |
| **Interpolation** | Deterministic `evaluateTimelineAt(timeline, timeMs)` linearly interpolates `mouthOpen` between consecutive keyframes while switching discrete `MouthShape` (`12` visemes) and applying `0.55×` aperture damping under `reducedMotion`. | Same `evaluateTimelineAt` evaluator, explicitly tagged `mode: "simulated-approximation"` in UI and state payloads. |
| **Production Status** | **Architecture ready & unit-tested**; requires connecting VidyaSpark's backend TTS audio + phoneme-timestamp stream in production. | **Active in Playground** for offline interactive testing — explicitly labeled *"Simulated Speech Approximation (not real audio lip-sync)"* so reviewers never confuse it with real audio-aligned speech. |

---

## 6. Rive WebGL2 Runtime Adapter (`RiveCharacterAdapter.ts`)

- **Engine:** `@rive-app/webgl2@2.61.0` (`autoBind: true`, `useOffscreenRenderer: true`, local WASM `/wasm/rive.wasm`, cached `.riv` `ArrayBuffer` fetch for instant multi-character spawning).
- **Direct ViewModel Mapping:** Binds all 19 flat properties on `CharacterViewModel` (`4` enums, `10` numbers, `2` booleans, `3` triggers) and reports live `boundProperties` / `missingProperties` + `loadTimeMs` + `assetBytes` in `CharacterRuntimeMetadata`.
- **Mobile & Lifecycle Hygiene:** Auto-resizes drawing surface via `ResizeObserver`, auto-pauses when `document.hidden` (`tab-hidden`) or scrolled off-screen (`IntersectionObserver`, threshold `0.05`), and calls `rive.cleanup()` on `dispose()`.
