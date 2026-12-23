import type { CharacterCommand } from './protocol';

/**
 * Canonical 11 Pedagogical / Educational Events in VidyaSpark AI Tutoring Sessions.
 */
export const EDUCATIONAL_EVENTS = [
  'student_entered_lesson',
  'question_asked',
  'student_thinking',
  'correct_answer',
  'incorrect_answer',
  'hint_requested',
  'ai_explaining',
  'simulation_started',
  'concept_understood',
  'difficult_problem_solved',
  'lesson_completed',
] as const;

export type EducationalEventId = (typeof EDUCATIONAL_EVENTS)[number];

export interface EducationalEventPreset {
  id: EducationalEventId;
  label: string;
  category: 'session' | 'assessment' | 'instruction' | 'milestone';
  description: string;
  sampleLine: string;
  command: CharacterCommand;
}

/**
 * 5 Simultaneous Behavior Composition Demonstrations proving multi-layer
 * non-colliding character control (speech + gestures + gaze + eyelids + emotion).
 */
export const COMPOSITION_DEMOS = [
  'speaking_pointing_right',
  'thinking_blinking',
  'listening_nodding',
  'explaining_looking_up',
  'smiling_approving_gesture',
] as const;

export type CompositionDemoId = (typeof COMPOSITION_DEMOS)[number];

export interface CompositionDemoPreset {
  id: CompositionDemoId;
  label: string;
  layersActive: string[];
  description: string;
  sampleLine?: string;
  command: CharacterCommand;
  /** Optional follow-up pulse sequence for dynamic multi-layer showcase (e.g. nodding/blinking) */
  pulseSequence?: Array<{ delayMs: number; command: CharacterCommand }>;
}

