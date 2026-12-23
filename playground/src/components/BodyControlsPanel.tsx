import React from 'react';
import { PartyPopper, RotateCcw } from 'lucide-react';
import {
  ACTIVITIES,
  GESTURES,
  NUMERIC_RANGES,
  type Activity,
  type CharacterCommand,
  type CharacterState,
  type Gesture,
} from '../character-controller/protocol';
import { EnumGrid, SliderControl } from './ControlPrimitives';

export interface BodyControlsPanelProps {
  state: CharacterState;
  onCommand: (command: CharacterCommand, source?: string) => void;
}

export const BodyControlsPanel: React.FC<BodyControlsPanelProps> = ({ state, onCommand }) => {
  return (
    <div className="vs-panel-stack">
      <EnumGrid<Activity>
        label="Activity State (BaseBodyLayer)"
        options={ACTIVITIES}
        value={state.activity}
        columns={3}
        onChange={(activity) => onCommand({ activity }, 'ui:activity')}
      />

      <EnumGrid<Gesture>
        label="Arm & Hand Gesture (GestureLayer)"
        options={GESTURES}
        value={state.gesture}
        columns={3}
        onChange={(gesture) => onCommand({ gesture }, 'ui:gesture')}
      />

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">Posture & Energy Dynamics</span>
        </div>
        <div className="vs-slider-grid">
          <SliderControl
            id="slider-energy"
            label={NUMERIC_RANGES.energy.label}
            value={state.energy}
            min={0}
            max={1}
            defaultValue={0.5}
            onChange={(energy) => onCommand({ energy }, 'ui:energy')}
          />
          <SliderControl
            id="slider-body-lean"
            label={NUMERIC_RANGES.bodyLean.label}
            value={state.bodyLean}
            min={-1}
            max={1}
            defaultValue={0}
            onChange={(bodyLean) => onCommand({ bodyLean }, 'ui:body-lean')}
          />
        </div>
      </div>

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">One-Shot Body Triggers</span>
        </div>
        <div className="vs-trigger-row">
          <button
            type="button"
            className="vs-primary-btn vs-flex-1"
            onClick={() =>
              onCommand(
                { celebrate: true, activity: 'celebrating', emotion: 'excited', gesture: 'fist_pump' },
                'ui:celebrate-trigger'
              )
            }
          >
            <PartyPopper size={15} aria-hidden="true" />
            Trigger Celebration
          </button>
          <button
            type="button"
            className="vs-secondary-btn vs-flex-1"
            onClick={() => onCommand({ reset: true }, 'ui:reset-trigger')}
          >
            <RotateCcw size={15} aria-hidden="true" />
            Reset to Neutral
          </button>
        </div>
      </div>
    </div>
  );
};
