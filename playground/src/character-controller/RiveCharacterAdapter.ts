import { Alignment, Fit, Layout, Rive, RuntimeLoader } from '@rive-app/webgl2';
import {
  applyCommandToState,
  createDefaultCharacterState,
  type CharacterCommand,
  type CharacterRuntimeMetadata,
  type CharacterState,
  type ICharacterRuntimeAdapter,
  type NormalizedCharacterCommand,
  type TransitionLogEntry,
  type ValidationResult,
  validateCharacterCommand,
} from './protocol';

export const RIVE_VIEWMODEL_CONTRACT = {
  artboardName: 'Artboard',
  stateMachineName: 'CharacterController',
  viewModelName: 'CharacterViewModel',
  enums: ['activity', 'emotion', 'gesture', 'mouthShape'] as const,
  numbers: [
    'lookX',
    'lookY',
    'headTurnX',
    'headTurnY',
    'headTilt',
    'bodyLean',
    'energy',
    'eyeOpen',
    'mouthOpen',
    'smileIntensity',
  ] as const,
  booleans: ['speaking', 'reducedMotion'] as const,
  triggers: ['celebrate', 'blink', 'reset'] as const,
} as const;

export const ALL_CONTRACT_PROPERTIES: readonly string[] = [
  ...RIVE_VIEWMODEL_CONTRACT.enums,
  ...RIVE_VIEWMODEL_CONTRACT.numbers,
  ...RIVE_VIEWMODEL_CONTRACT.booleans,
  ...RIVE_VIEWMODEL_CONTRACT.triggers,
];

export interface ViewModelEnumPropertyLike {
  value: string;
  values?: string[];
}

export interface ViewModelNumberPropertyLike {
  value: number;
}

export interface ViewModelBooleanPropertyLike {
  value: boolean;
}

export interface ViewModelTriggerPropertyLike {
  trigger(): void;
}

export interface ViewModelInstanceLike {
  name?: string;
  enum(path: string): ViewModelEnumPropertyLike | null;
  number(path: string): ViewModelNumberPropertyLike | null;
  boolean(path: string): ViewModelBooleanPropertyLike | null;
  trigger(path: string): ViewModelTriggerPropertyLike | null;
}

export interface RiveInstanceLike {
  readonly viewModelInstance: ViewModelInstanceLike | null;
  readonly stateMachineNames?: string[];
  resizeDrawingSurfaceToCanvas(customDevicePixelRatio?: number): void;
  play(): void;
  pause(): void;
  cleanup(): void;
}

export interface RiveFactoryParams {
  buffer: ArrayBuffer;
  canvas: HTMLCanvasElement;
  artboard: string;
  stateMachine: string;
  onLoad: () => void;
  onLoadError: (err: unknown) => void;
}

export type RiveInstanceFactory = (params: RiveFactoryParams) => RiveInstanceLike;

export interface RiveCharacterAdapterOptions {
  canvas: HTMLCanvasElement;
  container?: HTMLElement | null;
  assetUrl?: string;
  wasmUrl?: string;
  artboardName?: string;
  stateMachineName?: string;
  characterId?: string;
  maxLogs?: number;
  fetchAsset?: (url: string) => Promise<ArrayBuffer>;
  createRiveInstance?: RiveInstanceFactory;
  onStateChange?: (state: CharacterState) => void;
  onMetadataChange?: (metadata: CharacterRuntimeMetadata) => void;
  onLog?: (logs: TransitionLogEntry[]) => void;
}

let wasmConfigured = false;

function ensureLocalWasmConfigured(wasmUrl: string): void {
  if (wasmConfigured) return;
  try {
    RuntimeLoader.setWasmUrl(wasmUrl);
    wasmConfigured = true;
  } catch {
    // Ignore in test environments where RuntimeLoader is mocked or unavailable
  }
}

const assetBufferCache = new Map<string, Promise<ArrayBuffer>>();

function fetchCachedAssetBuffer(url: string): Promise<ArrayBuffer> {
  let pending = assetBufferCache.get(url);
  if (!pending) {
    pending = fetch(url).then((res) => {
      if (!res.ok) {
        assetBufferCache.delete(url);
        throw new Error(`HTTP ${res.status} loading ${url}`);
      }
      return res.arrayBuffer();
    });
    assetBufferCache.set(url, pending);
  }
  return pending.then((buf) => buf.slice(0));
}

