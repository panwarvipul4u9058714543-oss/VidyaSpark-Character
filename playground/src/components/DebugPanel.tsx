import React, { useMemo, useState } from 'react';
import { AlertTriangle, CheckCircle2, Code2, Copy, Play, Terminal, Trash2 } from 'lucide-react';
import {
  serializeProtocolJSON,
  type CharacterRuntimeMetadata,
  type CharacterState,
  type ProtocolWarning,
  type TransitionLogEntry,
} from '../character-controller/protocol';

export interface DebugPanelProps {
  state: CharacterState;
  metadata: CharacterRuntimeMetadata;
  perf: { fps: number; frameTimeMs: number };
  instanceCount: number;
  logs: TransitionLogEntry[];
  onApplyRawJson: (raw: unknown) => { valid: boolean; warnings: ProtocolWarning[]; error?: string };
  onClearLogs: () => void;
}

const SAMPLE_CUSTOM_JSON = `{
  "character": "newton",
  "activity": "explaining",
  "emotion": "curious",
  "gesture": "point_right",
  "gaze": { "target": "simulation", "x": 0.45, "y": 0.35 },
  "headTurnX": 0.35,
  "headTurnY": 0.2,
  "headTilt": 0.12,
  "energy": 0.75,
  "speech": { "active": true, "viseme": "aa", "mouthOpen": 0.4 }
}`;

function formatBytes(bytes: number | null): string {
  if (bytes === null) return '—';
  if (bytes < 1024) return `${bytes} B`;
  return `${(bytes / 1024).toFixed(1)} KB`;
}

