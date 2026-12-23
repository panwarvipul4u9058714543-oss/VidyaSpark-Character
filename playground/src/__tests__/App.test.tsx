import { describe, expect, it, vi, beforeEach } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import '@testing-library/jest-dom';
import App from '../App';

// Mock @rive-app/webgl2 so jsdom tests run without WebGL2 canvas context
vi.mock('@rive-app/webgl2', () => ({
  Alignment: { Center: 'center' },
  Fit: { Contain: 'contain' },
  Layout: class Layout {
    constructor(public config: unknown) {}
  },
  RuntimeLoader: {
    setWasmUrl: vi.fn(),
  },
  Rive: class MockRive {
    viewModelInstance = {
      name: 'Default',
      enum: () => ({ value: 'neutral' }),
      number: () => ({ value: 0 }),
      boolean: () => ({ value: false }),
      trigger: () => ({ trigger: vi.fn() }),
    };
    stateMachineNames = ['CharacterController'];
    constructor(params: { onLoad?: () => void }) {
      queueMicrotask(() => params.onLoad?.());
    }
    resizeDrawingSurfaceToCanvas = vi.fn();
    play = vi.fn();
    pause = vi.fn();
    cleanup = vi.fn();
  },
}));

describe('VidyaSpark Interactive Character Playground UI', () => {
  beforeEach(() => {
    globalThis.fetch = vi.fn(async () => ({
      ok: true,
      arrayBuffer: async () => new ArrayBuffer(102400),
    })) as unknown as typeof fetch;
  });

  it('renders stage, facial controls, body controls, educational events, and debug JSON panel', async () => {
    render(<App />);

    expect(screen.getByText('VidyaSpark Character Engine')).toBeInTheDocument();
    expect(await screen.findByText(/19\/19 bound/i)).toBeInTheDocument();
    expect(screen.getByText('Facial Expression (Emotion)')).toBeInTheDocument();
    expect(screen.getByText('Simulated Speech Approximation:')).toBeInTheDocument();

    // Toggle Multi-character 3× instances and verify 3 canvases mount
    fireEvent.click(screen.getByRole('button', { name: '3×' }));
    expect(screen.getByText('#2 Synced')).toBeInTheDocument();
    expect(screen.getByText('#3 Synced')).toBeInTheDocument();
    expect(document.querySelectorAll('canvas')).toHaveLength(3);
    fireEvent.click(screen.getByRole('button', { name: '1×' }));
    expect(document.querySelectorAll('canvas')).toHaveLength(1);

    // Switch to Body & Gestures tab
    fireEvent.click(screen.getByRole('tab', { name: /Body & Gestures/i }));
    expect(screen.getByText('Activity State (BaseBodyLayer)')).toBeInTheDocument();
    expect(screen.getByText('Arm & Hand Gesture (GestureLayer)')).toBeInTheDocument();

    // Switch to Educational tab
    fireEvent.click(screen.getByRole('tab', { name: /Educational/i }));
    expect(screen.getByText(/11 VidyaSpark Educational Events/i)).toBeInTheDocument();
    expect(screen.getByText(/5 Simultaneous Behavior Composition Demos/i)).toBeInTheDocument();
    expect(screen.getByText('Student Entered Lesson')).toBeInTheDocument();
    expect(screen.getByText('Speaking + Pointing Right')).toBeInTheDocument();

    // Trigger an educational event and check Debug & JSON tab reflects it
    fireEvent.click(screen.getByText('Difficult Problem Solved'));
    fireEvent.click(screen.getByRole('tab', { name: /Debug & JSON/i }));
    expect(screen.getByText(/Character Behavior Protocol JSON/i)).toBeInTheDocument();
    const codeBlock = screen.getByLabelText('Live character behavior protocol JSON');
    expect(codeBlock.textContent).toContain('"activity": "celebrating"');
    expect(codeBlock.textContent).toContain('"gesture": "fist_pump"');
  });
});