function defaultCreateRiveInstance(params: RiveFactoryParams): RiveInstanceLike {
  return new Rive({
    buffer: params.buffer,
    canvas: params.canvas,
    artboard: params.artboard,
    stateMachine: params.stateMachine,
    autoplay: true,
    autoBind: true,
    useOffscreenRenderer: true,
    layout: new Layout({
      fit: Fit.Contain,
      alignment: Alignment.Center,
    }),
    onLoad: params.onLoad,
    onLoadError: params.onLoadError,
  }) as unknown as RiveInstanceLike;
}

function formatClockTime(date = new Date()): string {
  return date.toTimeString().slice(0, 8);
}

function summarizeCommand(cmd: NormalizedCharacterCommand): string {
  const parts: string[] = [];
  if (cmd.reset) parts.push('RESET');
  if (cmd.activity !== undefined) parts.push(`activity=${cmd.activity}`);
  if (cmd.emotion !== undefined) parts.push(`emotion=${cmd.emotion}`);
  if (cmd.gesture !== undefined) parts.push(`gesture=${cmd.gesture}`);
  if (cmd.mouthShape !== undefined) parts.push(`mouthShape=${cmd.mouthShape}`);
  if (cmd.lookX !== undefined || cmd.lookY !== undefined) {
    parts.push(`gaze=(${cmd.lookX ?? '·'},${cmd.lookY ?? '·'})`);
  }
  if (cmd.headTurnX !== undefined || cmd.headTurnY !== undefined || cmd.headTilt !== undefined) {
    parts.push(`head=(${cmd.headTurnX ?? '·'},${cmd.headTurnY ?? '·'},tilt:${cmd.headTilt ?? '·'})`);
  }
  if (cmd.bodyLean !== undefined) parts.push(`bodyLean=${cmd.bodyLean}`);
  if (cmd.energy !== undefined) parts.push(`energy=${cmd.energy}`);
  if (cmd.eyeOpen !== undefined) parts.push(`eyeOpen=${cmd.eyeOpen}`);
  if (cmd.mouthOpen !== undefined) parts.push(`mouthOpen=${cmd.mouthOpen}`);
  if (cmd.smileIntensity !== undefined) parts.push(`smile=${cmd.smileIntensity}`);
  if (cmd.speaking !== undefined) parts.push(`speaking=${cmd.speaking}`);
  if (cmd.reducedMotion !== undefined) parts.push(`reducedMotion=${cmd.reducedMotion}`);
  if (cmd.blink) parts.push('trigger:blink');
  if (cmd.celebrate) parts.push('trigger:celebrate');
  return parts.length > 0 ? parts.join(' · ') : 'no-op';
}

/**
 * Concrete Rive WebGL2 adapter translating technology-independent CharacterCommands
 * directly onto the live `CharacterViewModel` Data Binding instance inside
 * `vidyaspark_newton.riv`.
 */
export class RiveCharacterAdapter implements ICharacterRuntimeAdapter {
  private readonly canvas: HTMLCanvasElement;
  private readonly container: HTMLElement | null;
  private readonly assetUrl: string;
  private readonly wasmUrl: string;
  private readonly artboardName: string;
  private readonly stateMachineName: string;
  private readonly maxLogs: number;
  private readonly fetchAsset: (url: string) => Promise<ArrayBuffer>;
  private readonly createRiveInstance: RiveInstanceFactory;

  private rive: RiveInstanceLike | null = null;
  private state: CharacterState;
  private metadata: CharacterRuntimeMetadata;
  private logs: TransitionLogEntry[] = [];
  private nextLogId = 1;
  private disposed = false;

  private manualPaused = false;
  private hiddenPaused = false;
  private offscreenPaused = false;

  private resizeObserver: ResizeObserver | null = null;
  private intersectionObserver: IntersectionObserver | null = null;
  private visibilityHandler: (() => void) | null = null;

  private onStateChange?: (state: CharacterState) => void;
  private onMetadataChange?: (metadata: CharacterRuntimeMetadata) => void;
  private onLog?: (logs: TransitionLogEntry[]) => void;

  constructor(options: RiveCharacterAdapterOptions) {
    this.canvas = options.canvas;
    this.container = options.container ?? options.canvas.parentElement;
    this.assetUrl = options.assetUrl ?? '/assets/vidyaspark_newton.riv';
    this.wasmUrl = options.wasmUrl ?? '/wasm/rive.wasm';
    this.artboardName = options.artboardName ?? RIVE_VIEWMODEL_CONTRACT.artboardName;
    this.stateMachineName = options.stateMachineName ?? RIVE_VIEWMODEL_CONTRACT.stateMachineName;
    this.maxLogs = options.maxLogs ?? 80;
    this.createRiveInstance = options.createRiveInstance ?? defaultCreateRiveInstance;
    this.fetchAsset = options.fetchAsset ?? fetchCachedAssetBuffer;

    this.onStateChange = options.onStateChange;
    this.onMetadataChange = options.onMetadataChange;
    this.onLog = options.onLog;

    this.state = createDefaultCharacterState(options.characterId ?? 'newton');
    this.metadata = {
      engine: '@rive-app/webgl2',
      assetUrl: this.assetUrl,
      assetBytes: null,
      loadTimeMs: null,
      artboardName: this.artboardName,
      stateMachineName: this.stateMachineName,
      viewModelName: RIVE_VIEWMODEL_CONTRACT.viewModelName,
      boundProperties: [],
      missingProperties: [],
      paused: false,
      pauseReason: null,
      status: 'idle',
      lastError: null,
    };
  }

