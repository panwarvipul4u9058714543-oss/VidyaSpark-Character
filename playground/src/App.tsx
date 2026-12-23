import React, { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import {
  Accessibility,
  Activity as ActivityIcon,
  Bug,
  GraduationCap,
  RotateCcw,
  Smile,
} from 'lucide-react';
import {
  COMPOSITION_DEMO_PRESETS,
  createDefaultCharacterState,
  createEducationalMapper,
  RiveCharacterAdapter,
  SpeechVisemeScheduler,
  type CharacterCommand,
  type CharacterRuntimeMetadata,
  type CharacterState,
  type CompositionDemoId,
  type EducationalEventId,
  type ProtocolWarning,
  type TransitionLogEntry,
  type VisemeSample,
} from './character-controller';
import { CharacterStage, type InstanceCount, type PerfTelemetry } from './components/CharacterStage';
import { FacialControlsPanel } from './components/FacialControlsPanel';
import { BodyControlsPanel } from './components/BodyControlsPanel';
import { EducationalPanel } from './components/EducationalPanel';
import { DebugPanel } from './components/DebugPanel';

type ControlTab = 'facial' | 'body' | 'educational' | 'debug';

const INITIAL_METADATA: CharacterRuntimeMetadata = {
  engine: '@rive-app/webgl2',
  assetUrl: '/assets/vidyaspark_newton.riv',
  assetBytes: null,
  loadTimeMs: null,
  artboardName: 'Artboard',
  stateMachineName: 'CharacterController',
  viewModelName: 'CharacterViewModel',
  boundProperties: [],
  missingProperties: [],
  paused: false,
  pauseReason: null,
  status: 'loading',
  lastError: null,
};

export const App: React.FC = () => {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const extraCanvasRef2 = useRef<HTMLCanvasElement | null>(null);
  const extraCanvasRef3 = useRef<HTMLCanvasElement | null>(null);
  const stageContainerRef = useRef<HTMLDivElement | null>(null);
  const adapterRef = useRef<RiveCharacterAdapter | null>(null);
  const extraAdaptersRef = useRef<RiveCharacterAdapter[]>([]);
  const schedulerRef = useRef<SpeechVisemeScheduler | null>(null);
  const demoTimersRef = useRef<number[]>([]);
  const perfRef = useRef<PerfTelemetry>({ fps: 60, frameTimeMs: 16.7 });
  const instanceCountRef = useRef<InstanceCount>(1);

  const [activeTab, setActiveTab] = useState<ControlTab>('facial');
  const [state, setState] = useState<CharacterState>(() => createDefaultCharacterState('newton'));
  const [metadata, setMetadata] = useState<CharacterRuntimeMetadata>(INITIAL_METADATA);
  const [perf, setPerf] = useState<PerfTelemetry>({ fps: 60, frameTimeMs: 16.7 });
  const [instanceCount, setInstanceCount] = useState<InstanceCount>(1);
  const [logs, setLogs] = useState<TransitionLogEntry[]>([]);
  const [activeEventId, setActiveEventId] = useState<EducationalEventId | null>(null);
  const [activeDemoId, setActiveDemoId] = useState<CompositionDemoId | null>(null);
  const [speechSample, setSpeechSample] = useState<VisemeSample | null>(null);
  const [speechRunning, setSpeechRunning] = useState(false);

  const educationalMapper = useMemo(() => createEducationalMapper(), []);

  const clearDemoTimers = useCallback(() => {
    for (const id of demoTimersRef.current) {
      window.clearTimeout(id);
    }
    demoTimersRef.current = [];
  }, []);

  const handlePerfUpdate = useCallback((nextPerf: PerfTelemetry) => {
    perfRef.current = nextPerf;
    setPerf(nextPerf);
  }, []);

  const applyToAllAdapters = useCallback((command: CharacterCommand, source: string) => {
    const primaryRes = adapterRef.current?.applyCommand(command, source);
    for (const extra of extraAdaptersRef.current) {
      extra.applyCommand(command, source);
    }
    return primaryRes;
  }, []);

  // Initialize primary genuine Rive WebGL2 Character Adapter
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const adapter = new RiveCharacterAdapter({
      canvas,
      container: stageContainerRef.current,
      assetUrl: '/assets/vidyaspark_newton.riv',
      wasmUrl: '/wasm/rive.wasm',
      onStateChange: (next) => setState(next),
      onMetadataChange: (nextMeta) => setMetadata(nextMeta),
      onLog: (nextLogs) => setLogs(nextLogs),
    });

    adapterRef.current = adapter;

    // Expose live read/write handle for developer console & automated browser verification
    if (typeof window !== 'undefined') {
      (window as unknown as Record<string, unknown>).__VIDYASPARK_CHARACTER__ = {
        applyCommand: (cmd: CharacterCommand, source = 'window:api') =>
          applyToAllAdapters(cmd, source),
        getState: () => adapter.getState(),
        getMetadata: () => adapter.getMetadata(),
        getLogs: () => adapter.getLogs(),
        getPerfStats: () => ({
          ...perfRef.current,
          loadTimeMs: adapter.getMetadata().loadTimeMs,
          instanceCount: instanceCountRef.current,
        }),
        setInstanceCount: (n: InstanceCount) => {
          if (n === 1 || n === 2 || n === 3) {
            instanceCountRef.current = n;
            setInstanceCount(n);
          }
        },
      };
    }

    // Respect OS reduced-motion preference on first load
    if (
      typeof window !== 'undefined' &&
      window.matchMedia &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches
    ) {
      adapter.applyCommand({ reducedMotion: true }, 'system:prefers-reduced-motion');
    }

    void adapter.initialize();

    return () => {
      clearDemoTimers();
      schedulerRef.current?.dispose();
      for (const extra of extraAdaptersRef.current) {
        extra.dispose();
      }
      extraAdaptersRef.current = [];
      adapter.dispose();
      adapterRef.current = null;
    };
  }, [applyToAllAdapters, clearDemoTimers]);

  // Spawn or tear down additional synchronized Rive WebGL2 instances for 2× / 3× stress testing
  useEffect(() => {
    instanceCountRef.current = instanceCount;

    for (const extra of extraAdaptersRef.current) {
      extra.dispose();
    }
    extraAdaptersRef.current = [];

    const extraCanvases: HTMLCanvasElement[] = [];
    if (instanceCount >= 2 && extraCanvasRef2.current) {
      extraCanvases.push(extraCanvasRef2.current);
    }
    if (instanceCount >= 3 && extraCanvasRef3.current) {
      extraCanvases.push(extraCanvasRef3.current);
    }

    if (extraCanvases.length === 0) return;

    const currentSnapshot = adapterRef.current?.getState() ?? state;
    const spawned = extraCanvases.map((extraCanvas) => {
      const inst = new RiveCharacterAdapter({
        canvas: extraCanvas,
        container: extraCanvas.parentElement,
        assetUrl: '/assets/vidyaspark_newton.riv',
        wasmUrl: '/wasm/rive.wasm',
      });
      inst.applyCommand(currentSnapshot, 'multi-sync:init');
      void inst.initialize();
      return inst;
    });

    extraAdaptersRef.current = spawned;

    return () => {
      for (const inst of spawned) {
        inst.dispose();
      }
      if (extraAdaptersRef.current === spawned) {
        extraAdaptersRef.current = [];
      }
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [instanceCount]);

  // Initialize extensible Speech Viseme Scheduler
  useEffect(() => {
    const scheduler = new SpeechVisemeScheduler({
      onSample: (sample) => {
        setSpeechSample(sample);
        applyToAllAdapters(
          {
            mouthShape: sample.viseme,
            mouthOpen: Number(sample.mouthOpen.toFixed(2)),
            speaking: sample.speaking,
          },
          sample.mode === 'audio-synced' ? 'speech:audio-clock' : 'speech:simulated'
        );
      },
      onComplete: () => {
        setSpeechRunning(false);
      },
    });
    schedulerRef.current = scheduler;
    return () => {
      scheduler.dispose();
      schedulerRef.current = null;
    };
  }, [applyToAllAdapters]);

  useEffect(() => {
    schedulerRef.current?.setReducedMotion(state.reducedMotion);
  }, [state.reducedMotion]);

  const dispatchCommand = useCallback(
    (command: CharacterCommand, source = 'ui') => {
      if (command.reset) {
        clearDemoTimers();
        schedulerRef.current?.stop(false);
        setSpeechRunning(false);
        setSpeechSample(null);
        setActiveEventId(null);
        setActiveDemoId(null);
      }
      applyToAllAdapters(command, source);
    },
    [applyToAllAdapters, clearDemoTimers]
  );

  const handleStartSimulatedSpeech = useCallback((text: string) => {
    if (!text.trim()) return;
    setSpeechRunning(true);
    schedulerRef.current?.startSimulatedApproximation(text, 1);
  }, []);

  const handleStopSimulatedSpeech = useCallback(() => {
    schedulerRef.current?.stop(true);
    setSpeechRunning(false);
    setSpeechSample(null);
  }, []);

  const handleTriggerEducationalEvent = useCallback(
    (eventId: EducationalEventId, speakSample: boolean) => {
      clearDemoTimers();
      setActiveEventId(eventId);
      setActiveDemoId(null);
      const preset = educationalMapper.getPreset(eventId);
      applyToAllAdapters(preset.command, `edu:${eventId}`);
      if (speakSample && preset.sampleLine) {
        setSpeechRunning(true);
        schedulerRef.current?.startSimulatedApproximation(preset.sampleLine, 1);
      } else {
        schedulerRef.current?.stop(false);
        setSpeechRunning(false);
      }
    },
    [applyToAllAdapters, clearDemoTimers, educationalMapper]
  );

  const handleTriggerCompositionDemo = useCallback(
    (demoId: CompositionDemoId) => {
      clearDemoTimers();
      setActiveDemoId(demoId);
      setActiveEventId(null);
      const demo = COMPOSITION_DEMO_PRESETS[demoId];
      applyToAllAdapters(demo.command, `demo:${demoId}`);

      if (demo.sampleLine) {
        setSpeechRunning(true);
        schedulerRef.current?.startSimulatedApproximation(demo.sampleLine, 1);
      } else {
        schedulerRef.current?.stop(false);
        setSpeechRunning(false);
      }

      if (demo.pulseSequence && !state.reducedMotion) {
        for (const step of demo.pulseSequence) {
          const timerId = window.setTimeout(() => {
            applyToAllAdapters(step.command, `demo:${demoId}:pulse`);
          }, step.delayMs);
          demoTimersRef.current.push(timerId);
        }
      }
    },
    [applyToAllAdapters, clearDemoTimers, state.reducedMotion]
  );

  const handleApplyRawJson = useCallback(
    (raw: unknown): { valid: boolean; warnings: ProtocolWarning[]; error?: string } => {
      const adapter = adapterRef.current;
      if (!adapter) {
        return { valid: false, warnings: [], error: 'Runtime adapter is not initialized.' };
      }
      const res = applyToAllAdapters(raw as CharacterCommand, 'debug:custom-json');
      if (!res) {
        return { valid: false, warnings: [], error: 'Runtime adapter is not initialized.' };
      }
      return {
        valid: res.valid,
        warnings: res.warnings,
        error: res.valid ? undefined : res.warnings[0]?.reason,
      };
    },
    [applyToAllAdapters]
  );

  const handleTogglePause = useCallback(() => {
    const adapter = adapterRef.current;
    if (!adapter) return;
    if (metadata.paused) {
      adapter.resume();
      for (const extra of extraAdaptersRef.current) extra.resume();
    } else {
      adapter.pause('manual');
      for (const extra of extraAdaptersRef.current) extra.pause('manual');
    }
  }, [metadata.paused]);

  const assetSizeKb =
    metadata.assetBytes !== null ? `${(metadata.assetBytes / 1024).toFixed(0)} KB` : '—';

  return (
    <div className="vs-app">
      <header className="vs-header">
        <div className="vs-brand">
          <div className="vs-brand-mark" aria-hidden="true">
            VS
          </div>
          <div>
            <h1 className="vs-title">VidyaSpark Character Engine</h1>
            <p className="vs-subtitle">
              Sir Isaac Newton · 2.5D Interactive Rive Runtime &amp; Protocol Playground
            </p>
          </div>
        </div>

        <div className="vs-header-actions">
          <div className="vs-runtime-chip" title={`Engine: ${metadata.engine}`}>
            <span className={`vs-status-dot is-${metadata.status}`} />
            <span>
              {metadata.status === 'ready'
                ? `Rive WebGL2 · ${metadata.boundProperties.length}/19 bound · ${assetSizeKb}`
                : metadata.status === 'loading'
                  ? 'Loading .riv…'
                  : 'Runtime Error'}
            </span>
          </div>

          <button
            type="button"
            className={`vs-header-btn${state.reducedMotion ? ' is-active' : ''}`}
            aria-pressed={state.reducedMotion}
            onClick={() =>
              dispatchCommand({ reducedMotion: !state.reducedMotion }, 'a11y:reduced-motion')
            }
          >
            <Accessibility size={15} aria-hidden="true" />
            <span>Reduced Motion</span>
          </button>

          <button
            type="button"
            className="vs-header-btn"
            onClick={() => dispatchCommand({ reset: true }, 'header:reset')}
          >
            <RotateCcw size={15} aria-hidden="true" />
            <span>Reset</span>
          </button>
        </div>
      </header>

      <main className="vs-workspace">
        <div className="vs-left-col">
          <CharacterStage
            canvasRef={canvasRef}
            extraCanvasRef2={extraCanvasRef2}
            extraCanvasRef3={extraCanvasRef3}
            stageContainerRef={stageContainerRef}
            state={state}
            metadata={metadata}
            instanceCount={instanceCount}
            onInstanceCountChange={setInstanceCount}
            onPerfUpdate={handlePerfUpdate}
            onCommand={dispatchCommand}
            onTogglePause={handleTogglePause}
          />
        </div>

        <section className="vs-right-col" aria-label="Character control panels">
          <nav className="vs-tabs" role="tablist" aria-label="Control categories">
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'facial'}
              className={`vs-tab-btn${activeTab === 'facial' ? ' is-active' : ''}`}
              onClick={() => setActiveTab('facial')}
            >
              <Smile size={15} aria-hidden="true" />
              <span>Facial &amp; Speech</span>
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'body'}
              className={`vs-tab-btn${activeTab === 'body' ? ' is-active' : ''}`}
              onClick={() => setActiveTab('body')}
            >
              <ActivityIcon size={15} aria-hidden="true" />
              <span>Body &amp; Gestures</span>
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'educational'}
              className={`vs-tab-btn${activeTab === 'educational' ? ' is-active' : ''}`}
              onClick={() => setActiveTab('educational')}
            >
              <GraduationCap size={15} aria-hidden="true" />
              <span>Educational</span>
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === 'debug'}
              className={`vs-tab-btn${activeTab === 'debug' ? ' is-active' : ''}`}
              onClick={() => setActiveTab('debug')}
            >
              <Bug size={15} aria-hidden="true" />
              <span>Debug &amp; JSON</span>
            </button>
          </nav>

          <div className="vs-tab-body" role="tabpanel">
            {activeTab === 'facial' && (
              <FacialControlsPanel
                state={state}
                speechSample={speechSample}
                speechRunning={speechRunning}
                onCommand={dispatchCommand}
                onStartSimulatedSpeech={handleStartSimulatedSpeech}
                onStopSimulatedSpeech={handleStopSimulatedSpeech}
              />
            )}

            {activeTab === 'body' && (
              <BodyControlsPanel state={state} onCommand={dispatchCommand} />
            )}

            {activeTab === 'educational' && (
              <EducationalPanel
                activeEventId={activeEventId}
                activeDemoId={activeDemoId}
                onTriggerEducationalEvent={handleTriggerEducationalEvent}
                onTriggerCompositionDemo={handleTriggerCompositionDemo}
              />
            )}

            {activeTab === 'debug' && (
              <DebugPanel
                state={state}
                metadata={metadata}
                perf={perf}
                instanceCount={instanceCount}
                logs={logs}
                onApplyRawJson={handleApplyRawJson}
                onClearLogs={() => adapterRef.current?.clearLogs()}
              />
            )}
          </div>
        </section>
      </main>
    </div>
  );
};

export default App;
