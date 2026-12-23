import { describe, expect, it, vi } from 'vitest';
import { MOUTH_SHAPES } from '../protocol';
import {
  SpeechVisemeScheduler,
  createSimulatedSpeechTimeline,
  evaluateTimelineAt,
  type AudioClockSource,
  type SpeechTimeline,
} from '../speechSync';

describe('Speech Viseme Sync Architecture', () => {
  const audioSyncedTimeline: SpeechTimeline = {
    id: 'tts-1',
    mode: 'audio-synced',
    durationMs: 400,
    keyframes: [
      { timeMs: 0, viseme: 'mbp', mouthOpen: 0.05 },
      { timeMs: 100, viseme: 'aa', mouthOpen: 0.85 },
      { timeMs: 250, viseme: 'oo', mouthOpen: 0.55 },
      { timeMs: 400, viseme: 'neutral', mouthOpen: 0 },
    ],
  };

  it('interpolates mouthOpen smoothly and selects discrete visemes deterministically', () => {
    const start = evaluateTimelineAt(audioSyncedTimeline, 0);
    expect(start.viseme).toBe('mbp');
    expect(start.mouthOpen).toBeCloseTo(0.05, 3);
    expect(start.speaking).toBe(true);
    expect(start.mode).toBe('audio-synced');

    const mid = evaluateTimelineAt(audioSyncedTimeline, 50);
    expect(mid.viseme).toBe('mbp');
    expect(mid.mouthOpen).toBeCloseTo(0.45, 3);

    const open = evaluateTimelineAt(audioSyncedTimeline, 175);
    expect(open.viseme).toBe('aa');
    expect(open.mouthOpen).toBeCloseTo(0.7, 3);

    const end = evaluateTimelineAt(audioSyncedTimeline, 400);
    expect(end.viseme).toBe('neutral');
    expect(end.mouthOpen).toBe(0);
    expect(end.speaking).toBe(false);
    expect(end.progress).toBe(1);
  });

  it('scales mouthOpen gently when reducedMotion is active', () => {
    const normal = evaluateTimelineAt(audioSyncedTimeline, 100);
    const reduced = evaluateTimelineAt(audioSyncedTimeline, 100, { reducedMotion: true });
    expect(reduced.mouthOpen).toBeLessThan(normal.mouthOpen);
    expect(reduced.mouthOpen).toBeCloseTo(normal.mouthOpen * 0.55, 3);
  });

  it('generates clearly labeled simulated speech approximations using valid visemes', () => {
    const timeline = createSimulatedSpeechTimeline('Force equals mass times acceleration!');
    expect(timeline.mode).toBe('simulated-approximation');
    expect(timeline.durationMs).toBeGreaterThan(500);
    expect(timeline.keyframes.length).toBeGreaterThan(10);

    for (const kf of timeline.keyframes) {
      expect(MOUTH_SHAPES).toContain(kf.viseme);
      expect(kf.mouthOpen).toBeGreaterThanOrEqual(0);
      expect(kf.mouthOpen).toBeLessThanOrEqual(1);
    }

    const last = timeline.keyframes[timeline.keyframes.length - 1];
    expect(last.viseme).toBe('neutral');
    expect(last.mouthOpen).toBe(0);
  });

  it('drives samples from an external AudioClockSource for future TTS audio sync', () => {
    let clockMs = 100;
    const mockClock: AudioClockSource = {
      getCurrentTimeMs: () => clockMs,
      isPlaying: () => clockMs < 400,
    };

    const samples: Array<{ viseme: string; mouthOpen: number; mode: string }> = [];
    const onComplete = vi.fn();

    const scheduler = new SpeechVisemeScheduler({
      onSample: (s) => samples.push({ viseme: s.viseme, mouthOpen: s.mouthOpen, mode: s.mode }),
      onComplete,
    });

    scheduler.start(audioSyncedTimeline, mockClock);
    expect(samples.length).toBeGreaterThanOrEqual(1);
    expect(samples[0]).toEqual({ viseme: 'aa', mouthOpen: 0.85, mode: 'audio-synced' });

    scheduler.stop(true);
    expect(scheduler.isRunning()).toBe(false);
    expect(samples[samples.length - 1].viseme).toBe('neutral');
    scheduler.dispose();
  });
});
