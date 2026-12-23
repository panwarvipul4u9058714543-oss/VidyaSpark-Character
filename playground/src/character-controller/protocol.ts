/**
 * VidyaSpark Technology-Independent Character Behavior Protocol
 *
 * This module defines the canonical, renderer-agnostic control contract
 * between educational AI tutoring logic and any 2.5D/3D character runtime
 * (Rive, Spine, Live2D, Three.js, etc.).
 */

export const ACTIVITIES = [
  'idle',
  'listening',
  'thinking',
  'speaking',
  'explaining',
  'encouraging',
  'celebrating',
  'entering',
  'exiting',
] as const;

export type Activity = (typeof ACTIVITIES)[number];

export const EMOTIONS = [
  'neutral',
  'happy',
  'curious',
  'thinking',
  'confused',
  'surprised',
  'concerned',
  'excited',
  'realization',
  'encouraging',
  'proud',
  'focused',
  'listening',
  'skeptical',
  'gentle_correction',
] as const;

export type Emotion = (typeof EMOTIONS)[number];

export const GESTURES = [
  'none',
  'relaxed',
  'wave',
  'point_left',
  'point_right',
  'point_up',
  'point_down',
  'open_palm',
  'thumbs_up',
  'hand_on_chin',
  'shrug',
  'fist_pump',
  'present_object',
  'demonstrate_idea',
  'encourage',
] as const;

export type Gesture = (typeof GESTURES)[number];

export const MOUTH_SHAPES = [
  'neutral',
  'mbp',
  'aa',
  'ee',
  'oo',
  'uu',
  'fv',
  'l',
  'th',
  'sz',
  'smile',
  'speak_slight',
] as const;

export type MouthShape = (typeof MOUTH_SHAPES)[number];

export const GAZE_TARGETS = [
  'camera',
  'user',
  'left',
  'right',
  'up',
  'down',
  'simulation',
  'board',
  'custom',
] as const;

export type GazeTarget = (typeof GAZE_TARGETS)[number];

export const GAZE_TARGET_COORDS: Record<Exclude<GazeTarget, 'custom'>, { x: number; y: number }> = {
  camera: { x: 0, y: 0 },
  user: { x: 0, y: 0 },
  left: { x: -0.75, y: 0 },
  right: { x: 0.75, y: 0 },
  up: { x: 0, y: 0.75 },
  down: { x: 0, y: -0.75 },
  simulation: { x: 0.35, y: 0.65 },
  board: { x: -0.45, y: 0.35 },
};

export interface NumericRangeSpec {
  min: number;
  max: number;
  defaultValue: number;
  label: string;
}

export const NUMERIC_RANGES = {
  lookX: { min: -1, max: 1, defaultValue: 0, label: 'Eye Gaze X' },
  lookY: { min: -1, max: 1, defaultValue: 0, label: 'Eye Gaze Y' },
  headTurnX: { min: -1, max: 1, defaultValue: 0, label: 'Head Turn X (Yaw)' },
  headTurnY: { min: -1, max: 1, defaultValue: 0, label: 'Head Turn Y (Pitch)' },
  headTilt: { min: -1, max: 1, defaultValue: 0, label: 'Head Tilt (Roll)' },
  bodyLean: { min: -1, max: 1, defaultValue: 0, label: 'Body Lean' },
  energy: { min: 0, max: 1, defaultValue: 0.5, label: 'Energy' },
  eyeOpen: { min: 0, max: 1, defaultValue: 1, label: 'Eye Openness' },
  mouthOpen: { min: 0, max: 1, defaultValue: 0, label: 'Mouth Openness' },
  smileIntensity: { min: 0, max: 1, defaultValue: 0, label: 'Smile Intensity' },
} as const satisfies Record<string, NumericRangeSpec>;

export type NumericParamKey = keyof typeof NUMERIC_RANGES;

/**
 * Full normalized state of the interactive character at any moment.
 */
export interface CharacterState {
  character: string;
  activity: Activity;
  emotion: Emotion;
  gesture: Gesture;
  lookX: number;
  lookY: number;
  headTurnX: number;
  headTurnY: number;
  headTilt: number;
  bodyLean: number;
  energy: number;
  eyeOpen: number;
  mouthShape: MouthShape;
  mouthOpen: number;
  smileIntensity: number;
  speaking: boolean;
  reducedMotion: boolean;
}