export const DEFAULT_EDUCATIONAL_EVENT_PRESETS: Record<EducationalEventId, EducationalEventPreset> = {
  student_entered_lesson: {
    id: 'student_entered_lesson',
    label: 'Student Entered Lesson',
    category: 'session',
    description: 'Warm welcoming entrance with an approachable wave and direct eye contact.',
    sampleLine: 'Welcome! Let us explore the laws of motion together.',
    command: {
      activity: 'entering',
      emotion: 'happy',
      gesture: 'wave',
      gaze: { target: 'camera', x: 0, y: 0 },
      headTurnX: 0.08,
      headTurnY: 0.05,
      headTilt: 0.12,
      bodyLean: 0.15,
      energy: 0.72,
      eyeOpen: 1,
      smileIntensity: 0.78,
      speaking: false,
      mouthShape: 'smile',
      mouthOpen: 0.12,
    },
  },
  question_asked: {
    id: 'question_asked',
    label: 'Question Asked',
    category: 'instruction',
    description: 'Attentive listening posture with curious head tilt and open focus on the student.',
    sampleLine: 'Ah, a splendid question — tell me what you noticed.',
    command: {
      activity: 'listening',
      emotion: 'curious',
      gesture: 'open_palm',
      gaze: { target: 'user', x: 0.04, y: 0.06 },
      headTurnX: -0.1,
      headTurnY: 0.06,
      headTilt: 0.28,
      bodyLean: 0.25,
      energy: 0.58,
      eyeOpen: 0.96,
      smileIntensity: 0.25,
      speaking: false,
      mouthShape: 'neutral',
      mouthOpen: 0,
    },
  },
  student_thinking: {
    id: 'student_thinking',
    label: 'Student Thinking',
    category: 'session',
    description: 'Calm, patient thinking posture with hand on chin giving the learner space.',
    sampleLine: 'Take your time — observe how the forces balance.',
    command: {
      activity: 'thinking',
      emotion: 'thinking',
      gesture: 'hand_on_chin',
      gaze: { target: 'custom', x: -0.25, y: 0.22 },
      headTurnX: -0.22,
      headTurnY: 0.12,
      headTilt: -0.18,
      bodyLean: -0.05,
      energy: 0.35,
      eyeOpen: 0.85,
      smileIntensity: 0.1,
      speaking: false,
      mouthShape: 'neutral',
      mouthOpen: 0,
    },
  },
  correct_answer: {
    id: 'correct_answer',
    label: 'Correct Answer',
    category: 'assessment',
    description: 'Warm, encouraging praise with thumbs-up approval and bright smile.',
    sampleLine: 'Brilliant deduction! You nailed the exact relationship.',
    command: {
      activity: 'encouraging',
      emotion: 'proud',
      gesture: 'thumbs_up',
      gaze: { target: 'camera', x: 0, y: 0.05 },
      headTurnX: 0.05,
      headTurnY: 0.1,
      headTilt: 0.15,
      bodyLean: 0.2,
      energy: 0.82,
      eyeOpen: 1,
      smileIntensity: 0.9,
      speaking: false,
      mouthShape: 'smile',
      mouthOpen: 0.22,
    },
  },
  incorrect_answer: {
    id: 'incorrect_answer',
    label: 'Incorrect Answer',
    category: 'assessment',
    description: 'Supportive, non-judgmental gentle correction inviting a second look.',
    sampleLine: 'Almost there! Let us check the direction of that force once more.',
    command: {
      activity: 'encouraging',
      emotion: 'gentle_correction',
      gesture: 'encourage',
      gaze: { target: 'user', x: 0, y: -0.04 },
      headTurnX: -0.12,
      headTurnY: -0.06,
      headTilt: 0.22,
      bodyLean: 0.18,
      energy: 0.45,
      eyeOpen: 0.9,
      smileIntensity: 0.35,
      speaking: false,
      mouthShape: 'speak_slight',
      mouthOpen: 0.08,
    },
  },
  hint_requested: {
    id: 'hint_requested',
    label: 'Hint Requested',
    category: 'instruction',
    description: 'Insightful "aha" hint posture highlighting a key clue with finger raised.',
    sampleLine: 'Here is a small clue — watch what happens to acceleration when mass doubles.',
    command: {
      activity: 'explaining',
      emotion: 'realization',
      gesture: 'point_up',
      gaze: { target: 'custom', x: 0.18, y: 0.35 },
      headTurnX: 0.14,
      headTurnY: 0.16,
      headTilt: -0.14,
      bodyLean: 0.15,
      energy: 0.7,
      eyeOpen: 1,
      smileIntensity: 0.55,
      speaking: true,
      mouthShape: 'ee',
      mouthOpen: 0.35,
    },
  },
  ai_explaining: {
    id: 'ai_explaining',
    label: 'AI Explaining',
    category: 'instruction',
    description: 'Active speaking and conceptual explanation with expressive demonstration gesture.',
    sampleLine: 'Force equals mass times acceleration — notice how every push changes velocity.',
    command: {
      activity: 'explaining',
      emotion: 'focused',
      gesture: 'demonstrate_idea',
      gaze: { target: 'camera', x: 0.05, y: 0 },
      headTurnX: 0.12,
      headTurnY: 0.02,
      headTilt: 0.08,
      bodyLean: 0.2,
      energy: 0.68,
      eyeOpen: 0.98,
      smileIntensity: 0.32,
      speaking: true,
      mouthShape: 'aa',
      mouthOpen: 0.45,
    },
  },
  simulation_started: {
    id: 'simulation_started',
    label: 'Simulation Started',
    category: 'instruction',
    description: 'Directs learner attention toward the interactive simulation canvas.',
    sampleLine: 'Watch the simulation closely as gravity pulls the apple downward!',
    command: {
      activity: 'explaining',
      emotion: 'excited',
      gesture: 'point_right',
      gaze: { target: 'simulation', x: 0.55, y: 0.45 },
      headTurnX: 0.48,
      headTurnY: 0.24,
      headTilt: 0.06,
      bodyLean: 0.18,
      energy: 0.78,
      eyeOpen: 1,
      smileIntensity: 0.65,
      speaking: false,
      mouthShape: 'oo',
      mouthOpen: 0.25,
    },
  },
  concept_understood: {
    id: 'concept_understood',
    label: 'Concept Understood',
    category: 'milestone',
    description: 'Joyful realization and affirmation when the student grasps a core concept.',
    sampleLine: 'Aha! You see it clearly now — everything clicks into place!',
    command: {
      activity: 'encouraging',
      emotion: 'realization',
      gesture: 'present_object',
      gaze: { target: 'camera', x: 0, y: 0.08 },
      headTurnX: 0.06,
      headTurnY: 0.12,
      headTilt: 0.14,
      bodyLean: 0.22,
      energy: 0.8,
      eyeOpen: 1,
      smileIntensity: 0.82,
      speaking: false,
      mouthShape: 'smile',
      mouthOpen: 0.18,
    },
  },
  difficult_problem_solved: {
    id: 'difficult_problem_solved',
    label: 'Difficult Problem Solved',
    category: 'milestone',
    description: 'High-energy triumphant fist pump and celebration burst for cracking a tough challenge.',
    sampleLine: 'Magnificent work! You conquered one of the toughest problems in physics!',
    command: {
      activity: 'celebrating',
      emotion: 'excited',
      gesture: 'fist_pump',
      gaze: { target: 'camera', x: 0, y: 0.12 },
      headTurnX: 0,
      headTurnY: 0.16,
      headTilt: -0.1,
      bodyLean: 0.12,
      energy: 0.95,
      eyeOpen: 1,
      smileIntensity: 0.96,
      celebrate: true,
      speaking: false,
      mouthShape: 'aa',
      mouthOpen: 0.55,
    },
  },
  lesson_completed: {
    id: 'lesson_completed',
    label: 'Lesson Completed',
    category: 'milestone',
    description: 'Proud farewell wave celebrating completion of the lesson module.',
    sampleLine: 'Splendid session! Carry your curiosity into our next discovery.',
    command: {
      activity: 'celebrating',
      emotion: 'proud',
      gesture: 'wave',
      gaze: { target: 'camera', x: 0, y: 0.04 },
      headTurnX: 0.1,
      headTurnY: 0.08,
      headTilt: 0.16,
      bodyLean: 0.1,
      energy: 0.85,
      eyeOpen: 1,
      smileIntensity: 0.92,
      celebrate: true,
      speaking: false,
      mouthShape: 'smile',
      mouthOpen: 0.2,
    },
  },
};

