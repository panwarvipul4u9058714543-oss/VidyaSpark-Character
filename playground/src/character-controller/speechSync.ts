import { clampNumber, type MouthShape } from './protocol';

/**
 * Timestamped viseme keyframe compatible with TTS/ASR phoneme alignment
 * (e.g. AWS Polly Speech Marks, Azure Viseme IDs, ElevenLabs alignment, WhisperX).
 */
export interface VisemeKeyframe {
  /** Timestamp in milliseconds from start of utterance */
  timeMs: number;
  /** Target discrete viseme shape (one of the 12 canonical MouthShapes) */
  viseme: MouthShape;
  /** Normalized mouth opening aperture [0, 1] */
  mouthOpen: number;
}

export type SpeechSyncMode = 'audio-synced' | 'simulated-approximation';

export interface SpeechTimeline {
  id: string;
  mode: SpeechSyncMode;
  text?: string;
  durationMs: number;
  keyframes: VisemeKeyframe[];
}

export interface VisemeSample {
  viseme: MouthShape;
  mouthOpen: number;
  speaking: boolean;
  timeMs: number;
  progress: number;
  mode: SpeechSyncMode;
}

/**
 * External audio clock interface for true audio-synchronized lip-sync.
 */
export interface AudioClockSource {
  getCurrentTimeMs(): number;
  isPlaying(): boolean;
}

/**
 * Wraps a browser HTMLAudioElement so viseme evaluation locks to real audio playback time.
 */
export function createHtmlAudioClock(audio: HTMLAudioElement): AudioClockSource {
  return {
    getCurrentTimeMs: () => Math.max(0, audio.currentTime * 1000),
    isPlaying: () => !audio.paused && !audio.ended,
  };
}

/**
 * Wraps a Web Audio API AudioContext clock anchored at a given buffer start time.
 */
export function createAudioContextClock(
  context: AudioContext,
  startTimeSeconds: number,
  durationSeconds: number
): AudioClockSource {
  return {
    getCurrentTimeMs: () => Math.max(0, (context.currentTime - startTimeSeconds) * 1000),
    isPlaying: () => {
      const elapsed = context.currentTime - startTimeSeconds;
      return context.state === 'running' && elapsed >= 0 && elapsed <= durationSeconds;
    },
  };
}

/**
 * Pure, deterministic evaluator for a timestamped viseme timeline at `timeMs`.
 * Interpolates `mouthOpen` smoothly between consecutive keyframes while selecting
 * the active discrete `viseme` shape.
 */
export function evaluateTimelineAt(
  timeline: SpeechTimeline,
  timeMs: number,
  options: { reducedMotion?: boolean } = {}
): VisemeSample {
  const duration = Math.max(1, timeline.durationMs);
  const clampedTime = clampNumber(timeMs, 0, duration);
  const progress = clampedTime / duration;

  if (timeline.keyframes.length === 0 || timeMs < 0 || timeMs >= duration) {
    return {
      viseme: 'neutral',
      mouthOpen: 0,
      speaking: false,
      timeMs: clampedTime,
      progress: timeMs >= duration ? 1 : 0,
      mode: timeline.mode,
    };
  }

  const frames = timeline.keyframes;
  let prev = frames[0];
  let next = frames[frames.length - 1];

  for (let i = 0; i < frames.length; i += 1) {
    if (frames[i].timeMs <= clampedTime) {
      prev = frames[i];
      next = frames[Math.min(i + 1, frames.length - 1)];
    } else {
      next = frames[i];
      break;
    }
  }

  let mouthOpen = prev.mouthOpen;
  if (next.timeMs > prev.timeMs) {
    const t = clampNumber((clampedTime - prev.timeMs) / (next.timeMs - prev.timeMs), 0, 1);
    mouthOpen = prev.mouthOpen + (next.mouthOpen - prev.mouthOpen) * t;
  }

  if (options.reducedMotion) {
    mouthOpen *= 0.55;
  }

  return {
    viseme: prev.viseme,
    mouthOpen: clampNumber(mouthOpen, 0, 1),
    speaking: true,
    timeMs: clampedTime,
    progress,
    mode: timeline.mode,
  };
}

interface GraphemeRule {
  pattern: string;
  viseme: MouthShape;
  mouthOpen: number;
  durationMs: number;
}

