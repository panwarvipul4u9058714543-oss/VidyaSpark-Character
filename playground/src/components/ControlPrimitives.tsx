import React from 'react';

export interface SliderControlProps {
  id: string;
  label: string;
  value: number;
  min: number;
  max: number;
  step?: number;
  defaultValue?: number;
  unit?: string;
  disabled?: boolean;
  onChange: (value: number) => void;
}

export const SliderControl: React.FC<SliderControlProps> = ({
  id,
  label,
  value,
  min,
  max,
  step = 0.01,
  defaultValue,
  unit = '',
  disabled = false,
  onChange,
}) => {
  const formatted = value.toFixed(2);
  const canReset = defaultValue !== undefined && Math.abs(value - defaultValue) > 0.005;

  return (
    <div className="vs-slider-row">
      <div className="vs-slider-header">
        <label htmlFor={id} className="vs-slider-label">
          {label}
        </label>
        <div className="vs-slider-meta">
          <span className="vs-mono-value">
            {formatted}
            {unit}
          </span>
          {canReset && (
            <button
              type="button"
              className="vs-mini-reset"
              onClick={() => onChange(defaultValue!)}
              aria-label={`Reset ${label} to ${defaultValue}`}
              title={`Reset to ${defaultValue}`}
            >
              ↺
            </button>
          )}
        </div>
      </div>
      <input
        id={id}
        type="range"
        className="vs-range"
        min={min}
        max={max}
        step={step}
        value={value}
        disabled={disabled}
        aria-label={label}
        aria-valuemin={min}
        aria-valuemax={max}
        aria-valuenow={value}
        onChange={(e) => onChange(parseFloat(e.target.value))}
      />
      <div className="vs-slider-bounds" aria-hidden="true">
        <span>{min}</span>
        {min < 0 && max > 0 && <span>0</span>}
        <span>{max}</span>
      </div>
    </div>
  );
};

export interface EnumGridProps<T extends string> {
  label: string;
  options: readonly T[];
  value: T;
  columns?: 2 | 3 | 4;
  formatLabel?: (value: T) => string;
  onChange: (value: T) => void;
}

export function formatEnumLabel(value: string): string {
  return value
    .split('_')
    .map((part) => (part.length > 0 ? part[0].toUpperCase() + part.slice(1) : part))
    .join(' ');
}

export function EnumGrid<T extends string>({
  label,
  options,
  value,
  columns = 3,
  formatLabel = formatEnumLabel,
  onChange,
}: EnumGridProps<T>) {
  return (
    <div className="vs-control-section" role="group" aria-label={label}>
      <div className="vs-section-title-row">
        <span className="vs-section-title">{label}</span>
        <span className="vs-count-badge">{options.length}</span>
      </div>
      <div className={`vs-enum-grid vs-cols-${columns}`}>
        {options.map((opt) => {
          const active = opt === value;
          return (
            <button
              key={opt}
              type="button"
              className={`vs-pill-btn${active ? ' is-active' : ''}`}
              aria-pressed={active}
              onClick={() => onChange(opt)}
            >
              {formatLabel(opt)}
            </button>
          );
        })}
      </div>
    </div>
  );
}