export const COMPOSITION_DEMO_PRESETS: Record<CompositionDemoId, CompositionDemoPreset> = {
  speaking_pointing_right: {
    id: 'speaking_pointing_right',
    label: 'Speaking + Pointing Right',
    layersActive: ['BaseBody', 'HeadPerspective', 'EyeGaze', 'Emotion', 'SpeechViseme', 'Gesture'],
    description: 'Simultaneous viseme lip movement while arm points right and head/eyes orient toward the diagram.',
    sampleLine: 'Look right here at the velocity vector as it increases every second.',
    command: {
      activity: 'explaining',
      emotion: 'encouraging',
      gesture: 'point_right',
      lookX: 0.55,
      lookY: 0.08,
      headTurnX: 0.42,
      headTurnY: 0.06,
      headTilt: 0.08,
      bodyLean: 0.18,
      energy: 0.72,
      eyeOpen: 0.98,
      smileIntensity: 0.55,
      speaking: true,
      mouthShape: 'aa',
      mouthOpen: 0.42,
    },
  },
  thinking_blinking: {
    id: 'thinking_blinking',
    label: 'Thinking + Blinking',
    layersActive: ['BaseBody', 'HeadPerspective', 'HeadGesture', 'EyeGaze', 'EyelidBlink', 'Emotion', 'Gesture'],
    description: 'Deep contemplation pose with hand on chin while firing an independent eyelid blink.',
    command: {
      activity: 'thinking',
      emotion: 'thinking',
      gesture: 'hand_on_chin',
      lookX: -0.35,
      lookY: 0.3,
      headTurnX: -0.28,
      headTurnY: 0.14,
      headTilt: -0.22,
      bodyLean: -0.08,
      energy: 0.35,
      eyeOpen: 0.88,
      smileIntensity: 0.05,
      speaking: false,
      mouthShape: 'neutral',
      mouthOpen: 0,
      blink: true,
    },
    pulseSequence: [
      { delayMs: 650, command: { blink: true } },
    ],
  },
  listening_nodding: {
    id: 'listening_nodding',
    label: 'Listening + Nodding',
    layersActive: ['BaseBody', 'HeadPerspective', 'HeadGesture', 'EyeGaze', 'Emotion', 'Gesture'],
    description: 'Attentive listening posture combined with a gentle rhythmic approving head nod.',
    command: {
      activity: 'listening',
      emotion: 'listening',
      gesture: 'relaxed',
      lookX: 0,
      lookY: 0.02,
      headTurnX: 0.05,
      headTurnY: -0.26,
      headTilt: 0.12,
      bodyLean: 0.24,
      energy: 0.52,
      eyeOpen: 0.96,
      smileIntensity: 0.4,
      speaking: false,
      mouthShape: 'smile',
      mouthOpen: 0,
    },
    pulseSequence: [
      { delayMs: 280, command: { headTurnY: 0.14 } },
      { delayMs: 560, command: { headTurnY: -0.24 } },
      { delayMs: 840, command: { headTurnY: 0.06 } },
    ],
  },
  explaining_looking_up: {
    id: 'explaining_looking_up',
    label: 'Explaining + Looking Up at Simulation',
    layersActive: ['BaseBody', 'HeadPerspective', 'EyeGaze', 'Emotion', 'SpeechViseme', 'Gesture'],
    description: 'Upward 2.5D head pitch and high upward gaze while explaining and gesturing upward.',
    sampleLine: 'Observe the pendulum arc at the top of the simulation screen.',
    command: {
      activity: 'explaining',
      emotion: 'curious',
      gesture: 'point_up',
      lookX: 0.2,
      lookY: 0.82,
      headTurnX: 0.16,
      headTurnY: 0.68,
      headTilt: -0.1,
      bodyLean: 0.14,
      energy: 0.68,
      eyeOpen: 1,
      smileIntensity: 0.42,
      speaking: true,
      mouthShape: 'oo',
      mouthOpen: 0.36,
    },
  },
  smiling_approving_gesture: {
    id: 'smiling_approving_gesture',
    label: 'Smiling + Approving Gesture',
    layersActive: ['BaseBody', 'HeadGesture', 'Emotion', 'SpeechViseme', 'Gesture'],
    description: 'High smile intensity paired with approving thumbs-up gesture and warm forward lean.',
    command: {
      activity: 'encouraging',
      emotion: 'happy',
      gesture: 'thumbs_up',
      lookX: 0,
      lookY: 0.04,
      headTurnX: -0.06,
      headTurnY: 0.06,
      headTilt: 0.18,
      bodyLean: 0.22,
      energy: 0.76,
      eyeOpen: 0.94,
      smileIntensity: 0.92,
      speaking: false,
      mouthShape: 'smile',
      mouthOpen: 0.16,
    },
  },
};

export interface EducationalMapper {
  getPreset(eventId: EducationalEventId): EducationalEventPreset;
  getCommand(eventId: EducationalEventId): CharacterCommand;
  listPresets(): EducationalEventPreset[];
}

/**
 * Creates a configurable mapper from VidyaSpark educational events to
 * technology-independent CharacterCommands. Host apps can override any preset.
 */
export function createEducationalMapper(
  overrides: Partial<Record<EducationalEventId, Partial<CharacterCommand>>> = {}
): EducationalMapper {
  const merged = {} as Record<EducationalEventId, EducationalEventPreset>;
  for (const eventId of EDUCATIONAL_EVENTS) {
    const base = DEFAULT_EDUCATIONAL_EVENT_PRESETS[eventId];
    const override = overrides[eventId];
    merged[eventId] = override
      ? {
          ...base,
          command: { ...base.command, ...override },
        }
      : base;
  }

  return {
    getPreset(eventId: EducationalEventId): EducationalEventPreset {
      return merged[eventId];
    },
    getCommand(eventId: EducationalEventId): CharacterCommand {
      return { ...merged[eventId].command };
    },
    listPresets(): EducationalEventPreset[] {
      return EDUCATIONAL_EVENTS.map((id) => merged[id]);
    },
  };
}