export const DebugPanel: React.FC<DebugPanelProps> = ({
  state,
  metadata,
  perf,
  instanceCount,
  logs,
  onApplyRawJson,
  onClearLogs,
}) => {
  const [jsonInput, setJsonInput] = useState(SAMPLE_CUSTOM_JSON);
  const [jsonFeedback, setJsonFeedback] = useState<{
    status: 'idle' | 'ok' | 'warn' | 'error';
    message: string;
    warnings: ProtocolWarning[];
  }>({ status: 'idle', message: '', warnings: [] });
  const [copied, setCopied] = useState(false);

  const liveJson = useMemo(() => JSON.stringify(serializeProtocolJSON(state), null, 2), [state]);

  const handleApplyJson = () => {
    try {
      const parsed = JSON.parse(jsonInput);
      const result = onApplyRawJson(parsed);
      if (!result.valid) {
        setJsonFeedback({
          status: 'error',
          message: result.error ?? 'Invalid JSON command structure.',
          warnings: result.warnings,
        });
      } else if (result.warnings.length > 0) {
        setJsonFeedback({
          status: 'warn',
          message: `Applied with ${result.warnings.length} safe-fallback/clamping warning(s).`,
          warnings: result.warnings,
        });
      } else {
        setJsonFeedback({
          status: 'ok',
          message: 'Command validated and applied cleanly.',
          warnings: [],
        });
      }
    } catch (err) {
      setJsonFeedback({
        status: 'error',
        message: err instanceof Error ? `JSON parse error: ${err.message}` : 'Invalid JSON syntax.',
        warnings: [],
      });
    }
  };

  const handleCopyJson = async () => {
    try {
      await navigator.clipboard.writeText(liveJson);
      setCopied(true);
      window.setTimeout(() => setCopied(false), 1400);
    } catch {
      setCopied(false);
    }
  };

  const paramRows: Array<[string, string]> = [
    ['activity', state.activity],
    ['emotion', state.emotion],
    ['gesture', state.gesture],
    ['mouthShape', state.mouthShape],
    ['lookX / lookY', `${state.lookX.toFixed(2)} / ${state.lookY.toFixed(2)}`],
    ['headTurnX / headTurnY', `${state.headTurnX.toFixed(2)} / ${state.headTurnY.toFixed(2)}`],
    ['headTilt / bodyLean', `${state.headTilt.toFixed(2)} / ${state.bodyLean.toFixed(2)}`],
    ['energy / eyeOpen', `${state.energy.toFixed(2)} / ${state.eyeOpen.toFixed(2)}`],
    ['mouthOpen / smileIntensity', `${state.mouthOpen.toFixed(2)} / ${state.smileIntensity.toFixed(2)}`],
    ['speaking / reducedMotion', `${String(state.speaking)} / ${String(state.reducedMotion)}`],
  ];

  return (
    <div className="vs-panel-stack">
      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">Rive Runtime & Asset Telemetry</span>
          <span className={`vs-status-pill is-${metadata.status}`}>
            {metadata.status.toUpperCase()}
          </span>
        </div>

        {metadata.lastError && (
          <div className="vs-error-box" role="alert">
            <AlertTriangle size={15} aria-hidden="true" />
            <span>{metadata.lastError}</span>
          </div>
        )}

        <dl className="vs-kv-grid">
          <dt>Engine</dt>
          <dd className="vs-mono-value">{metadata.engine}</dd>
          <dt>Asset URL</dt>
          <dd className="vs-mono-value vs-truncate">{metadata.assetUrl}</dd>
          <dt>Asset Size</dt>
          <dd className="vs-mono-value">{formatBytes(metadata.assetBytes)}</dd>
          <dt>Load Time</dt>
          <dd className="vs-mono-value">
            {metadata.loadTimeMs !== null ? `${metadata.loadTimeMs.toFixed(1)} ms` : '—'}
          </dd>
          <dt>Performance</dt>
          <dd className="vs-mono-value">
            {perf.fps} FPS · {perf.frameTimeMs.toFixed(1)} ms/frame · {instanceCount}× instance
            {instanceCount > 1 ? 's' : ''}
          </dd>
          <dt>Artboard</dt>
          <dd className="vs-mono-value">{metadata.artboardName ?? '—'}</dd>
          <dt>State Machine</dt>
          <dd className="vs-mono-value">{metadata.stateMachineName ?? '—'}</dd>
          <dt>ViewModel</dt>
          <dd className="vs-mono-value">{metadata.viewModelName ?? '—'}</dd>
          <dt>Playback</dt>
          <dd className="vs-mono-value">
            {metadata.paused ? `Paused (${metadata.pauseReason ?? 'manual'})` : 'Active'}
          </dd>
        </dl>

        <div className="vs-subsection">
          <span className="vs-sub-label">
            Bound ViewModel Properties ({metadata.boundProperties.length})
          </span>
          <div className="vs-tag-row">
            {metadata.boundProperties.length === 0 ? (
              <span className="vs-muted-inline">None bound yet</span>
            ) : (
              metadata.boundProperties.map((prop) => (
                <span key={prop} className="vs-mini-tag vs-tag-ok">
                  {prop}
                </span>
              ))
            )}
          </div>
        </div>

        {metadata.missingProperties.length > 0 && (
          <div className="vs-subsection">
            <span className="vs-sub-label">
              Unbound / Missing Properties ({metadata.missingProperties.length})
            </span>
            <div className="vs-tag-row">
              {metadata.missingProperties.map((prop) => (
                <span key={prop} className="vs-mini-tag vs-tag-warn">
                  {prop}
                </span>
              ))}
            </div>
          </div>
        )}
      </div>

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">Live Parameter State Table</span>
        </div>
        <div className="vs-table-wrap">
          <table className="vs-param-table">
            <tbody>
              {paramRows.map(([key, val]) => (
                <tr key={key}>
                  <th>{key}</th>
                  <td className="vs-mono-value">{val}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">
            <Code2 size={14} aria-hidden="true" /> Character Behavior Protocol JSON
          </span>
          <button type="button" className="vs-link-btn" onClick={handleCopyJson}>
            <Copy size={13} aria-hidden="true" /> {copied ? 'Copied' : 'Copy JSON'}
          </button>
        </div>
        <pre className="vs-code-block" aria-label="Live character behavior protocol JSON">
          {liveJson}
        </pre>

        <div className="vs-subsection">
          <div className="vs-section-title-row">
            <label htmlFor="custom-json-editor" className="vs-sub-label">
              Apply Custom Protocol JSON (with Validation & Safe Fallbacks)
            </label>
            <button type="button" className="vs-primary-btn vs-compact-btn" onClick={handleApplyJson}>
              <Play size={12} aria-hidden="true" /> Apply JSON
            </button>
          </div>
          <textarea
            id="custom-json-editor"
            className="vs-json-textarea"
            rows={8}
            value={jsonInput}
            onChange={(e) => setJsonInput(e.target.value)}
            spellCheck={false}
          />
          {jsonFeedback.status !== 'idle' && (
            <div className={`vs-feedback-box is-${jsonFeedback.status}`} role="status">
              <div className="vs-feedback-head">
                {jsonFeedback.status === 'ok' ? (
                  <CheckCircle2 size={14} aria-hidden="true" />
                ) : (
                  <AlertTriangle size={14} aria-hidden="true" />
                )}
                <span>{jsonFeedback.message}</span>
              </div>
              {jsonFeedback.warnings.length > 0 && (
                <ul className="vs-warning-list">
                  {jsonFeedback.warnings.map((w, idx) => (
                    <li key={`${w.field}-${idx}`}>
                      <code>{w.field}</code>: {w.reason}
                    </li>
                  ))}
                </ul>
              )}
            </div>
          )}
        </div>
      </div>

      <div className="vs-card">
        <div className="vs-section-title-row">
          <span className="vs-section-title">
            <Terminal size={14} aria-hidden="true" /> State Transition Log ({logs.length})
          </span>
          <button
            type="button"
            className="vs-link-btn"
            onClick={onClearLogs}
            disabled={logs.length === 0}
          >
            <Trash2 size={13} aria-hidden="true" /> Clear
          </button>
        </div>

        <div className="vs-log-list" role="log" aria-live="polite">
          {logs.length === 0 ? (
            <div className="vs-muted-inline">No transitions recorded yet.</div>
          ) : (
            logs.map((entry) => (
              <div key={entry.id} className="vs-log-item">
                <div className="vs-log-meta">
                  <span className="vs-mono-value">{entry.timestamp}</span>
                  <span className="vs-log-source">{entry.source}</span>
                </div>
                <div className="vs-log-summary">{entry.summary}</div>
                {entry.warnings.length > 0 && (
                  <div className="vs-log-warn">
                    {entry.warnings.length} warning(s): {entry.warnings[0].reason}
                  </div>
                )}
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
};
