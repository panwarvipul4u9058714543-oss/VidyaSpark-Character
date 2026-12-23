import { describe, expect, it } from 'vitest';
import {
  COMPOSITION_DEMO_PRESETS,
  COMPOSITION_DEMOS,
  DEFAULT_EDUCATIONAL_EVENT_PRESETS,
  EDUCATIONAL_EVENTS,
  createEducationalMapper,
} from '../educationalMappings';
import { validateCharacterCommand } from '../protocol';

describe('Educational Interaction Mappings', () => {
  it('provides all 11 required pedagogical events and every command validates cleanly', () => {
    expect(EDUCATIONAL_EVENTS).toHaveLength(11);

    for (const eventId of EDUCATIONAL_EVENTS) {
      const preset = DEFAULT_EDUCATIONAL_EVENT_PRESETS[eventId];
      expect(preset).toBeDefined();
      expect(preset.label.length).toBeGreaterThan(0);
      expect(preset.sampleLine.length).toBeGreaterThan(0);

      const validation = validateCharacterCommand(preset.command);
      expect(validation.valid).toBe(true);
      expect(validation.warnings).toEqual([]);
    }
  });

  it('provides all 5 simultaneous behavior composition demos with clean protocol commands', () => {
    expect(COMPOSITION_DEMOS).toHaveLength(5);

    for (const demoId of COMPOSITION_DEMOS) {
      const demo = COMPOSITION_DEMO_PRESETS[demoId];
      expect(demo).toBeDefined();
      expect(demo.layersActive.length).toBeGreaterThanOrEqual(4);

      const validation = validateCharacterCommand(demo.command);
      expect(validation.valid).toBe(true);
      expect(validation.warnings).toEqual([]);

      if (demo.pulseSequence) {
        for (const step of demo.pulseSequence) {
          const stepVal = validateCharacterCommand(step.command);
          expect(stepVal.valid).toBe(true);
          expect(stepVal.warnings).toEqual([]);
        }
      }
    }
  });

  it('supports configurable host overrides via createEducationalMapper', () => {
    const mapper = createEducationalMapper({
      correct_answer: { emotion: 'excited', energy: 1, celebrate: true },
    });

    const cmd = mapper.getCommand('correct_answer');
    expect(cmd.emotion).toBe('excited');
    expect(cmd.energy).toBe(1);
    expect(cmd.celebrate).toBe(true);
    // Unchanged properties remain intact
    expect(cmd.gesture).toBe('thumbs_up');
    expect(mapper.listPresets()).toHaveLength(11);
  });
});