/**
 * High-level nested gaze payload supported by the JSON Behavior Protocol.
 */
export interface GazeSpec {
  target?: GazeTarget;
  x?: number;
  y?: number;
}

/**
 * High-level speech payload supported by the JSON Behavior Protocol.
 */
export interface SpeechSpec {
  active?: boolean;
  mode?: 'audio-synced' | 'simulated-approximation' | 'manual';
  text?: string;
  viseme?: MouthShape;
  mouthOpen?: number;
}

/**
 * Technology-independent command accepted by the Character Controller.
 * Supports both flat parameters and nested high-level protocol blocks (`gaze`, `speech`).
 */
export interface CharacterCommand {
  character?: string;
  activity?: Activity;
  emotion?: Emotion;
  gesture?: Gesture;
  lookX?: number;
  lookY?: number;
  headTurnX?: number;
  headTurnY?: number;
  headTilt?: number;
  bodyLean?: number;
  energy?: number;
  eyeOpen?: number;
  mouthShape?: MouthShape;
  mouthOpen?: number;
  smileIntensity?: number;
  speaking?: boolean;
  reducedMotion?: boolean;
  /** One-shot triggers */
  celebrate?: boolean;
  blink?: boolean;
  reset?: boolean;
  /** Optional high-level nested protocol fields */
  gaze?: GazeSpec;
  speech?: SpeechSpec;
}

/**
 * Canonical high-level JSON representation for inspection, logging, and AI tutor integration.
 */
export interface CharacterProtocolJSON {
  character: string;
  activity: Activity;
  emotion: Emotion;
  gesture: Gesture;
  gaze: {
    target: GazeTarget;
    x: number;
    y: number;
  };
  headTurnX: number;
  headTurnY: number;
  headTilt: number;
  bodyLean: number;
  energy: number;
  eyeOpen: number;
  smileIntensity: number;
  reducedMotion: boolean;
  speech: {
    active: boolean;
    viseme: MouthShape;
    mouthOpen: number;
  };
}

/**
 * Flat, strictly validated command ready for runtime adapters.
 */
export interface NormalizedCharacterCommand {
  character?: string;
  activity?: Activity;
  emotion?: Emotion;
  gesture?: Gesture;
  lookX?: number;
  lookY?: number;
  headTurnX?: number;
  headTurnY?: number;
  headTilt?: number;
  bodyLean?: number;
  energy?: number;
  eyeOpen?: number;
  mouthShape?: MouthShape;
  mouthOpen?: number;
  smileIntensity?: number;
  speaking?: boolean;
  reducedMotion?: boolean;
  celebrate?: boolean;
  blink?: boolean;
  reset?: boolean;
  speechText?: string;
  speechMode?: 'audio-synced' | 'simulated-approximation' | 'manual';
}

export interface ProtocolWarning {
  field: string;
  received: unknown;
  fallback: unknown;
  reason: string;
}

export interface ValidationResult {
  valid: boolean;
  command: NormalizedCharacterCommand;
  warnings: ProtocolWarning[];
}

export const DEFAULT_CHARACTER_ID = 'newton';

export const DEFAULT_CHARACTER_STATE: Readonly<CharacterState> = Object.freeze({
  character: DEFAULT_CHARACTER_ID,
  activity: 'idle',
  emotion: 'neutral',
  gesture: 'none',
  lookX: 0,
  lookY: 0,
  headTurnX: 0,
  headTurnY: 0,
  headTilt: 0,
  bodyLean: 0,
  energy: 0.5,
  eyeOpen: 1,
  mouthShape: 'neutral',
  mouthOpen: 0,
  smileIntensity: 0,
  speaking: false,
  reducedMotion: false,
});

export function createDefaultCharacterState(character = DEFAULT_CHARACTER_ID): CharacterState {
  return {
    ...DEFAULT_CHARACTER_STATE,
    character,
  };
}

export function clampNumber(value: number, min: number, max: number): number {
  if (!Number.isFinite(value)) return min;
  return Math.min(max, Math.max(min, value));
}

function roundTo(value: number, decimals = 3): number {
  const factor = 10 ** decimals;
  return Math.round(value * factor) / factor;
}

