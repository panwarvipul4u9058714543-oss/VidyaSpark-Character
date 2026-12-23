import { describe, expect, it, vi } from 'vitest';
import {
  ALL_CONTRACT_PROPERTIES,
  RIVE_VIEWMODEL_CONTRACT,
  RiveCharacterAdapter,
  type RiveInstanceLike,
  type ViewModelInstanceLike,
} from '../RiveCharacterAdapter';

function createMockViewModel(omitKeys: string[] = []) {
  const enums = new Map<string, { value: string }>();
  const numbers = new Map<string, { value: number }>();
  const booleans = new Map<string, { value: boolean }>();
  const triggers = new Map<string, { count: number; trigger: () => void }>();

  for (const name of RIVE_VIEWMODEL_CONTRACT.enums) {
    if (!omitKeys.includes(name)) enums.set(name, { value: 'neutral' });
  }
  for (const name of RIVE_VIEWMODEL_CONTRACT.numbers) {
    if (!omitKeys.includes(name)) numbers.set(name, { value: 0 });
  }
  for (const name of RIVE_VIEWMODEL_CONTRACT.booleans) {
    if (!omitKeys.includes(name)) booleans.set(name, { value: false });
  }
  for (const name of RIVE_VIEWMODEL_CONTRACT.triggers) {
    if (!omitKeys.includes(name)) {
      const rec = {
        count: 0,
        trigger: () => {
          rec.count += 1;
        },
      };
      triggers.set(name, rec);
    }
  }

  const vmi: ViewModelInstanceLike = {
    name: 'Default',
    enum: (path) => enums.get(path) ?? null,
    number: (path) => numbers.get(path) ?? null,
    boolean: (path) => booleans.get(path) ?? null,
    trigger: (path) => triggers.get(path) ?? null,
  };

  return { vmi, enums, numbers, booleans, triggers };
}

describe('RiveCharacterAdapter', () => {
  it('binds all 19 CharacterViewModel properties and writes validated commands', async () => {
    const mock = createMockViewModel();
    const resizeSpy = vi.fn();
    const playSpy = vi.fn();
    const pauseSpy = vi.fn();
    const cleanupSpy = vi.fn();

    const canvas = document.createElement('canvas');
    const adapter = new RiveCharacterAdapter({
      canvas,
      fetchAsset: async () => new ArrayBuffer(2048),
      createRiveInstance: (params) => {
        const inst: RiveInstanceLike = {
          viewModelInstance: mock.vmi,
          stateMachineNames: ['CharacterController'],
          resizeDrawingSurfaceToCanvas: resizeSpy,
          play: playSpy,
          pause: pauseSpy,
          cleanup: cleanupSpy,
        };
        queueMicrotask(() => params.onLoad());
        return inst;
      },
    });

    await adapter.initialize();

    const meta = adapter.getMetadata();
    expect(meta.status).toBe('ready');
    expect(meta.assetBytes).toBe(2048);
    expect(meta.boundProperties).toHaveLength(ALL_CONTRACT_PROPERTIES.length);
    expect(meta.missingProperties).toHaveLength(0);
    expect(resizeSpy).toHaveBeenCalledTimes(1);

    // Apply multi-layer simultaneous command
    adapter.applyCommand(
      {
        activity: 'explaining',
        emotion: 'curious',
        gesture: 'point_right',
        mouthShape: 'aa',
        lookX: 0.6,
        lookY: 0.4,
        headTurnX: 0.5,
        headTurnY: 0.3,
        headTilt: -0.2,
        bodyLean: 0.25,
        energy: 0.85,
        eyeOpen: 0.9,
        mouthOpen: 0.6,
        smileIntensity: 0.5,
        speaking: true,
        blink: true,
        celebrate: true,
      },
      'test:multi'
    );

    expect(mock.enums.get('activity')?.value).toBe('explaining');
    expect(mock.enums.get('emotion')?.value).toBe('curious');
    expect(mock.enums.get('gesture')?.value).toBe('point_right');
    expect(mock.enums.get('mouthShape')?.value).toBe('aa');
    expect(mock.numbers.get('lookX')?.value).toBe(0.6);
    expect(mock.numbers.get('lookY')?.value).toBe(0.4);
    expect(mock.numbers.get('headTurnX')?.value).toBe(0.5);
    expect(mock.numbers.get('energy')?.value).toBe(0.85);
    expect(mock.booleans.get('speaking')?.value).toBe(true);
    expect(mock.triggers.get('blink')?.count).toBe(1);
    expect(mock.triggers.get('celebrate')?.count).toBe(1);

    // Reduced motion scales continuous channels and sets boolean
    adapter.applyCommand({ reducedMotion: true }, 'test:a11y');
    expect(mock.booleans.get('reducedMotion')?.value).toBe(true);
    expect(mock.numbers.get('headTurnX')?.value).toBeCloseTo(0.25, 3);
    expect(mock.numbers.get('energy')?.value).toBeLessThanOrEqual(0.35);

    // Reset trigger restores defaults cleanly
    adapter.applyCommand({ reset: true }, 'test:reset');
    expect(mock.triggers.get('reset')?.count).toBe(1);
    expect(mock.enums.get('activity')?.value).toBe('idle');
    expect(mock.enums.get('emotion')?.value).toBe('neutral');
    expect(mock.enums.get('gesture')?.value).toBe('none');

    // Manual pause/resume & disposal
    adapter.pause('manual');
    expect(pauseSpy).toHaveBeenCalled();
    expect(adapter.getMetadata().paused).toBe(true);
    adapter.resume();
    expect(playSpy).toHaveBeenCalled();

    adapter.dispose();
    expect(cleanupSpy).toHaveBeenCalledTimes(1);
  });

  it('reports missing ViewModel properties honestly without crashing', async () => {
    const mock = createMockViewModel(['smileIntensity', 'celebrate']);
    const canvas = document.createElement('canvas');

    const adapter = new RiveCharacterAdapter({
      canvas,
      fetchAsset: async () => new ArrayBuffer(512),
      createRiveInstance: (params) => {
        const inst: RiveInstanceLike = {
          viewModelInstance: mock.vmi,
          resizeDrawingSurfaceToCanvas: () => {},
          play: () => {},
          pause: () => {},
          cleanup: () => {},
        };
        queueMicrotask(() => params.onLoad());
        return inst;
      },
    });

    await adapter.initialize();
    const meta = adapter.getMetadata();
    expect(meta.boundProperties).toHaveLength(17);
    expect(meta.missingProperties).toEqual(['smileIntensity', 'celebrate']);

    // Writing to missing properties safely no-ops
    expect(() => adapter.applyCommand({ smileIntensity: 0.8, celebrate: true })).not.toThrow();
    adapter.dispose();
  });
});