  async initialize(): Promise<void> {
    if (this.disposed) return;

    const initStart = typeof performance !== 'undefined' ? performance.now() : Date.now();
    this.updateMetadata({ status: 'loading', lastError: null, loadTimeMs: null });
    ensureLocalWasmConfigured(this.wasmUrl);
    this.attachLifecycleObservers();

    try {
      const buffer = await this.fetchAsset(this.assetUrl);
      if (this.disposed) return;

      this.updateMetadata({ assetBytes: buffer.byteLength });

      await new Promise<void>((resolve, reject) => {
        let settled = false;
        const finishOk = () => {
          if (settled) return;
          settled = true;
          resolve();
        };
        const finishErr = (err: unknown) => {
          if (settled) return;
          settled = true;
          reject(err);
        };

        this.rive = this.createRiveInstance({
          buffer,
          canvas: this.canvas,
          artboard: this.artboardName,
          stateMachine: this.stateMachineName,
          onLoad: () => {
            if (this.disposed) {
              finishOk();
              return;
            }
            try {
              this.rive?.resizeDrawingSurfaceToCanvas();
              this.inspectAndSyncBindings();
              this.syncPauseState();
              const elapsed =
                (typeof performance !== 'undefined' ? performance.now() : Date.now()) - initStart;
              this.updateMetadata({
                status: 'ready',
                lastError: null,
                loadTimeMs: Number(elapsed.toFixed(1)),
              });
              finishOk();
            } catch (err) {
              const msg = err instanceof Error ? err.message : String(err);
              this.updateMetadata({ status: 'error', lastError: msg });
              finishErr(err);
            }
          },
          onLoadError: (err) => {
            const msg =
              err instanceof Error
                ? err.message
                : typeof err === 'string'
                  ? err
                  : 'Rive runtime failed to load .riv asset.';
            this.updateMetadata({ status: 'error', lastError: msg });
            finishErr(new Error(msg));
          },
        });
      });
    } catch (err) {
      if (this.disposed) return;
      const msg = err instanceof Error ? err.message : String(err);
      this.updateMetadata({ status: 'error', lastError: msg });
    }
  }

  applyCommand(command: CharacterCommand, source = 'api'): ValidationResult {
    const result = validateCharacterCommand(command, this.state);
    if (!result.valid) {
      this.recordLog(source, result.command, result.warnings);
      return result;
    }

    const nextState = applyCommandToState(this.state, result.command);
    this.state = nextState;

    this.pushCommandToViewModel(result.command, nextState);
    this.recordLog(source, result.command, result.warnings);
    this.onStateChange?.({ ...this.state });

    return result;
  }

  getState(): CharacterState {
    return { ...this.state };
  }

  getMetadata(): CharacterRuntimeMetadata {
    return {
      ...this.metadata,
      boundProperties: [...this.metadata.boundProperties],
      missingProperties: [...this.metadata.missingProperties],
    };
  }

  getLogs(): TransitionLogEntry[] {
    return [...this.logs];
  }

  clearLogs(): void {
    this.logs = [];
    this.onLog?.([]);
  }

  pause(reason = 'manual'): void {
    if (reason === 'manual') {
      this.manualPaused = true;
    }
    this.syncPauseState();
  }

  resume(): void {
    this.manualPaused = false;
    this.syncPauseState();
  }

  dispose(): void {
    if (this.disposed) return;
    this.disposed = true;

    this.resizeObserver?.disconnect();
    this.resizeObserver = null;

    this.intersectionObserver?.disconnect();
    this.intersectionObserver = null;

    if (this.visibilityHandler && typeof document !== 'undefined') {
      document.removeEventListener('visibilitychange', this.visibilityHandler);
      this.visibilityHandler = null;
    }

    try {
      this.rive?.cleanup();
    } catch {
      // Ignore cleanup errors during teardown
    }
    this.rive = null;
  }