function validateEnum<T extends string>(
  raw: unknown,
  allowed: readonly T[],
  field: string,
  fallback: T,
  warnings: ProtocolWarning[]
): T {
  if (typeof raw !== 'string') {
    warnings.push({
      field,
      received: raw,
      fallback,
      reason: `Expected string enum in [${allowed.join(', ')}]; using safe fallback "${fallback}".`,
    });
    return fallback;
  }

  const normalized = raw.trim().toLowerCase().replace(/[\s-]+/g, '_');
  if ((allowed as readonly string[]).includes(normalized)) {
    if (normalized !== raw) {
      warnings.push({
        field,
        received: raw,
        fallback: normalized,
        reason: `Normalized "${raw}" to canonical enum value "${normalized}".`,
      });
    }
    return normalized as T;
  }

  warnings.push({
    field,
    received: raw,
    fallback,
    reason: `Unknown ${field} value "${raw}"; safely falling back to "${fallback}".`,
  });
  return fallback;
}

function validateNumeric(
  raw: unknown,
  key: NumericParamKey,
  fallback: number,
  warnings: ProtocolWarning[]
): number {
  const spec = NUMERIC_RANGES[key];
  if (typeof raw !== 'number' || !Number.isFinite(raw)) {
    warnings.push({
      field: key,
      received: raw,
      fallback,
      reason: `Expected finite number in [${spec.min}, ${spec.max}]; using safe fallback ${fallback}.`,
    });
    return fallback;
  }

  if (raw < spec.min || raw > spec.max) {
    const clamped = clampNumber(raw, spec.min, spec.max);
    warnings.push({
      field: key,
      received: raw,
      fallback: clamped,
      reason: `Value ${raw} out of range [${spec.min}, ${spec.max}]; clamped to ${clamped}.`,
    });
    return clamped;
  }

  return raw;
}

function validateBoolean(
  raw: unknown,
  field: string,
  fallback: boolean,
  warnings: ProtocolWarning[]
): boolean {
  if (typeof raw !== 'boolean') {
    warnings.push({
      field,
      received: raw,
      fallback,
      reason: `Expected boolean for "${field}"; using safe fallback ${String(fallback)}.`,
    });
    return fallback;
  }
  return raw;
}

/**
 * Validates and normalizes any incoming JSON or object payload against
 * the VidyaSpark Character Behavior Protocol. Unknown or out-of-range
 * values never crash the character — they clamp or safely fall back and
 * record structured warnings.
 */