const APPROX_GRAPHEME_RULES: GraphemeRule[] = [
  { pattern: 'th', viseme: 'th', mouthOpen: 0.34, durationMs: 95 },
  { pattern: 'oo', viseme: 'uu', mouthOpen: 0.38, durationMs: 120 },
  { pattern: 'ee', viseme: 'ee', mouthOpen: 0.44, durationMs: 115 },
  { pattern: 'ea', viseme: 'ee', mouthOpen: 0.42, durationMs: 110 },
  { pattern: 'ou', viseme: 'oo', mouthOpen: 0.56, durationMs: 120 },
  { pattern: 'sh', viseme: 'sz', mouthOpen: 0.24, durationMs: 95 },
  { pattern: 'ch', viseme: 'sz', mouthOpen: 0.26, durationMs: 95 },
  { pattern: 'ph', viseme: 'fv', mouthOpen: 0.22, durationMs: 90 },
  { pattern: 'm', viseme: 'mbp', mouthOpen: 0.04, durationMs: 85 },
  { pattern: 'b', viseme: 'mbp', mouthOpen: 0.05, durationMs: 80 },
  { pattern: 'p', viseme: 'mbp', mouthOpen: 0.05, durationMs: 80 },
  { pattern: 'f', viseme: 'fv', mouthOpen: 0.22, durationMs: 85 },
  { pattern: 'v', viseme: 'fv', mouthOpen: 0.24, durationMs: 85 },
  { pattern: 'l', viseme: 'l', mouthOpen: 0.36, durationMs: 85 },
  { pattern: 's', viseme: 'sz', mouthOpen: 0.22, durationMs: 85 },
  { pattern: 'z', viseme: 'sz', mouthOpen: 0.24, durationMs: 85 },
  { pattern: 'a', viseme: 'aa', mouthOpen: 0.78, durationMs: 115 },
  { pattern: 'e', viseme: 'ee', mouthOpen: 0.48, durationMs: 100 },
  { pattern: 'i', viseme: 'ee', mouthOpen: 0.42, durationMs: 95 },
  { pattern: 'o', viseme: 'oo', mouthOpen: 0.64, durationMs: 115 },
  { pattern: 'u', viseme: 'uu', mouthOpen: 0.42, durationMs: 105 },
  { pattern: 'w', viseme: 'uu', mouthOpen: 0.32, durationMs: 85 },
  { pattern: 'r', viseme: 'speak_slight', mouthOpen: 0.32, durationMs: 80 },
  { pattern: 'y', viseme: 'ee', mouthOpen: 0.34, durationMs: 85 },
];

/**
 * SIMULATED SPEECH APPROXIMATION (Interactive Testing Only).
 *
 * Generates an approximate viseme timeline from plain English text when no real
 * TTS audio + phoneme alignment timestamps are attached. Clearly tagged with
 * `mode: 'simulated-approximation'` so downstream UI and telemetry never confuse
 * this with true audio-clock-synced lip-sync.
 */
export function createSimulatedSpeechTimeline(
  text: string,
  options: { id?: string; speedMultiplier?: number } = {}
): SpeechTimeline {
  const speed = clampNumber(options.speedMultiplier ?? 1, 0.5, 2.0);
  const cleaned = text.trim().toLowerCase();
  const keyframes: VisemeKeyframe[] = [];
  let cursorMs = 0;

  let i = 0;
  while (i < cleaned.length) {
    const ch = cleaned[i];

    if (ch === '.' || ch === '!' || ch === '?') {
      keyframes.push({ timeMs: cursorMs, viseme: 'neutral', mouthOpen: 0 });
      cursorMs += Math.round(220 / speed);
      i += 1;
      continue;
    }

    if (ch === ',' || ch === ';' || ch === '—' || ch === '-') {
      keyframes.push({ timeMs: cursorMs, viseme: 'speak_slight', mouthOpen: 0.08 });
      cursorMs += Math.round(130 / speed);
      i += 1;
      continue;
    }

    if (/\s/.test(ch)) {
      keyframes.push({ timeMs: cursorMs, viseme: 'speak_slight', mouthOpen: 0.06 });
      cursorMs += Math.round(65 / speed);
      i += 1;
      continue;
    }

    let matched: GraphemeRule | undefined;
    for (const rule of APPROX_GRAPHEME_RULES) {
      if (cleaned.startsWith(rule.pattern, i)) {
        matched = rule;
        break;
      }
    }

    if (matched) {
      keyframes.push({
        timeMs: cursorMs,
        viseme: matched.viseme,
        mouthOpen: matched.mouthOpen,
      });
      cursorMs += Math.round(matched.durationMs / speed);
      i += matched.pattern.length;
    } else if (/[a-z]/.test(ch)) {
      keyframes.push({
        timeMs: cursorMs,
        viseme: 'speak_slight',
        mouthOpen: 0.28,
      });
      cursorMs += Math.round(75 / speed);
      i += 1;
    } else {
      i += 1;
    }
  }

  keyframes.push({
    timeMs: cursorMs,
    viseme: 'neutral',
    mouthOpen: 0,
  });

  return {
    id: options.id ?? `sim-${Date.now()}`,
    mode: 'simulated-approximation',
    text,
    durationMs: Math.max(120, cursorMs + 80),
    keyframes,
  };
}

