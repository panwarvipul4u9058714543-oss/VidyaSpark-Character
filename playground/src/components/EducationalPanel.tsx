import React, { useState } from 'react';
import { GraduationCap, Layers, Volume2 } from 'lucide-react';
import {
  COMPOSITION_DEMO_PRESETS,
  COMPOSITION_DEMOS,
  DEFAULT_EDUCATIONAL_EVENT_PRESETS,
  EDUCATIONAL_EVENTS,
  type CompositionDemoId,
  type EducationalEventId,
} from '../character-controller/educationalMappings';
import { formatEnumLabel } from './ControlPrimitives';

export interface EducationalPanelProps {
  activeEventId: EducationalEventId | null;
  activeDemoId: CompositionDemoId | null;
  onTriggerEducationalEvent: (eventId: EducationalEventId, speakSample: boolean) => void;
  onTriggerCompositionDemo: (demoId: CompositionDemoId) => void;
}

const CATEGORY_ORDER: Array<{ key: 'session' | 'instruction' | 'assessment' | 'milestone'; title: string }> = [
  { key: 'session', title: 'Session Lifecycle' },
  { key: 'instruction', title: 'Active Instruction & Simulation' },
  { key: 'assessment', title: 'Assessment Feedback' },
  { key: 'milestone', title: 'Breakthroughs & Milestones' },
];

export const EducationalPanel: React.FC<EducationalPanelProps> = ({
  activeEventId,
  activeDemoId,
  onTriggerEducationalEvent,
  onTriggerCompositionDemo,
}) => {
  const [speakWithEvent, setSpeakWithEvent] = useState(true);

  return (
    <div className="vs-panel-stack">
      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">
            <GraduationCap size={15} aria-hidden="true" /> 11 VidyaSpark Educational Events
          </span>
          <label className="vs-toggle-inline">
            <input
              type="checkbox"
              checked={speakWithEvent}
              onChange={(e) => setSpeakWithEvent(e.target.checked)}
            />
            <Volume2 size={13} aria-hidden="true" />
            <span>Sim. Speech</span>
          </label>
        </div>

        <p className="vs-helper-copy">
          Click any pedagogical event to dispatch its mapped technology-independent{' '}
          <code>CharacterCommand</code> to Newton.
        </p>

        {CATEGORY_ORDER.map((group) => {
          const items = EDUCATIONAL_EVENTS.map((id) => DEFAULT_EDUCATIONAL_EVENT_PRESETS[id]).filter(
            (p) => p.category === group.key
          );
          return (
            <div key={group.key} className="vs-edu-group">
              <div className="vs-sub-label">{group.title}</div>
              <div className="vs-edu-grid">
                {items.map((preset) => {
                  const active = activeEventId === preset.id;
                  return (
                    <button
                      key={preset.id}
                      type="button"
                      className={`vs-edu-card${active ? ' is-active' : ''}`}
                      aria-pressed={active}
                      onClick={() => onTriggerEducationalEvent(preset.id, speakWithEvent)}
                    >
                      <div className="vs-edu-card-title">{preset.label}</div>
                      <div className="vs-edu-card-desc">{preset.description}</div>
                      <div className="vs-tag-row">
                        {preset.command.activity && (
                          <span className="vs-mini-tag">{formatEnumLabel(preset.command.activity)}</span>
                        )}
                        {preset.command.emotion && (
                          <span className="vs-mini-tag vs-tag-warm">
                            {formatEnumLabel(preset.command.emotion)}
                          </span>
                        )}
                        {preset.command.gesture && (
                          <span className="vs-mini-tag vs-tag-cool">
                            {formatEnumLabel(preset.command.gesture)}
                          </span>
                        )}
                      </div>
                    </button>
                  );
                })}
              </div>
            </div>
          );
        })}
      </div>

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">
            <Layers size={15} aria-hidden="true" /> 5 Simultaneous Behavior Composition Demos
          </span>
        </div>
        <p className="vs-helper-copy">
          Verifies non-colliding multi-layer blending across body posture, 2.5D head perspective,
          independent gaze, blinks, emotion, lip-sync visemes, and hand gestures.
        </p>

        <div className="vs-demo-list">
          {COMPOSITION_DEMOS.map((demoId) => {
            const demo = COMPOSITION_DEMO_PRESETS[demoId];
            const active = activeDemoId === demo.id;
            return (
              <button
                key={demo.id}
                type="button"
                className={`vs-demo-card${active ? ' is-active' : ''}`}
                aria-pressed={active}
                onClick={() => onTriggerCompositionDemo(demo.id)}
              >
                <div className="vs-demo-head">
                  <span className="vs-edu-card-title">{demo.label}</span>
                  <span className="vs-count-badge">{demo.layersActive.length} layers</span>
                </div>
                <div className="vs-edu-card-desc">{demo.description}</div>
                <div className="vs-tag-row">
                  {demo.layersActive.map((layer) => (
                    <span key={layer} className="vs-mini-tag">
                      {layer}
                    </span>
                  ))}
                </div>
              </button>
            );
          })}
        </div>
      </div>
    </div>
  );
};