  private inspectAndSyncBindings(): void {
    const vmi = this.rive?.viewModelInstance ?? null;
    const bound: string[] = [];
    const missing: string[] = [];

    if (vmi) {
      for (const name of RIVE_VIEWMODEL_CONTRACT.enums) {
        if (vmi.enum(name)) bound.push(name);
        else missing.push(name);
      }
      for (const name of RIVE_VIEWMODEL_CONTRACT.numbers) {
        if (vmi.number(name)) bound.push(name);
        else missing.push(name);
      }
      for (const name of RIVE_VIEWMODEL_CONTRACT.booleans) {
        if (vmi.boolean(name)) bound.push(name);
        else missing.push(name);
      }
      for (const name of RIVE_VIEWMODEL_CONTRACT.triggers) {
        if (vmi.trigger(name)) bound.push(name);
        else missing.push(name);
      }
    } else {
      missing.push(...ALL_CONTRACT_PROPERTIES);
    }

    const detectedStateMachines = this.rive?.stateMachineNames;
    this.updateMetadata({
      boundProperties: bound,
      missingProperties: missing,
      stateMachineName:
        detectedStateMachines && detectedStateMachines.length > 0
          ? detectedStateMachines[0]
          : this.stateMachineName,
      viewModelName: vmi ? (vmi.name || RIVE_VIEWMODEL_CONTRACT.viewModelName) : null,
    });

    if (vmi) {
      this.syncFullStateToViewModel(vmi, this.state);
    }
  }

  private syncFullStateToViewModel(vmi: ViewModelInstanceLike, st: CharacterState): void {
    const motionScale = st.reducedMotion ? 0.5 : 1;

    this.writeEnum(vmi, 'activity', st.activity);
    this.writeEnum(vmi, 'emotion', st.emotion);
    this.writeEnum(vmi, 'gesture', st.gesture);
    this.writeEnum(vmi, 'mouthShape', st.mouthShape);

    this.writeNumber(vmi, 'lookX', st.lookX);
    this.writeNumber(vmi, 'lookY', st.lookY);
    this.writeNumber(vmi, 'headTurnX', st.headTurnX * motionScale);
    this.writeNumber(vmi, 'headTurnY', st.headTurnY * motionScale);
    this.writeNumber(vmi, 'headTilt', st.headTilt * motionScale);
    this.writeNumber(vmi, 'bodyLean', st.bodyLean * motionScale);
    this.writeNumber(vmi, 'energy', st.reducedMotion ? Math.min(st.energy, 0.35) : st.energy);
    this.writeNumber(vmi, 'eyeOpen', st.eyeOpen);
    this.writeNumber(vmi, 'mouthOpen', st.reducedMotion ? st.mouthOpen * 0.65 : st.mouthOpen);
    this.writeNumber(vmi, 'smileIntensity', st.smileIntensity);

    this.writeBoolean(vmi, 'speaking', st.speaking);
    this.writeBoolean(vmi, 'reducedMotion', st.reducedMotion);
  }

  private pushCommandToViewModel(cmd: NormalizedCharacterCommand, st: CharacterState): void {
    const vmi = this.rive?.viewModelInstance ?? null;
    if (!vmi) return;

    if (cmd.reset) {
      this.fireTrigger(vmi, 'reset');
      this.syncFullStateToViewModel(vmi, st);
      return;
    }

    if (cmd.reducedMotion !== undefined) {
      // Reduced motion rescales active continuous channels, so resync full state cleanly
      this.syncFullStateToViewModel(vmi, st);
    } else {
      const motionScale = st.reducedMotion ? 0.5 : 1;

      if (cmd.activity !== undefined) this.writeEnum(vmi, 'activity', st.activity);
      if (cmd.emotion !== undefined) this.writeEnum(vmi, 'emotion', st.emotion);
      if (cmd.gesture !== undefined) this.writeEnum(vmi, 'gesture', st.gesture);
      if (cmd.mouthShape !== undefined) this.writeEnum(vmi, 'mouthShape', st.mouthShape);

      if (cmd.lookX !== undefined) this.writeNumber(vmi, 'lookX', st.lookX);
      if (cmd.lookY !== undefined) this.writeNumber(vmi, 'lookY', st.lookY);
      if (cmd.headTurnX !== undefined) this.writeNumber(vmi, 'headTurnX', st.headTurnX * motionScale);
      if (cmd.headTurnY !== undefined) this.writeNumber(vmi, 'headTurnY', st.headTurnY * motionScale);
      if (cmd.headTilt !== undefined) this.writeNumber(vmi, 'headTilt', st.headTilt * motionScale);
      if (cmd.bodyLean !== undefined) this.writeNumber(vmi, 'bodyLean', st.bodyLean * motionScale);
      if (cmd.energy !== undefined) {
        this.writeNumber(vmi, 'energy', st.reducedMotion ? Math.min(st.energy, 0.35) : st.energy);
      }
      if (cmd.eyeOpen !== undefined) this.writeNumber(vmi, 'eyeOpen', st.eyeOpen);
      if (cmd.mouthOpen !== undefined) {
        this.writeNumber(vmi, 'mouthOpen', st.reducedMotion ? st.mouthOpen * 0.65 : st.mouthOpen);
      }
      if (cmd.smileIntensity !== undefined) this.writeNumber(vmi, 'smileIntensity', st.smileIntensity);
      if (cmd.speaking !== undefined) this.writeBoolean(vmi, 'speaking', st.speaking);
    }

    if (cmd.blink) this.fireTrigger(vmi, 'blink');
    if (cmd.celebrate) this.fireTrigger(vmi, 'celebrate');
  }