export const SAMPLE_SPEECH_SCRIPTS: Array<{ id: string; label: string; text: string }> = [
  {
    id: 'gravity',
    label: 'Gravity & Apple',
    text: 'Every object attracts every other object with a force proportional to their masses.',
  },
  {
    id: 'fma',
    label: 'Second Law (F = ma)',
    text: 'Force equals mass times acceleration! Double the force, and acceleration doubles too.',
  },
  {
    id: 'encouragement',
    label: 'Encouraging Feedback',
    text: 'Splendid thinking! Let us test your hypothesis in the physics simulation together.',
  },
];

export interface SpeechSchedulerCallbacks {
  onSample: (sample: VisemeSample) => void;
  onComplete?: (timeline: SpeechTimeline) => void;
}

/**
 * Drives real-time viseme updates from either:
 * 1. An external `AudioClockSource` (`HTMLAudioElement` or `AudioContext`) for true audio-synced lip-sync, OR
 * 2. An internal monotonic clock for clearly labeled Simulated Speech Approximation testing.
 */
export class SpeechVisemeScheduler {
  private timeline: SpeechTimeline | null = null;
  private audioClock: AudioClockSource | null = null;
  private rafId: number | null = null;
  private startPerfMs = 0;
  private pausedAtMs = 0;
  private running = false;
  private reducedMotion = false;
  private callbacks: SpeechSchedulerCallbacks;

  constructor(callbacks: SpeechSchedulerCallbacks) {
    this.callbacks = callbacks;
  }

  setReducedMotion(reduced: boolean): void {
    this.reducedMotion = reduced;
  }

  isRunning(): boolean {
    return this.running;
  }

  getActiveTimeline(): SpeechTimeline | null {
    return this.timeline;
  }

  /**
   * Starts playback of a timestamped viseme timeline.
   * Pass `audioClock` for true audio-clock-synchronized speech; omit it for simulated approximation playback.
   */
  start(timeline: SpeechTimeline, audioClock?: AudioClockSource): void {
    this.stop(false);
    this.timeline = timeline;
    this.audioClock = audioClock ?? null;
    this.running = true;
    this.pausedAtMs = 0;
    this.startPerfMs = typeof performance !== 'undefined' ? performance.now() : Date.now();
    this.tick();
  }

  /**
   * Convenience helper to run the clearly-labeled Simulated Speech Approximation driver on sample text.
   */
  startSimulatedApproximation(text: string, speedMultiplier = 1): SpeechTimeline {
    const timeline = createSimulatedSpeechTimeline(text, { speedMultiplier });
    this.start(timeline);
    return timeline;
  }

  pause(): void {
    if (!this.running) return;
    this.pausedAtMs = this.readCurrentTimeMs();
    this.running = false;
    this.cancelRaf();
  }

  resume(): void {
    if (this.running || !this.timeline) return;
    const now = typeof performance !== 'undefined' ? performance.now() : Date.now();
    this.startPerfMs = now - this.pausedAtMs;
    this.running = true;
    this.tick();
  }

  stop(emitNeutral = true): void {
    const prevMode = this.timeline?.mode ?? 'simulated-approximation';
    this.running = false;
    this.cancelRaf();
    this.timeline = null;
    this.audioClock = null;
    this.pausedAtMs = 0;
    if (emitNeutral) {
      this.callbacks.onSample({
        viseme: 'neutral',
        mouthOpen: 0,
        speaking: false,
        timeMs: 0,
        progress: 0,
        mode: prevMode,
      });
    }
  }

  dispose(): void {
    this.stop(false);
  }

  private readCurrentTimeMs(): number {
    if (this.audioClock) {
      return this.audioClock.getCurrentTimeMs();
    }
    const now = typeof performance !== 'undefined' ? performance.now() : Date.now();
    return Math.max(0, now - this.startPerfMs);
  }

  private tick = (): void => {
    if (!this.running || !this.timeline) return;

    const currentMs = this.readCurrentTimeMs();
    const sample = evaluateTimelineAt(this.timeline, currentMs, {
      reducedMotion: this.reducedMotion,
    });
    this.callbacks.onSample(sample);

    if (currentMs >= this.timeline.durationMs || (this.audioClock && !this.audioClock.isPlaying() && currentMs > 0)) {
      const finished = this.timeline;
      this.running = false;
      this.cancelRaf();
      this.timeline = null;
      this.audioClock = null;
      this.callbacks.onSample({
        viseme: 'neutral',
        mouthOpen: 0,
        speaking: false,
        timeMs: finished.durationMs,
        progress: 1,
        mode: finished.mode,
      });
      this.callbacks.onComplete?.(finished);
      return;
    }

    if (typeof requestAnimationFrame !== 'undefined') {
      this.rafId = requestAnimationFrame(this.tick);
    }
  };

  private cancelRaf(): void {
    if (this.rafId !== null && typeof cancelAnimationFrame !== 'undefined') {
      cancelAnimationFrame(this.rafId);
      this.rafId = null;
    }
  }
}
