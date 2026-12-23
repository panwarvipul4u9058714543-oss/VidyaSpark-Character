import { describe, expect, it } from 'vitest';
import {
  ACTIVITIES,
  EMOTIONS,
  GESTURES,
  MOUTH_SHAPES,
  applyCommandToState,
  createDefaultCharacterState,
  serializeProtocolJSON,
  validateCharacterCommand,
} from '../protocol';

describe('Character Behavior Protocol', () => {
  it('defines the exact required enum cardinalities', () => {
    expect(ACTIVITIES).toHaveLength(9);
    expect(EMOTIONS).toHaveLength(15);
    expect(GESTURES).toHaveLength(15);
    expect(MOUTH_SHAPES).toHaveLength(12);
  });

  it('validates a complete high-level JSON command with zero warnings', () => {
    const res = validateCharacterCommand({
      character: 'newton',
      activity: 'explaining',
      emotion: 'curious',
      gesture: 'point_right',
      gaze: { target: 'simulation', x: 0.4, y: 0.6 },
      headTurnX: 0.35,
      headTurnY: 0.2,
      headTilt: -0.15,
      bodyLean: 0.25,
      energy: 0.8,
      eyeOpen: 0.95,
      smileIntensity: 0.45,
      reducedMotion: false,
      speech: {
        active: true,
        mode: 'audio-synced',
        viseme: 'aa',
        mouthOpen: 0.55,
      },
      blink: true,
    });

    expect(res.valid).toBe(true);
    expect(res.warnings).toHaveLength(0);
    expect(res.command).toMatchObject({
      character: 'newton',
      activity: 'explaining',
      emotion: 'curious',
      gesture: 'point_right',
      lookX: 0.4,
      lookY: 0.6,
      headTurnX: 0.35,
      headTurnY: 0.2,
      headTilt: -0.15,
      bodyLean: 0.25,
      energy: 0.8,
      eyeOpen: 0.95,
      smileIntensity: 0.45,
      speaking: true,
      mouthShape: 'aa',
      mouthOpen: 0.55,
      blink: true,
    });
  });

  it('maps semantic gaze.target when explicit coordinates are omitted', () => {
    const res = validateCharacterCommand({
      gaze: { target: 'simulation' },
    });
    expect(res.valid).toBe(true);
    expect(res.warnings).toHaveLength(0);
    expect(res.command.lookX).toBe(0.35);
    expect(res.command.lookY).toBe(0.65);
  });

  it('strictly clamps out-of-range numeric parameters and emits warnings', () => {
    const res = validateCharacterCommand({
      lookX: 5.5,
      lookY: -99,
      headTurnX: 1.8,
      headTurnY: -2.4,
      headTilt: 4,
      bodyLean: -3,
      energy: 2.5,
      eyeOpen: -0.4,
      mouthOpen: 1.7,
      smileIntensity: -1,
    });

    expect(res.valid).toBe(true);
    expect(res.command).toMatchObject({
      lookX: 1,
      lookY: -1,
      headTurnX: 1,
      headTurnY: -1,
      headTilt: 1,
      bodyLean: -1,
      energy: 1,
      eyeOpen: 0,
      mouthOpen: 1,
      smileIntensity: 0,
    });
    expect(res.warnings).toHaveLength(10);
  });

  it('safely falls back on unknown enums, NaN numbers, and wrong types without throwing', () => {
    const base = createDefaultCharacterState();
    const res = validateCharacterCommand(
      {
        activity: 'teleporting',
        emotion: 'furious',
        gesture: 'backflip',
        mouthShape: 'roar',
        lookX: Number.NaN,
        energy: 'super-high',
        speaking: 'yes',
      },
      base
    );

    expect(res.valid).toBe(true);
    expect(res.command.activity).toBe('idle');
    expect(res.command.emotion).toBe('neutral');
    expect(res.command.gesture).toBe('none');
    expect(res.command.mouthShape).toBe('neutral');
    expect(res.command.lookX).toBe(0);
    expect(res.command.energy).toBe(0.5);
    expect(res.command.speaking).toBe(false);
    expect(res.warnings.length).toBeGreaterThanOrEqual(7);
  });

  it('normalizes casing and hyphens in enums with an advisory warning', () => {
    const res = validateCharacterCommand({
      emotion: 'Gentle-Correction',
      gesture: 'Point Right',
    });
    expect(res.valid).toBe(true);
    expect(res.command.emotion).toBe('gentle_correction');
    expect(res.command.gesture).toBe('point_right');
    expect(res.warnings).toHaveLength(2);
  });

  it('rejects non-object root payloads safely', () => {
    const res = validateCharacterCommand('not-an-object');
    expect(res.valid).toBe(false);
    expect(res.warnings).toHaveLength(1);
  });

  it('applies partial updates and handles reset while preserving reducedMotion', () => {
    let state = createDefaultCharacterState();
    state = applyCommandToState(state, {
      activity: 'celebrating',
      emotion: 'excited',
      gesture: 'fist_pump',
      headTurnX: 0.7,
      reducedMotion: true,
    });
    expect(state.activity).toBe('celebrating');
    expect(state.reducedMotion).toBe(true);

    const resetState = applyCommandToState(state, { reset: true });
    expect(resetState.activity).toBe('idle');
    expect(resetState.emotion).toBe('neutral');
    expect(resetState.gesture).toBe('none');
    expect(resetState.headTurnX).toBe(0);
    expect(resetState.reducedMotion).toBe(true);

    const json = serializeProtocolJSON(resetState);
    expect(json.character).toBe('newton');
    expect(json.gaze.target).toBe('camera');
    expect(json.speech.active).toBe(false);
  });
});
