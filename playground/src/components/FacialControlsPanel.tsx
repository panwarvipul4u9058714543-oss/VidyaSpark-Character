import React, { useState } from 'react';
import { Eye, MessageSquare, Play, Square, Sparkles } from 'lucide-react';
import {
  EMOTIONS,
  MOUTH_SHAPES,
  NUMERIC_RANGES,
  type CharacterCommand,
  type CharacterState,
  type Emotion,
  type MouthShape,
} from '../character-controller/protocol';
import { SAMPLE_SPEECH_SCRIPTS, type VisemeSample } from '../character-controller/speechSync';
import { EnumGrid, SliderControl } from './ControlPrimitives';

export interface FacialControlsPanelProps {
  state: CharacterState;
  speechSample: VisemeSample | null;
  speechRunning: boolean;
  onCommand: (command: CharacterCommand, source?: string) => void;
  onStartSimulatedSpeech: (text: string) => void;
  onStopSimulatedSpeech: () => void;
}

const HEAD_PRESETS: Array<{ label: string; x: number; y: number }> = [
  { label: '↖ UL', x: -0.85, y: 0.75 },
  { label: '↑ Up', x: 0, y: 0.8 },
  { label: '↗ UR', x: 0.85, y: 0.75 },
  { label: '← Left', x: -0.85, y: 0 },
  { label: '● Center', x: 0, y: 0 },
  { label: '→ Right', x: 0.85, y: 0 },
  { label: '↙ DL', x: -0.85, y: -0.75 },
  { label: '↓ Down', x: 0, y: -0.8 },
  { label: '↘ DR', x: 0.85, y: -0.75 },
];

const VISEME_LABELS: Record<MouthShape, string> = {
  neutral: 'Neutral',
  mbp: 'M / B / P',
  aa: 'AA (Ah)',
  ee: 'EE (See)',
  oo: 'OO (Oh)',
  uu: 'UU (Ooh)',
  fv: 'F / V',
  l: 'L',
  th: 'TH',
  sz: 'S / Z',
  smile: 'Smile',
  speak_slight: 'Speak Slight',
};