export function validateCharacterCommand(
  input: unknown,
  fallbackState: CharacterState = DEFAULT_CHARACTER_STATE
): ValidationResult {
  const warnings: ProtocolWarning[] = [];

  if (input === null || typeof input !== 'object' || Array.isArray(input)) {
    warnings.push({
      field: '$root',
      received: input,
      fallback: {},
      reason: 'Command payload must be a plain JSON object.',
    });
    return { valid: false, command: {}, warnings };
  }

  const raw = input as Record<string, unknown>;
  const command: NormalizedCharacterCommand = {};

  if (raw.character !== undefined) {
    if (typeof raw.character === 'string' && raw.character.trim().length > 0) {
      command.character = raw.character.trim();
    } else {
      warnings.push({
        field: 'character',
        received: raw.character,
        fallback: fallbackState.character,
        reason: 'Expected non-empty character identifier string.',
      });
      command.character = fallbackState.character;
    }
  }

  if (raw.activity !== undefined) {
    command.activity = validateEnum(raw.activity, ACTIVITIES, 'activity', fallbackState.activity, warnings);
  }

  if (raw.emotion !== undefined) {
    command.emotion = validateEnum(raw.emotion, EMOTIONS, 'emotion', fallbackState.emotion, warnings);
  }

  if (raw.gesture !== undefined) {
    command.gesture = validateEnum(raw.gesture, GESTURES, 'gesture', fallbackState.gesture, warnings);
  }

  if (raw.mouthShape !== undefined) {
    command.mouthShape = validateEnum(
      raw.mouthShape,
      MOUTH_SHAPES,
      'mouthShape',
      fallbackState.mouthShape,
      warnings
    );
  }

  // Nested high-level gaze block (explicit lookX/lookY below take precedence if both supplied)
  if (raw.gaze !== undefined) {
    if (raw.gaze !== null && typeof raw.gaze === 'object' && !Array.isArray(raw.gaze)) {
      const gaze = raw.gaze as Record<string, unknown>;
      if (gaze.target !== undefined) {
        const target = validateEnum(gaze.target, GAZE_TARGETS, 'gaze.target', 'camera', warnings);
        if (target !== 'custom') {
          command.lookX = GAZE_TARGET_COORDS[target].x;
          command.lookY = GAZE_TARGET_COORDS[target].y;
        }
      }
      if (gaze.x !== undefined) {
        command.lookX = validateNumeric(gaze.x, 'lookX', fallbackState.lookX, warnings);
      }
      if (gaze.y !== undefined) {
        command.lookY = validateNumeric(gaze.y, 'lookY', fallbackState.lookY, warnings);
      }
    } else {
      warnings.push({
        field: 'gaze',
        received: raw.gaze,
        fallback: { x: fallbackState.lookX, y: fallbackState.lookY },
        reason: 'Expected gaze object { target?, x?, y? }.',
      });
    }
  }

  // Nested high-level speech block
  if (raw.speech !== undefined) {
    if (raw.speech !== null && typeof raw.speech === 'object' && !Array.isArray(raw.speech)) {
      const speech = raw.speech as Record<string, unknown>;
      if (speech.active !== undefined) {
        command.speaking = validateBoolean(speech.active, 'speech.active', fallbackState.speaking, warnings);
      }
      if (speech.viseme !== undefined) {
        command.mouthShape = validateEnum(
          speech.viseme,
          MOUTH_SHAPES,
          'speech.viseme',
          fallbackState.mouthShape,
          warnings
        );
      }
      if (speech.mouthOpen !== undefined) {
        command.mouthOpen = validateNumeric(speech.mouthOpen, 'mouthOpen', fallbackState.mouthOpen, warnings);
      }
      if (speech.text !== undefined) {
        if (typeof speech.text === 'string') {
          command.speechText = speech.text;
        } else {
          warnings.push({
            field: 'speech.text',
            received: speech.text,
            fallback: '',
            reason: 'Expected string for speech.text.',
          });
        }
      }
      if (speech.mode !== undefined) {
        if (
          speech.mode === 'audio-synced' ||
          speech.mode === 'simulated-approximation' ||
          speech.mode === 'manual'
        ) {
          command.speechMode = speech.mode;
        } else {
          warnings.push({
            field: 'speech.mode',
            received: speech.mode,
            fallback: 'simulated-approximation',
            reason: 'Unknown speech.mode; defaulting to "simulated-approximation".',
          });
          command.speechMode = 'simulated-approximation';
        }
      }
    } else {
      warnings.push({
        field: 'speech',
        received: raw.speech,
        fallback: { active: fallbackState.speaking },
        reason: 'Expected speech object { active?, mode?, text?, viseme?, mouthOpen? }.',
      });
    }
  }

  // Flat numeric properties
  const numericKeys: NumericParamKey[] = [
    'lookX',
    'lookY',
    'headTurnX',
    'headTurnY',
    'headTilt',
    'bodyLean',
    'energy',
    'eyeOpen',
    'mouthOpen',
    'smileIntensity',
  ];

  for (const key of numericKeys) {
    if (raw[key] !== undefined) {
      command[key] = validateNumeric(raw[key], key, fallbackState[key], warnings);
    }
  }

  // Flat boolean properties & one-shot triggers
  if (raw.speaking !== undefined) {
    command.speaking = validateBoolean(raw.speaking, 'speaking', fallbackState.speaking, warnings);
  }
  if (raw.reducedMotion !== undefined) {
    command.reducedMotion = validateBoolean(
      raw.reducedMotion,
      'reducedMotion',
      fallbackState.reducedMotion,
      warnings
    );
  }
  if (raw.celebrate !== undefined) {
    command.celebrate = validateBoolean(raw.celebrate, 'celebrate', false, warnings);
  }
  if (raw.blink !== undefined) {
    command.blink = validateBoolean(raw.blink, 'blink', false, warnings);
  }
  if (raw.reset !== undefined) {
    command.reset = validateBoolean(raw.reset, 'reset', false, warnings);
  }

  return {
    valid: true,
    command,
    warnings,
  };
}

/**
 * Pure state reducer applying a validated command onto the current CharacterState.
 */
