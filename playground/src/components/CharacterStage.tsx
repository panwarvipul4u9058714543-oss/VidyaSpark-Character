import React, { useCallback, useEffect, useRef, useState } from 'react';
import {
  Crosshair,
  Eye,
  Monitor,
  PartyPopper,
  Pause,
  Play,
  RotateCcw,
  Smartphone,
  Tablet,
  Users,
} from 'lucide-react';
import {
  clampNumber,
  type CharacterCommand,
  type CharacterRuntimeMetadata,
  type CharacterState,
} from '../character-controller/protocol';
import { formatEnumLabel } from './ControlPrimitives';

export type StageBackdrop = 'light' | 'neutral' | 'dark';
export type StageViewport = 'desktop' | 'tablet' | 'mobile';
export type InstanceCount = 1 | 2 | 3;

export interface PerfTelemetry {
  fps: number;
  frameTimeMs: number;
}

export interface CharacterStageProps {
  canvasRef: React.RefObject<HTMLCanvasElement | null>;
  extraCanvasRef2: React.RefObject<HTMLCanvasElement | null>;
  extraCanvasRef3: React.RefObject<HTMLCanvasElement | null>;
  stageContainerRef: React.RefObject<HTMLDivElement | null>;
  state: CharacterState;
  metadata: CharacterRuntimeMetadata;
  instanceCount: InstanceCount;
  onInstanceCountChange: (count: InstanceCount) => void;
  onPerfUpdate?: (perf: PerfTelemetry) => void;
  onCommand: (command: CharacterCommand, source?: string) => void;
  onTogglePause: () => void;
}