export const FacialControlsPanel: React.FC<FacialControlsPanelProps> = ({
  state,
  speechSample,
  speechRunning,
  onCommand,
  onStartSimulatedSpeech,
  onStopSimulatedSpeech,
}) => {
  const [speechText, setSpeechText] = useState(SAMPLE_SPEECH_SCRIPTS[0].text);

  return (
    <div className="vs-panel-stack">
      <EnumGrid<Emotion>
        label="Facial Expression (Emotion)"
        options={EMOTIONS}
        value={state.emotion}
        columns={3}
        onChange={(emotion) => onCommand({ emotion }, 'ui:emotion')}
      />

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">2.5D Head Perspective & Eye Gaze</span>
          <button
            type="button"
            className="vs-link-btn"
            onClick={() =>
              onCommand(
                { lookX: 0, lookY: 0, headTurnX: 0, headTurnY: 0, headTilt: 0 },
                'ui:center-head'
              )
            }
          >
            Center All
          </button>
        </div>

        <div className="vs-slider-grid">
          <SliderControl
            id="slider-look-x"
            label={NUMERIC_RANGES.lookX.label}
            value={state.lookX}
            min={-1}
            max={1}
            defaultValue={0}
            onChange={(lookX) => onCommand({ lookX }, 'ui:gaze')}
          />
          <SliderControl
            id="slider-look-y"
            label={NUMERIC_RANGES.lookY.label}
            value={state.lookY}
            min={-1}
            max={1}
            defaultValue={0}
            onChange={(lookY) => onCommand({ lookY }, 'ui:gaze')}
          />
          <SliderControl
            id="slider-head-x"
            label={NUMERIC_RANGES.headTurnX.label}
            value={state.headTurnX}
            min={-1}
            max={1}
            defaultValue={0}
            onChange={(headTurnX) => onCommand({ headTurnX }, 'ui:head')}
          />
          <SliderControl
            id="slider-head-y"
            label={NUMERIC_RANGES.headTurnY.label}
            value={state.headTurnY}
            min={-1}
            max={1}
            defaultValue={0}
            onChange={(headTurnY) => onCommand({ headTurnY }, 'ui:head')}
          />
          <SliderControl
            id="slider-head-tilt"
            label={NUMERIC_RANGES.headTilt.label}
            value={state.headTilt}
            min={-1}
            max={1}
            defaultValue={0}
            onChange={(headTilt) => onCommand({ headTilt }, 'ui:head')}
          />
        </div>

        <div className="vs-subsection">
          <span className="vs-sub-label">3×3 2.5D Head Direction Presets</span>
          <div className="vs-head-grid" role="group" aria-label="3 by 3 head direction presets">
            {HEAD_PRESETS.map((preset) => {
              const active =
                Math.abs(state.headTurnX - preset.x) < 0.08 &&
                Math.abs(state.headTurnY - preset.y) < 0.08;
              return (
                <button
                  key={preset.label}
                  type="button"
                  className={`vs-pill-btn vs-compact-btn${active ? ' is-active' : ''}`}
                  onClick={() =>
                    onCommand(
                      {
                        headTurnX: preset.x,
                        headTurnY: preset.y,
                        lookX: Number((preset.x * 0.7).toFixed(2)),
                        lookY: Number((preset.y * 0.7).toFixed(2)),
                      },
                      `ui:head-preset:${preset.label}`
                    )
                  }
                >
                  {preset.label}
                </button>
              );
            })}
          </div>
        </div>
      </div>

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">Eyelids & Blink</span>
          <button
            type="button"
            className="vs-action-btn"
            onClick={() => onCommand({ blink: true }, 'ui:blink')}
          >
            <Eye size={14} aria-hidden="true" />
            Trigger Blink
          </button>
        </div>
        <SliderControl
          id="slider-eye-open"
          label={NUMERIC_RANGES.eyeOpen.label}
          value={state.eyeOpen}
          min={0}
          max={1}
          defaultValue={1}
          onChange={(eyeOpen) => onCommand({ eyeOpen }, 'ui:eye-open')}
        />
      </div>

      <div className="vs-card">
        <EnumGrid<MouthShape>
          label="Mouth Shape (12 Lip-Sync Visemes)"
          options={MOUTH_SHAPES}
          value={state.mouthShape}
          columns={4}
          formatLabel={(v) => VISEME_LABELS[v]}
          onChange={(mouthShape) => onCommand({ mouthShape }, 'ui:viseme')}
        />

        <div className="vs-slider-grid vs-mt-sm">
          <SliderControl
            id="slider-mouth-open"
            label={NUMERIC_RANGES.mouthOpen.label}
            value={state.mouthOpen}
            min={0}
            max={1}
            defaultValue={0}
            onChange={(mouthOpen) => onCommand({ mouthOpen }, 'ui:mouth-open')}
          />
          <SliderControl
            id="slider-smile"
            label={NUMERIC_RANGES.smileIntensity.label}
            value={state.smileIntensity}
            min={0}
            max={1}
            defaultValue={0}
            onChange={(smileIntensity) => onCommand({ smileIntensity }, 'ui:smile')}
          />
        </div>

        <div className="vs-divider" />

        <div className="vs-speech-box">
          <div className="vs-section-title-row">
            <span className="vs-section-title">
              <MessageSquare size={14} aria-hidden="true" /> Speech & Lip-Sync Driver
            </span>
            <label className="vs-toggle-inline">
              <input
                type="checkbox"
                checked={state.speaking}
                onChange={(e) => onCommand({ speaking: e.target.checked }, 'ui:speaking-toggle')}
              />
              <span>Speaking State</span>
            </label>
          </div>

          <div className="vs-approx-banner" role="note">
            <Sparkles size={13} aria-hidden="true" />
            <span>
              <strong>Simulated Speech Approximation:</strong> Text-to-viseme timing heuristic for
              interactive testing. Production audio lip-sync binds timestamped visemes to{' '}
              <code>HTMLAudioElement</code> / <code>AudioContext</code> via{' '}
              <code>SpeechVisemeScheduler</code>.
            </span>
          </div>

          <div className="vs-script-chips">
            {SAMPLE_SPEECH_SCRIPTS.map((script) => (
              <button
                key={script.id}
                type="button"
                className="vs-chip-btn"
                onClick={() => {
                  setSpeechText(script.text);
                  onStartSimulatedSpeech(script.text);
                }}
              >
                {script.label}
              </button>
            ))}
          </div>

          <div className="vs-speech-input-row">
            <input
              type="text"
              className="vs-text-input"
              aria-label="Simulated speech text"
              value={speechText}
              onChange={(e) => setSpeechText(e.target.value)}
              placeholder="Type a tutor line to simulate viseme sequence..."
            />
            {speechRunning ? (
              <button
                type="button"
                className="vs-danger-btn"
                onClick={onStopSimulatedSpeech}
              >
                <Square size={13} aria-hidden="true" /> Stop
              </button>
            ) : (
              <button
                type="button"
                className="vs-primary-btn"
                onClick={() => onStartSimulatedSpeech(speechText)}
                disabled={speechText.trim().length === 0}
              >
                <Play size={13} aria-hidden="true" /> Simulate
              </button>
            )}
          </div>

          {speechSample && speechRunning && (
            <div className="vs-speech-progress" aria-live="polite">
              <div className="vs-speech-progress-meta">
                <span>
                  Active Viseme: <strong>{VISEME_LABELS[speechSample.viseme]}</strong>
                </span>
                <span className="vs-mono-value">
                  Open {(speechSample.mouthOpen * 100).toFixed(0)}% ·{' '}
                  {(speechSample.progress * 100).toFixed(0)}%
                </span>
              </div>
              <div className="vs-progress-track">
                <div
                  className="vs-progress-fill"
                  style={{ width: `${Math.round(speechSample.progress * 100)}%` }}
                />
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};