export function applyCommandToState(
  prevState: CharacterState,
  command: NormalizedCharacterCommand
): CharacterState {
  const base: CharacterState = command.reset
    ? {
        ...DEFAULT_CHARACTER_STATE,
        character: command.character ?? prevState.character,
        reducedMotion: command.reducedMotion ?? prevState.reducedMotion,
      }
    : { ...prevState };

  if (command.character !== undefined) base.character = command.character;
  if (command.activity !== undefined) base.activity = command.activity;
  if (command.emotion !== undefined) base.emotion = command.emotion;
  if (command.gesture !== undefined) base.gesture = command.gesture;
  if (command.lookX !== undefined) base.lookX = command.lookX;
  if (command.lookY !== undefined) base.lookY = command.lookY;
  if (command.headTurnX !== undefined) base.headTurnX = command.headTurnX;
  if (command.headTurnY !== undefined) base.headTurnY = command.headTurnY;
  if (command.headTilt !== undefined) base.headTilt = command.headTilt;
  if (command.bodyLean !== undefined) base.bodyLean = command.bodyLean;
  if (command.energy !== undefined) base.energy = command.energy;
  if (command.eyeOpen !== undefined) base.eyeOpen = command.eyeOpen;
  if (command.mouthShape !== undefined) base.mouthShape = command.mouthShape;
  if (command.mouthOpen !== undefined) base.mouthOpen = command.mouthOpen;
  if (command.smileIntensity !== undefined) base.smileIntensity = command.smileIntensity;
  if (command.speaking !== undefined) base.speaking = command.speaking;
  if (command.reducedMotion !== undefined) base.reducedMotion = command.reducedMotion;

  return base;
}

export function inferGazeTarget(lookX: number, lookY: number): GazeTarget {
  const eps = 0.08;
  for (const [target, coords] of Object.entries(GAZE_TARGET_COORDS) as Array<
    [Exclude<GazeTarget, 'custom'>, { x: number; y: number }]
  >) {
    if (target === 'user') continue;
    if (Math.abs(lookX - coords.x) <= eps && Math.abs(lookY - coords.y) <= eps) {
      return target;
    }
  }
  return 'custom';
}

export function serializeProtocolJSON(state: CharacterState): CharacterProtocolJSON {
  return {
    character: state.character,
    activity: state.activity,
    emotion: state.emotion,
    gesture: state.gesture,
    gaze: {
      target: inferGazeTarget(state.lookX, state.lookY),
      x: roundTo(state.lookX, 2),
      y: roundTo(state.lookY, 2),
    },
    headTurnX: roundTo(state.headTurnX, 2),
    headTurnY: roundTo(state.headTurnY, 2),
    headTilt: roundTo(state.headTilt, 2),
    bodyLean: roundTo(state.bodyLean, 2),
    energy: roundTo(state.energy, 2),
    eyeOpen: roundTo(state.eyeOpen, 2),
    smileIntensity: roundTo(state.smileIntensity, 2),
    reducedMotion: state.reducedMotion,
    speech: {
      active: state.speaking,
      viseme: state.mouthShape,
      mouthOpen: roundTo(state.mouthOpen, 2),
    },
  };
}

/**
 * Runtime-agnostic transition log entry emitted whenever a validated command is applied.
 */
export interface TransitionLogEntry {
  id: number;
  timestamp: string;
  source: string;
  summary: string;
  command: NormalizedCharacterCommand;
  warnings: ProtocolWarning[];
}

/**
 * Live runtime metadata reported by a concrete renderer adapter (e.g., Rive WebGL2).
 */
export interface CharacterRuntimeMetadata {
  engine: string;
  assetUrl: string;
  assetBytes: number | null;
  loadTimeMs: number | null;
  artboardName: string | null;
  stateMachineName: string | null;
  viewModelName: string | null;
  boundProperties: string[];
  missingProperties: string[];
  paused: boolean;
  pauseReason: string | null;
  status: 'idle' | 'loading' | 'ready' | 'error';
  lastError: string | null;
}

/**
 * Technology-independent runtime adapter contract.
 * Any character renderer (Rive, Spine, Three.js, etc.) implements this interface.
 */
export interface ICharacterRuntimeAdapter {
  applyCommand(command: CharacterCommand, source?: string): ValidationResult;
  getState(): CharacterState;
  getMetadata(): CharacterRuntimeMetadata;
  pause(reason?: string): void;
  resume(): void;
  dispose(): void;
}