  private writeEnum(vmi: ViewModelInstanceLike, name: string, value: string): void {
    const prop = vmi.enum(name);
    if (!prop) return;
    try {
      prop.value = value;
    } catch (err) {
      const msg = err instanceof Error ? err.message : String(err);
      this.updateMetadata({ lastError: `Enum "${name}" rejected value "${value}": ${msg}` });
    }
  }

  private writeNumber(vmi: ViewModelInstanceLike, name: string, value: number): void {
    const prop = vmi.number(name);
    if (!prop) return;
    prop.value = value;
  }

  private writeBoolean(vmi: ViewModelInstanceLike, name: string, value: boolean): void {
    const prop = vmi.boolean(name);
    if (!prop) return;
    prop.value = value;
  }

  private fireTrigger(vmi: ViewModelInstanceLike, name: string): void {
    const prop = vmi.trigger(name);
    if (!prop) return;
    prop.trigger();
  }

  private attachLifecycleObservers(): void {
    const resizeTarget = this.canvas.parentElement ?? this.container;
    if (typeof ResizeObserver !== 'undefined' && resizeTarget) {
      let lastW = 0;
      let lastH = 0;
      this.resizeObserver = new ResizeObserver(() => {
        if (this.disposed) return;
        const w = this.canvas.clientWidth;
        const h = this.canvas.clientHeight;
        if (w > 0 && h > 0 && (w !== lastW || h !== lastH)) {
          lastW = w;
          lastH = h;
          this.rive?.resizeDrawingSurfaceToCanvas();
        }
      });
      this.resizeObserver.observe(resizeTarget);
    }

    if (typeof IntersectionObserver !== 'undefined' && this.container) {
      this.intersectionObserver = new IntersectionObserver(
        (entries) => {
          const entry = entries[0];
          if (!entry) return;
          this.offscreenPaused = !entry.isIntersecting;
          this.syncPauseState();
        },
        { threshold: 0.05 }
      );
      this.intersectionObserver.observe(this.container);
    }

    if (typeof document !== 'undefined') {
      this.visibilityHandler = () => {
        this.hiddenPaused = document.hidden;
        this.syncPauseState();
      };
      document.addEventListener('visibilitychange', this.visibilityHandler);
    }
  }

  private syncPauseState(): void {
    const shouldPause = this.manualPaused || this.hiddenPaused || this.offscreenPaused;
    const reason = this.manualPaused
      ? 'manual'
      : this.hiddenPaused
        ? 'tab-hidden'
        : this.offscreenPaused
          ? 'offscreen'
          : null;

    if (this.rive) {
      if (shouldPause) {
        this.rive.pause();
      } else {
        this.rive.play();
      }
    }

    if (this.metadata.paused !== shouldPause || this.metadata.pauseReason !== reason) {
      this.updateMetadata({ paused: shouldPause, pauseReason: reason });
    }
  }

  private updateMetadata(patch: Partial<CharacterRuntimeMetadata>): void {
    this.metadata = {
      ...this.metadata,
      ...patch,
    };
    this.onMetadataChange?.(this.getMetadata());
  }

  private recordLog(
    source: string,
    command: NormalizedCharacterCommand,
    warnings: ValidationResult['warnings']
  ): void {
    const entry: TransitionLogEntry = {
      id: this.nextLogId++,
      timestamp: formatClockTime(),
      source,
      summary: summarizeCommand(command),
      command,
      warnings,
    };
    this.logs = [entry, ...this.logs].slice(0, this.maxLogs);
    this.onLog?.([...this.logs]);
  }
}