export const CharacterStage: React.FC<CharacterStageProps> = ({
  canvasRef,
  extraCanvasRef2,
  extraCanvasRef3,
  stageContainerRef,
  state,
  metadata,
  instanceCount,
  onInstanceCountChange,
  onPerfUpdate,
  onCommand,
  onTogglePause,
}) => {
  const [backdrop, setBackdrop] = useState<StageBackdrop>('neutral');
  const [viewport, setViewport] = useState<StageViewport>('desktop');
  const [gazeOverlay, setGazeOverlay] = useState(true);
  const [coupleHeadToGaze, setCoupleHeadToGaze] = useState(true);
  const [dragging, setDragging] = useState(false);
  const [perf, setPerf] = useState<PerfTelemetry>({ fps: 60, frameTimeMs: 16.7 });
  const overlayRef = useRef<HTMLDivElement | null>(null);

  // Live FPS + average frame-time (ms) estimator for HUD & performance benchmarking
  useEffect(() => {
    if (metadata.paused) {
      const zeroPerf = { fps: 0, frameTimeMs: 0 };
      setPerf(zeroPerf);
      onPerfUpdate?.(zeroPerf);
      return;
    }
    let frames = 0;
    let lastWindow = performance.now();
    let rafId = 0;

    const loop = (now: number) => {
      frames += 1;
      const elapsed = now - lastWindow;
      if (elapsed >= 500) {
        const nextFps = Math.round((frames * 1000) / elapsed);
        const nextFrameMs = Number((elapsed / frames).toFixed(1));
        const nextPerf = { fps: nextFps, frameTimeMs: nextFrameMs };
        setPerf(nextPerf);
        onPerfUpdate?.(nextPerf);
        frames = 0;
        lastWindow = now;
      }
      rafId = requestAnimationFrame(loop);
    };

    rafId = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(rafId);
  }, [metadata.paused, onPerfUpdate]);

  const applyPointerGaze = useCallback(
    (clientX: number, clientY: number) => {
      const el = overlayRef.current;
      if (!el) return;
      const rect = el.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;

      const normX = clampNumber(((clientX - rect.left) / rect.width) * 2 - 1, -1, 1);
      const normY = clampNumber(-(((clientY - rect.top) / rect.height) * 2 - 1), -1, 1);

      const cmd: CharacterCommand = {
        lookX: Number(normX.toFixed(2)),
        lookY: Number(normY.toFixed(2)),
      };
      if (coupleHeadToGaze) {
        cmd.headTurnX = Number((normX * 0.65).toFixed(2));
        cmd.headTurnY = Number((normY * 0.55).toFixed(2));
      }
      onCommand(cmd, 'stage:gaze-target');
    },
    [coupleHeadToGaze, onCommand]
  );

  const handlePointerDown = (e: React.PointerEvent<HTMLDivElement>) => {
    if (!gazeOverlay) return;
    e.currentTarget.setPointerCapture(e.pointerId);
    setDragging(true);
    applyPointerGaze(e.clientX, e.clientY);
  };

  const handlePointerMove = (e: React.PointerEvent<HTMLDivElement>) => {
    if (!gazeOverlay || !dragging) return;
    applyPointerGaze(e.clientX, e.clientY);
  };

  const handlePointerUp = (e: React.PointerEvent<HTMLDivElement>) => {
    if (dragging) {
      setDragging(false);
      try {
        e.currentTarget.releasePointerCapture(e.pointerId);
      } catch {
        // ignore if already released
      }
    }
  };

  const reticleLeftPct = ((state.lookX + 1) / 2) * 100;
  const reticleTopPct = ((1 - state.lookY) / 2) * 100;
  const loadLabel = metadata.loadTimeMs !== null ? `${metadata.loadTimeMs.toFixed(0)} ms` : '—';

  return (
    <section className="vs-stage-shell" aria-label="Character preview stage">
      <div className="vs-stage-toolbar">
        <div className="vs-segmented" role="group" aria-label="Stage backdrop">
          {(['light', 'neutral', 'dark'] as const).map((bg) => (
            <button
              key={bg}
              type="button"
              className={`vs-seg-btn${backdrop === bg ? ' is-active' : ''}`}
              aria-pressed={backdrop === bg}
              onClick={() => setBackdrop(bg)}
            >
              {formatEnumLabel(bg)}
            </button>
          ))}
        </div>

        <div className="vs-segmented" role="group" aria-label="Stage viewport size">
          <button
            type="button"
            className={`vs-seg-btn${viewport === 'desktop' ? ' is-active' : ''}`}
            aria-pressed={viewport === 'desktop'}
            onClick={() => setViewport('desktop')}
            title="Desktop stage"
          >
            <Monitor size={13} aria-hidden="true" /> Desktop
          </button>
          <button
            type="button"
            className={`vs-seg-btn${viewport === 'tablet' ? ' is-active' : ''}`}
            aria-pressed={viewport === 'tablet'}
            onClick={() => setViewport('tablet')}
            title="Tablet stage"
          >
            <Tablet size={13} aria-hidden="true" /> Tablet
          </button>
          <button
            type="button"
            className={`vs-seg-btn${viewport === 'mobile' ? ' is-active' : ''}`}
            aria-pressed={viewport === 'mobile'}
            onClick={() => setViewport('mobile')}
            title="Mobile 256px stage"
          >
            <Smartphone size={13} aria-hidden="true" /> 256px
          </button>
        </div>

        <div className="vs-segmented" role="group" aria-label="Multi-character instances">
          <span className="vs-seg-icon" title="Simultaneous WebGL2 character instances">
            <Users size={13} aria-hidden="true" />
          </span>
          {([1, 2, 3] as const).map((n) => (
            <button
              key={n}
              type="button"
              className={`vs-seg-btn${instanceCount === n ? ' is-active' : ''}`}
              aria-pressed={instanceCount === n}
              onClick={() => onInstanceCountChange(n)}
              title={`Render ${n} live Rive character instance${n > 1 ? 's' : ''}`}
            >
              {n}×
            </button>
          ))}
        </div>

        <div className="vs-stage-tools-right">
          <button
            type="button"
            className={`vs-icon-toggle${gazeOverlay ? ' is-active' : ''}`}
            aria-pressed={gazeOverlay}
            onClick={() => setGazeOverlay((prev) => !prev)}
            title="Toggle interactive click/drag gaze target overlay"
          >
            <Crosshair size={14} aria-hidden="true" />
            <span>Gaze</span>
          </button>
          <button
            type="button"
            className="vs-icon-toggle"
            onClick={onTogglePause}
            aria-label={metadata.paused ? 'Resume animation' : 'Pause animation'}
            title={metadata.paused ? 'Resume animation' : 'Pause animation'}
          >
            {metadata.paused ? <Play size={14} aria-hidden="true" /> : <Pause size={14} aria-hidden="true" />}
          </button>
        </div>
      </div>

      <div className={`vs-stage-frame is-bg-${backdrop}`} ref={stageContainerRef}>
        {/* Top Live HUD */}
        <div className="vs-stage-hud-top" aria-label="Live character telemetry">
          <div className="vs-hud-chips">
            <span className="vs-hud-chip">
              <span className="vs-hud-key">ACT</span> {formatEnumLabel(state.activity)}
            </span>
            <span className="vs-hud-chip">
              <span className="vs-hud-key">EMO</span> {formatEnumLabel(state.emotion)}
            </span>
            <span className="vs-hud-chip">
              <span className="vs-hud-key">GES</span> {formatEnumLabel(state.gesture)}
            </span>
            {state.speaking && (
              <span className="vs-hud-chip is-live">
                <span className="vs-hud-dot" /> SPEAKING · {state.mouthShape.toUpperCase()}
              </span>
            )}
          </div>
          <span
            className="vs-hud-fps vs-mono-value"
            title="Live frame rate, average frame duration, and initial .riv load time"
          >
            {perf.fps} FPS · {perf.frameTimeMs.toFixed(1)} ms · Load {loadLabel}
          </span>
        </div>

        {/* Single or Multi-Character Canvas Container */}
        <div
          className={`vs-viewport-box is-vp-${viewport}${instanceCount > 1 ? ` is-multi is-count-${instanceCount}` : ''}`}
        >
          <div className="vs-instance-slot">
            <canvas
              ref={canvasRef}
              className="vs-rive-canvas"
              aria-label="Sir Isaac Newton 2.5D interactive Rive character canvas (Instance 1)"
            />
            {instanceCount > 1 && <span className="vs-instance-badge">#1 Primary</span>}
          </div>

          {instanceCount >= 2 && (
            <div className="vs-instance-slot">
              <canvas
                ref={extraCanvasRef2}
                className="vs-rive-canvas"
                aria-label="Sir Isaac Newton 2.5D interactive Rive character canvas (Instance 2)"
              />
              <span className="vs-instance-badge">#2 Synced</span>
            </div>
          )}

          {instanceCount >= 3 && (
            <div className="vs-instance-slot">
              <canvas
                ref={extraCanvasRef3}
                className="vs-rive-canvas"
                aria-label="Sir Isaac Newton 2.5D interactive Rive character canvas (Instance 3)"
              />
              <span className="vs-instance-badge">#3 Synced</span>
            </div>
          )}

          {gazeOverlay && (
            <div
              ref={overlayRef}
              className={`vs-gaze-overlay${dragging ? ' is-dragging' : ''}`}
              onPointerDown={handlePointerDown}
              onPointerMove={handlePointerMove}
              onPointerUp={handlePointerUp}
              onPointerCancel={handlePointerUp}
              role="application"
              aria-label="Interactive gaze target surface. Click or drag to steer eye gaze and head direction."
            >
              <div
                className="vs-gaze-reticle"
                style={{
                  left: `${reticleLeftPct}%`,
                  top: `${reticleTopPct}%`,
                }}
              >
                <span className="vs-gaze-dot" />
              </div>
            </div>
          )}

          {metadata.status === 'loading' && (
            <div className="vs-stage-overlay-msg" role="status">
              Loading Rive 2.5D Runtime Asset…
            </div>
          )}

          {metadata.status === 'error' && (
            <div className="vs-stage-overlay-msg is-error" role="alert">
              <strong>Runtime Load Error</strong>
              <span>{metadata.lastError ?? 'Failed to load .riv asset.'}</span>
            </div>
          )}
        </div>

        {/* Bottom Interactive Hint & Couple Toggle */}
        <div className="vs-stage-hud-bottom">
          <span className="vs-hud-hint">
            {instanceCount > 1
              ? `Multi-character stress mode: ${instanceCount} live WebGL2 instances sharing offscreen renderer`
              : gazeOverlay
                ? 'Click or drag anywhere on stage to steer gaze'
                : 'Gaze target overlay hidden'}
          </span>
          {gazeOverlay && (
            <label className="vs-toggle-inline vs-hud-toggle">
              <input
                type="checkbox"
                checked={coupleHeadToGaze}
                onChange={(e) => setCoupleHeadToGaze(e.target.checked)}
              />
              <span>Follow with 2.5D Head</span>
            </label>
          )}
        </div>
      </div>

      {/* Quick Action Strip */}
      <div className="vs-quick-strip">
        <button
          type="button"
          className="vs-quick-btn"
          onClick={() => onCommand({ blink: true }, 'quick:blink')}
        >
          <Eye size={14} aria-hidden="true" /> Blink
        </button>
        <button
          type="button"
          className="vs-quick-btn"
          onClick={() =>
            onCommand(
              { celebrate: true, activity: 'celebrating', emotion: 'excited', gesture: 'fist_pump' },
              'quick:celebrate'
            )
          }
        >
          <PartyPopper size={14} aria-hidden="true" /> Celebrate
        </button>
        <button
          type="button"
          className="vs-quick-btn"
          onClick={() => onCommand({ reset: true }, 'quick:reset')}
        >
          <RotateCcw size={14} aria-hidden="true" /> Neutral Reset
        </button>
      </div>
    </section>
  );
};
